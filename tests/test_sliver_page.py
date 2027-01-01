"""The page docs/sliver-to-play-with.html has to make the same sums as tools/sliver_to_play_with.py. Needs Node."""
import importlib.util
import json
import math
import os
import shutil
import subprocess

import numpy as np
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
needs_node = pytest.mark.skipif(shutil.which("node") is None, reason="needs Node")


def load(name, *path):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, *path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


tool = load("sliver", "tools", "sliver_to_play_with.py")


@pytest.fixture(scope="module")
def page(tmp_path_factory):
    out = str(tmp_path_factory.mktemp("sliver") / "rows.json")
    subprocess.run(["node", os.path.join(ROOT, "tests", "sliver_page_dump.mjs"),
                    os.path.join(ROOT, "docs", "sliver-to-play-with.html"), out], check=True)
    with open(out, encoding="utf-8") as handle:
        return json.load(handle)


@needs_node
def test_the_page_and_the_program_agree(page):
    worlds = {}
    assert len(page["rows"]) >= 1500
    for r in page["rows"]:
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


@needs_node
def test_the_guessing_game_agrees(page):
    assert len(page["gaps"]) >= 70
    for r in page["gaps"]:
        cuts, blind, best = tool.guessing(tool.world(r["kind"], r["w"], r["seed"]), r["keep"])
        assert cuts == r["cuts"] and abs(blind - r["blind"]) < 1e-7 and abs(best - r["map"]) < 1e-7
    for n, right, chance, got in page["luck"]:
        assert abs(tool.luck(n, right, chance) - got) < 1e-12


@needs_node
def test_the_second_sliver_agrees(page):
    assert len(page["two"]) >= 800 and any(not r["its"] for r in page["two"])
    for r in page["two"]:
        p = tool.world(r["kind"], r["w"], r["seed"])
        its = tool.second(r["kind"], r["keep"], r["where"])
        assert its == r["its"] and not set(its) & set(r["keep"])
        if its:
            for a, b in zip(tool.clue(p, r["keep"], its), (r["yes"], r["blind"], r["map"])):
                assert abs(a - b) < 1e-7
            q = tool.stirred(p, its)
            d, odd, n = tool.notice(tool.part(p, r["keep"]), tool.part(q, r["keep"]), tool.settled(q)[r["keep"]])
            assert abs(d - r["after"]["d"]) < 1e-6 and abs(odd - r["after"]["odd"]) < 1e-7
            assert (r["after"]["n"] is None) == math.isinf(n)     # JSON has no infinity


def test_where_the_rest_goes():
    """The bar on the page takes the hidden part to be what is left. Here it is worked out from the gaps alone."""
    unseen = load("toy", "toys", "84_what_consciousness_is", "05_the_sliver_and_the_whole.py").unseen
    for kind, leap in (("path", 0.01), ("path", 0.3), ("home", 0), ("home", 0.05), ("wild", 0), ("wild", 0.1)):
        p = tool.world(kind, leap)
        for arrangement, k in (("spread", 1), ("spread", 4), ("side", 4), ("scatter", 12), ("spread", 100), ("side", 119)):
            keep = tool.places(kind, arrangement, k)
            in_moments = tool.settled(p)[keep].sum() * tool.news(tool.part(p, keep))
            assert abs(tool.news(p) - in_moments - unseen(p, keep)) < 1e-9


def test_a_sliver_lives_as_a_whole_of_its_own_would():
    """Why the first sliver can't tell: a second one changes none of its moments, and a whole made only of the
    first's places, with the first's habits and nothing else in it, would live the same life."""
    r = np.random.default_rng(5)
    for kind, leap in (("path", 0.01), ("home", 0.05), ("wild", 0.0)):
        p = tool.world(kind, leap)
        keep = tool.places(kind, "scatter", 5)
        its = tool.second(kind, keep, "far")
        alone = tool.part(p, keep)
        assert np.abs(tool.part(tool.part(p, keep + its), list(range(5))) - alone).max() < 1e-10   # by way of the second
        s, seen = keep[0], np.zeros((5, 5))                      # the light let wander in the big whole, and the moves counted
        last, steps = 0, p.cumsum(1)
        for u in r.random(400000):
            s = min(int(np.searchsorted(steps[s], u)), tool.N - 1)
            if s in keep:
                seen[last, keep.index(s)] += 1
                last = keep.index(s)
        assert np.abs(seen / seen.sum(1, keepdims=True) - alone).max() < 0.05
