"""The pages to play with: each has to stand alone, reach only pages that exist, and agree with the programs behind it."""
import base64
import glob
import io
import json
import os
import re
import shutil
import subprocess
import sys

import pytest
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import every_tunnel  # noqa: E402
import tunnels_to_play_with as maker  # noqa: E402

np = maker.np
PAGES = sorted(glob.glob(os.path.join(ROOT, "docs", "*.html")))
STUDY = "https://github.com/samderenzis/physics-of-consciousness"


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def data():
    page = read(maker.PAGE)
    return json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', page, re.S).group(1))


@pytest.mark.parametrize("path", PAGES, ids=os.path.basename)
def test_a_page_loads_nothing_and_keeps_nothing(path):
    page = re.sub(r"[A-Za-z0-9+/=]{200,}", "", read(path))
    for word in ("<link", "@import", "googleapis", "fetch(", "XMLHttpRequest", "sendBeacon", "WebSocket", "localStorage", "sessionStorage",
                 "indexedDB", "document.cookie"):
        assert word not in page, word
    assert not re.search(r'<(?:script|iframe|audio|video|source|object|embed)[^>]*\ssrc', page)
    for where in re.findall(r'src="([^"]*)"', page) + re.findall(r"url\(([^)]*)\)", page):
        assert where.startswith(("data:", "${")), where[:60]
    assert 'name="viewport"' in page and page.lower().startswith("<!doctype html>")


@pytest.mark.parametrize("path", PAGES, ids=os.path.basename)
def test_every_link_on_a_page_lands(path):
    page = read(path)
    links = re.findall(r'href="([^"$]*)"', page)
    assert any(link.startswith(STUDY) for link in links)
    if not path.endswith("index.html"):
        assert "index.html" in links
    if path == maker.PAGE:
        links += list(data()["pages"].values())
    for link in links:
        if link.startswith(STUDY + "/blob/main/"):
            assert os.path.exists(os.path.join(ROOT, link.split("/blob/main/")[1])), link
        elif not link.startswith(("https://", "#")):
            assert os.path.exists(os.path.join(ROOT, "docs", link)), link


def test_the_first_page_opens_every_other():
    first = read(os.path.join(ROOT, "docs", "index.html"))
    for path in PAGES:
        assert path.endswith("index.html") or f'href="{os.path.basename(path)}"' in first
    assert f"There are {len(every_tunnel.tunnels())} ways" in first
    assert os.path.exists(os.path.join(ROOT, "docs", ".nojekyll"))


def test_the_tunnel_page_says_what_the_list_says():
    """If this fails after a change to tunnels.tsv, run python tools/tunnels_to_play_with.py."""
    rows, packed = every_tunnel.tunnels(), data()["tunnels"]
    assert [p["key"] for p in packed] == [r["key"] for r in rows]
    for r, p in zip(rows, packed):
        for k in ("name", "state", "kind"):
            assert p[k] == r[k]
        for k in ("note", "inside", "side", "verdict"):
            assert p[k] == maker.plain(r[k]), r["key"]
        assert p["apart"] == [maker.F[r["key"]]["alike"], *maker.tunnel_apart(r["key"])[:3]] and p["glow"] == maker.tunnel_apart(r["key"])[3]
        assert p["sections"] == r["sections"].split() and len(p["frames"]) == maker.STEPS
        if p["light"]:
            for u, seen in zip(maker.places(), p["light"]):
                assert abs(min(float(every_tunnel.WIDTH[r["key"]](u)), 180) - seen) < 0.06
        assert max(i for f in p["frames"] for i in f) < len(p["kept"])


@pytest.mark.parametrize("key,step", [("wormhole", 20), ("fish_window", 18), ("hovering", 12), ("spiral", 3), ("open_both_ways", 24)])
def test_the_pictures_on_the_page_are_the_programs_own(key, step):
    packed = next(p for p in data()["tunnels"] if p["key"] == key)
    grid = np.asarray(Image.open(io.BytesIO(base64.b64decode(packed["view"]))).convert("L"), float)
    n = maker.DOTS
    i, j = (step // maker.ACROSS) * n, (step % maker.ACROSS) * n
    fresh = maker.grey_view(key, maker.places()[step]).astype(float)
    assert np.abs(grid[i:i + n, j:j + n] - fresh).mean() < 5               # of 255: what the small file loses, and no more
    assert np.corrcoef(grid[i:i + n, j:j + n].ravel(), fresh.ravel())[0, 1] > 0.97
    drawn = maker.shapes(key, maker.places()[step])
    assert [s[0] for s in drawn] == [packed["kept"][q][0] for q in packed["frames"][step]]


@pytest.mark.skipif(shutil.which("node") is None, reason="needs Node")
def test_the_pages_own_sums():
    core = re.search(r'<script id="core">(.*?)</script>', read(maker.PAGE), re.S).group(1)
    ask = "const c=colours(R);console.log(JSON.stringify([between(0,25),between(1,25),between(.51,25),wide([0,10,20],.75),[c[0],c[1],c[2]],[c[765],c[766],c[767]]]))"
    out = json.loads(subprocess.run(["node", "-e", core + f"const R={json.dumps(maker.ramp())};" + ask], check=True, capture_output=True, text=True).stdout)
    assert out[0] == [0, 1, 0] and out[1] == [23, 24, 1] and out[2][:2] == [12, 13] and abs(out[2][2] - 0.24) < 1e-9
    assert out[3] == 15 and out[4] == [0, 0, 4] and out[5] == [252, 255, 164]


@pytest.mark.skipif(shutil.which("node") is None, reason="needs Node")
def test_rings_and_spokes_reads_level_ground_as_level_and_a_formula_as_it_should():
    """Drive the page's own sum: settings that level ground gives read 0, and a whole round can be clicked through."""
    program = """
const fs = require("fs"), js = fs.readFileSync(process.argv[1], "utf8").match(/<script>([\\s\\S]*)<\\/script>/)[1];
const m = { exports: {} }; new Function("module", js)(m); const { turn, HUES, FLAT } = m.exports;
const flat = k => HUES.map(h => ({ way: "look", h, x: 10, phi: 30 / (1 + k * FLAT / 12) })), sums = [1, 1.125, 0.5].map(k => turn(flat(k), "look").deg);
const els = {}, mk = i => els[i] ??= { style: {}, hidden: true, value: "", disabled: false, focus() {}, scrollIntoView() {}, innerHTML: "", textContent: "" };
global.document = { getElementById: mk, querySelector: q => q.includes("way") ? { value: "look" } : mk(q), querySelectorAll: () => [], addEventListener() {}, body: { style: {} } };
new Function("module", js)(undefined); els.go.onclick();
for (let i = 0; i < 24; i++) { els.s.value = "400"; els.s.oninput(); els.next.onclick(); }
console.log(JSON.stringify({ sums, shut: els.stage.hidden, said: els.list.innerHTML })); process.exit(0);
"""
    out = subprocess.run(["node", "-e", program, os.path.join(ROOT, "docs", "rings-to-play-with.html")], capture_output=True, text=True, check=True).stdout
    got = json.loads(out)
    assert [round(v, 6) for v in got["sums"]] == [0, -45, 180]
    assert got["shut"] and "1 full round." in got["said"]
