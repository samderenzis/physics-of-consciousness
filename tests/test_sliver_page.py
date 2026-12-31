"""The page docs/sliver-to-play-with.html has to make the same sums as tools/sliver_to_play_with.py. Needs Node."""
import importlib.util
import json
import os
import shutil
import subprocess

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


@pytest.mark.skipif(shutil.which("node") is None, reason="needs Node")
def test_the_page_and_the_program_agree(tmp_path):
    spec = importlib.util.spec_from_file_location("sliver", os.path.join(ROOT, "tools", "sliver_to_play_with.py"))
    tool = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tool)
    out = str(tmp_path / "rows.json")
    subprocess.run(["node", os.path.join(ROOT, "tests", "sliver_page_dump.mjs"),
                    os.path.join(ROOT, "docs", "sliver-to-play-with.html"), out], check=True)
    with open(out, encoding="utf-8") as handle:
        rows = json.load(handle)
    worlds = {}
    assert len(rows) >= 1500
    for r in rows:
        key = (r["kind"], r["w"], r["seed"])
        if key not in worlds:
            p = tool.world(*key)
            worlds[key] = p, tool.news(p), tool.settled(p)
        p, h, pi = worlds[key]
        keep = tool.places(r["kind"], r["arr"], r["k"], 1)
        assert keep == r["keep"], key
        assert abs(h - r["h"]) < 1e-7 and abs(tool.news(tool.part(p, keep)) - r["ha"]) < 1e-7
        assert abs(pi[keep].sum() - r["mu"]) < 1e-7
        assert r["mu"] * r["ha"] - r["h"] < 1e-9                # the law: share times news is never above the whole's
        if "simH" in r:                                          # and the light was let wander, to see the news turn up
            assert abs(r["simH"] - r["h"]) < 0.06 and abs(r["simA"] - r["ha"]) < 0.06
