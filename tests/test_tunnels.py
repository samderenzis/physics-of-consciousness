"""The list of tunnels, its pictures and its numbers have to agree with one another and with the toys."""
import importlib.util
import os
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import every_tunnel  # noqa: E402
import tunnel_sides  # noqa: E402
import tunnel_sources  # noqa: E402
import tunnel_views  # noqa: E402

np = tunnel_views.np
ROWS = every_tunnel.tunnels()


def test_every_line_of_the_list_is_whole():
    keys = [r["key"] for r in ROWS]
    assert len(set(keys)) == len(keys)
    for r in ROWS:
        assert all(r[k] and r[k].strip() for k in r), r["key"]
        assert r["state"] in every_tunnel.STATE and r["kind"] in every_tunnel.SIDE_TITLE
        assert hasattr(tunnel_views, r["key"]) and hasattr(tunnel_sides, r["key"]) and r["key"] in every_tunnel.MOMENT
        for n in r["sections"].split():
            assert any(f.startswith(n + "_") for f in os.listdir(os.path.join(ROOT, "docs", "source", "sections")))


def test_the_pages_give_the_right_number_of_tunnels():
    ticks = sum(r["state"] == "open" for r in ROWS)
    front = open(os.path.join(ROOT, "docs", "source", "00_front_page.md"), encoding="utf-8").read()
    page = open(os.path.join(ROOT, "docs", "source", "09_every_tunnel.md"), encoding="utf-8").read()
    count = {s: sum(r["state"] == s for r in ROWS) for s in every_tunnel.STATE}
    said = f"{count['open']} still stand, {count['partly']} work with a catch, and {count['no']} have failed"
    assert f"built {len(ROWS)} ways" in front and said in " ".join(front.split())
    assert f"all {len(ROWS)} yourself" in front and f"## All {len(ROWS)} tunnels" in front
    assert f"Eight of the {len(ROWS)}," in page and len(every_tunnel.MOVING) == 8
    assert f"has tried {len(ROWS)} ways" in page and ticks == 12 and "Twelve have one" in page


def test_the_chart_of_sources_is_the_one_the_program_makes():
    """If this fails after a change to tunnels.tsv or tunnel_facts.py, run python tools/tunnel_sources.py."""
    tunnel_sources.check(ROWS)
    data, holds = tunnel_sources.tables(ROWS)
    for path, text in ((tunnel_sources.TABLE, data), (tunnel_sources.HOLDS, holds), (tunnel_sources.PAGE, tunnel_sources.page(ROWS))):
        assert open(path, encoding="utf-8").read() == text, os.path.basename(path)
    assert len(data.splitlines()) == len(ROWS) + 1 and len({line.count("\t") for line in data.splitlines()}) == 1


def test_the_other_pages_give_the_charts_counts():
    c = tunnel_sources.tally(ROWS)
    assert c["ways"] == sum(r["kind"] == "way" for r in ROWS)
    said = f"{c['light put in']} of the {c['ways']} ways through"
    for name in ("source/00_front_page.md", "source/09_every_tunnel.md", "tunnels-to-play-with.html"):
        assert said in " ".join(open(os.path.join(ROOT, "docs", name), encoding="utf-8").read().split()), name


def test_every_view_can_be_drawn_and_none_is_broken():
    W = tunnel_views.Window(61)
    for r in ROWS:
        for u in (0.0, 0.5, 1.0):
            view = getattr(tunnel_views, r["key"])(u, W)
            assert view.shape == W.e.shape and np.isfinite(view).all(), (r["key"], u)
            assert view.min() >= -1e-9 and view.max() <= 1.2, (r["key"], u)


@pytest.mark.parametrize("key, u", [("wormhole", 0.7), ("throat", 0.7), ("wind", 0.95), ("coming_apart", 0.45), ("fish_window", 0.7),
                                    ("open_both_ways", 0.85), ("through_levels", 0.7), ("hovering", 0.6)])
def test_the_light_in_the_picture_is_as_wide_as_the_formula_says(key, u):
    """Measured on the picture itself: the step from light to dark lies where WIDTH puts it."""
    W = tunnel_views.Window(601)
    view, want = getattr(tunnel_views, key)(u, W), every_tunnel.WIDTH[key](u)
    inner = view[(W.e < want - 2) & W.ok].mean()
    outer = view[(W.e > want + 2) & (W.e < want + 5) & W.ok].mean()
    assert inner > 1.5 * outer, (key, inner, outer)


def test_light_through_a_throat_sweeps_the_angle_that_theory_gives():
    """Toy 17.3 counted one factor twice until version 1.14.0. The exact answer is 2 L K(L squared)."""
    from scipy.special import ellipk
    toy = tunnel_views.toy(17, 3)
    for spin in (0.1, 0.5, 0.9, 0.99):
        assert abs(2 * toy.sweep(spin, 0.0) - 2 * spin * ellipk(spin * spin)) < 1e-4


def test_a_ray_that_only_just_misses_a_hole_is_bent_as_in_the_books():
    """Far out, light bends by 2 r_s / b."""
    for b in (200.0, 1000.0):
        t = tunnel_views.turning(b)
        bend = 2 * tunnel_views.angle_round(b, 0.0, t, True, 20000) - np.pi
        assert abs(bend * b / 2 - 1) < 0.02


def test_the_pictures_are_on_disk():
    folder = os.path.join(ROOT, "figures", "tunnels")
    names = {f"{kind}_{r['key']}.png" for r in ROWS for kind in ("card", "pair")} | {"moving_in.gif", "going_in.gif", "all_at_once.png", "what_each_rests_on.png"}
    assert names == set(os.listdir(folder))


def test_the_first_link_works_with_the_play_site_on_or_off(monkeypatch):
    """The play pages are served only once GitHub Pages is switched on, so the front page can be built either way."""
    import build_readme
    for on in (True, False):
        monkeypatch.setattr(build_readme, "PLAY_SITE_IS_ON", on)
        page = build_readme.front_page("the draft")
        assert (build_readme.PLAY_SITE in page) == on and "PLAY SITE" not in page and "the draft" in page
        assert page.count("going_in.gif") == 1
