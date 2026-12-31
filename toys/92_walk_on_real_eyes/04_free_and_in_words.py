"""Level 4 - free judging and judging in words, beside what curved ground would do.
Status: [Proposed here].

Ennis and Zaidi had four people find the middle of a four-sided figure of colours by two routes. On level
ground both routes end at one point. How far apart they ended is read off their pictures and set beside
how far apart they would end on the measured ground of eight other people.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _walk import table  # noqa: E402
from _weird import AQUA, BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402


def main(quick=False):
    print(toy_title(__file__))
    rows = [r for r in table("midpoint_misses.tsv") if not r["who"].endswith("formula")]
    seen = {k: np.array([float(r["apart"]) for r in rows if r["way"] == k]) for k in ("free", "curved_ground", "words")}
    for k, v in seen.items():
        print(f"  {k.replace('_', ' '):14s} from {v.min():.2f} to {v.max():.2f}, middle value {np.median(v):.2f}   ({len(v)} figures)")
    print(f"  Judging freely, people missed by {np.median(seen['free']) / np.median(seen['curved_ground']):.0f} times what curved ground would do.")
    far = (seen["free"] > 2 * seen["curved_ground"].max()).sum()
    print(f"  {far} of 8 free misses are more than twice the largest that curved ground gives. So they aren't the turn.")
    print(f"  Judging on two named scales, the misses are {'smaller' if np.median(seen['words']) < np.median(seen['curved_ground']) else 'larger'} than on curved ground.")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(10.5, 5.6))
    r = rng(0)
    for y, (k, c, name) in enumerate((("words", AQUA, "judged on two\nnamed scales"), ("curved_ground", SOFT, "what curved\nground would do"), ("free", ORANGE, "judged freely"))):
        ax.plot(seen[k], y + r.uniform(-0.13, 0.13, len(seen[k])), "o", color=c, ms=12, alpha=0.75, mec="white")
        ax.plot([np.median(seen[k])] * 2, [y - 0.28, y + 0.28], color=c, lw=4)
        ax.text(-0.04, y, name, color=c, ha="right", va="center", fontweight="bold")
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.axvline(0, color=BLUE, lw=1.2)
    ax.text(0.01, 2.62, "both routes meet: level ground", color=BLUE)
    ax.set(xlim=(-0.42, 1.62), ylim=(-0.5, 2.8), xlabel="how far apart the two routes end (1 = from grey to the edge of the screen's range)")
    ax.set_xticks([0, 0.5, 1, 1.5])
    faint_grid(ax, "x")
    finish(fig, __file__, "Free judges missed by far more than curved ground could explain", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
