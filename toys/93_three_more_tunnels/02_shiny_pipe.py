"""Level 2 - A shiny pipe: one light seen again and again in a smooth round wall.
Status: [Proposed here] The rings in a polished tube are established optics (Marschall & Marschall 1983; Pike 1991); the tunnel reading is this study's play.

Look down a smooth tube with a light at its far end. You see the light, and round it bright rings: the same
light after one bounce, two bounces, and so on. Nothing has to be polished. Every smooth wall turns into a
mirror when light only skims it (Fresnel's law), so the first rings are nearly as bright as the light itself and
run together into one soft glow, wider than the opening. Put in: an even light at the far end and a wall that is
smooth, like glass (index 1.5). Dull version: the same tube with a matt black wall.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _view import say, sky, strip, verdict  # noqa: E402
from _weird import BLUE, ORANGE, faint_grid, finish  # noqa: E402

LONG, NEAR, GLASS = 15.0, 0.3, 1.5          # tube radii from the far end, as toy 76.2 has it; index of a glassy wall


def sent_back(glance, n):
    """Share of light a smooth wall sends back at this glancing angle (radians), for the two ways light can sway."""
    ci = np.sin(glance)
    root = np.sqrt(n * n - 1 + ci ** 2)
    return ((ci - root) / (ci + root)) ** 2, ((n * n * ci - root) / (n * n * ci + root)) ** 2


def bounces(depth, off, S):
    """How often a line of sight touches the wall before the far end, and the angle it skims at. off: eye off the middle."""
    th = np.radians(np.minimum(S["theta"], 89.9))
    square = np.sqrt(1 - (off * np.sin(S["phi"])) ** 2)
    first = square - off * np.cos(S["phi"])
    across = depth * np.tan(th)
    hits = np.where(across < first, 0, 1 + np.floor((across - first) / (2 * square)))
    return hits, np.arcsin(np.clip(np.sin(th) * square, 0, 1))


def pipe(depth, n, S, off=0.0, shine=True):
    """The view down the tube. Light that sways the two ways is followed apart, because the wall treats them differently."""
    hits, glance = bounces(depth, off, S)
    if not shine:
        return (hits == 0) * 1.0 * S["ok"]
    a, b = sent_back(glance, n)
    return 0.5 * (a ** hits + b ** hits) * S["ok"]


def walk(S, n=GLASS, long_=LONG, off=0.0, shine=True, frames=40):
    return np.array([pipe(d, n, S, off, shine) for d in np.linspace(long_, NEAR, frames)])


def glow_edge(depth, n):
    """Angle at which the smooth glow falls to half, with the steps of the rings evened out."""
    th = np.radians(np.linspace(0.02, 89.9, 9000))
    a, b = sent_back(th, n)
    h = np.maximum(depth * np.tan(th) / 2, 0)
    return float(np.degrees(th[np.argmax(0.5 * (a ** h + b ** h) < 0.5)]))


def main(quick=False):
    print(toy_title(__file__))
    S = sky()
    print("share of light a smooth glassy wall sends back, by how steeply the light meets it")
    for g in (1, 3, 10, 30, 90):
        a, b = sent_back(np.radians(g), GLASS)
        print(f"  {g:2d} degrees: {50 * (a + b):.0f} %")
    edges = np.degrees(np.arctan((2 * np.arange(5) + 1) / LONG))
    print("rings from 15 radii away end at " + ", ".join(f"{e:.1f}" for e in edges) + " degrees. Gaps "
          + ", ".join(f"{e:.1f}" for e in np.diff(edges)) + ": the rings of the squeezed link (toy 76.2), to the last digit")
    film, matt = walk(S), walk(S, shine=False)
    v, w = verdict(film, S), verdict(matt, S)
    print(say("smooth wall", v))
    print(say("dull: matt black wall", w))
    print("the glow against the opening itself, in degrees from the middle")
    for d in (15.0, 60.0, 240.0):
        print(f"  {d:3.0f} radii away: opening {np.degrees(np.arctan(1 / d)):.2f}, glow {glow_edge(d, GLASS):.2f}")
    r = glow_edge(60, GLASS) / glow_edge(240, GLASS)
    print(f"  four times nearer makes the opening 4 times wider and the glow {r:.2f} times: it opens as a square root")
    print("other walls, same walk")
    for n, name in ((1.1, "barely denser than air"), (1.33, "water"), (1.5, "glass"), (2.4, "diamond")):
        print(say(f"{name}, index {n:g}", verdict(walk(S, n), S)))
    print(say("glass, eye halfway to the wall", verdict(walk(S, off=0.5), S)))
    g, m, c = rng(932), 60 if quick else 300, sky(3.0)
    hit = grow = 0
    for _ in range(m):
        q = verdict(walk(c, g.uniform(1.1, 3), g.uniform(5, 60), g.uniform(0, 0.8)), c)
        hit, grow = hit + q["tunnel"], grow + q["grows"]
    print(f"length, wall and place of the eye by dice: {hit} of {m} make a tunnel, {grow} grow")

    fig = plt.figure(figsize=(11, 11.4))
    gs = fig.add_gridspec(3, 4, height_ratios=[1, 1, 1.15])
    k = [0, 20, 33, 38]
    note = ["15 radii away", "half way", "nearly there", "at the end"]
    strip([fig.add_subplot(gs[0, i]) for i in range(4)], film, S, k, note)
    strip([fig.add_subplot(gs[1, i]) for i in range(4)], matt, S, k, ["dull: a matt pipe", "", "", ""])
    ax = fig.add_subplot(gs[2, :2])
    line = np.linspace(0, 60, 1200)
    L = {"theta": line, "phi": np.zeros_like(line), "ok": np.ones_like(line, bool)}
    ax.fill_between(line, pipe(LONG, GLASS, L), color=ORANGE, alpha=0.35, lw=0)
    ax.plot(line, pipe(LONG, GLASS, L), color=ORANGE)
    ax.plot(line, pipe(LONG, GLASS, L, shine=False), color=BLUE)
    ax.set(xlabel="degrees from the middle", ylabel="brightness", title="One light and its reflections (orange).\nThe light alone (blue)")
    ax = fig.add_subplot(gs[2, 2:])
    d = np.geomspace(1, 300, 60)
    ax.loglog(d, np.degrees(np.arctan(1 / d)), color=BLUE, label="the opening")
    ax.loglog(d, [glow_edge(x, GLASS) for x in d], color=ORANGE, label="the glow")
    ax.invert_xaxis()
    ax.set(xlabel="tube radii still to go", ylabel="degrees from the middle", title="The glow opens more gently")
    ax.legend()
    faint_grid(ax)
    finish(fig, __file__, "One light and its own reflections make a glow with rings. A matt pipe makes a tunnel too, without them", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
