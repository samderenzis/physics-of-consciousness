"""Level 2 - every test on every star: at which step does it begin to act as if it knows itself?
Status: [Proposed here].

Each star adds one ability to the one before: sensing, memory, a picture of itself, using that
picture, checking it. Comparison stars are built to fail. The tests and pass marks were fixed in
data/section54_fixed_tests.md before the first run. The full table takes about ten minutes of
one processor, was worked out once and is read from data/section54_ladder.json; the toy works out
the three pass marks again for the remembering star and the star that uses its picture.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ROOT, plt, quick_flag, savefig, toy_title  # noqa: E402
from _star_mind_tests import KEYS, SAY, build, changed, mine_or_not, ringing, verdict  # noqa: E402
from _star_mind import Star  # noqa: E402

OWN, GREY = "#2a78d6", "#9a9a94"


def main(quick=False):
    print(toy_title(__file__), "\n")
    res = json.load(open(os.path.join(ROOT, "data", "section54_ladder.json")))
    names = list(res)
    print(f"{'':15s}" + "".join(f"{n[:9]:>10s}" for n in names))
    for k in KEYS + ["doubt_soft"]:
        print(f"{k:15s}" + "".join(f"{res[n][k]:10.3f}" for n in names))
    print()
    say = {str(k): v for k, v in SAY.items()}
    for n in names:
        print(f"{say.get(n, n):24s} A, B, C, D = " + " ".join("yes" if x else "no " for x in verdict(res[n])))
    star = Star(0)
    b0 = star.body
    print("\nworked out again here, against the stored value:")
    for n in ((4,) if quick else (2, 4)):
        b, m = build(star, n)
        fresh = dict(mine=mine_or_not(b, m, 0, 240)[0], ratio=ringing(b, m, 0, 40)[0], notices=changed(b, m, b0, 0, "soften")[0])
        print(f"  star {n}: " + ", ".join(f"{k} {v:.3f} (stored {res[str(n)][k]:.3f})" for k, v in fresh.items()))
    if not quick:
        draw(res)


def draw(res):
    """One row a star, one column a mark: filled where it passes."""
    rows = ["0", "1", "2", "3", "4", "5", "busy", "dull", "timer", "habit", "borrowed"]
    say = {**{str(k): v for k, v in SAY.items()}, "busy": "rich but no picture", "dull": "dull: extra friction", "borrowed": "someone else's picture",
           "habit": "practised habit", "timer": "timer trick"}
    cols = [("mine", "tells its own flare\nfrom an outside hit", "{:.0f} % right", 100),
            ("ratio", "treats them\ndifferently", "{:.1f} times", 1),
            ("notices", "notices that its\nbody has changed", "{:.0f} % right", 100),
            ("pci", "richness of its\nanswer to a hit", "{:.2f}", 1)]
    fig, ax = plt.subplots(figsize=(11, 6.8))
    for i, n in enumerate(rows):
        y = -i - (0.5 if i > 5 else 0)
        ok = verdict(res[n])
        ax.text(-0.62, y, say[n], ha="right", va="center", fontsize=11, weight="bold" if all(ok[:3]) else "normal")
        for j, (k, _, f, m) in enumerate(cols):
            good = j < 3 and ok[j]
            v = max(res[n][k], 0.5) if j in (0, 2) else res[n][k]      # below chance is still guessing
            txt = "guessing" if j in (0, 2) and v < 0.6 else "over 99 % right" if j in (0, 2) and v > 0.99 else f.format(v * m)
            ax.add_patch(plt.Rectangle((j - 0.47, y - 0.42), 0.94, 0.84, color=OWN if good else "#f0efeb", lw=0))
            ax.text(j, y, txt, ha="center", va="center", fontsize=10.5, color="white" if good else "#5a5a55")
    for j, c in enumerate(cols):
        ax.text(j, 0.62, c[1], ha="center", va="bottom", fontsize=10.5)
    ax.text(1, -len(rows) - 0.45, "blue = passes the mark set in advance", ha="center", color=OWN, fontsize=10.5)
    ax.text(3, -len(rows) - 0.45, "no pass mark", ha="center", color=GREY, fontsize=10.5)
    ax.set_xlim(-2.3, 3.55)
    ax.set_ylim(-len(rows) - 0.8, 1.6)
    ax.axis("off")
    fig.suptitle("Which model stars act as if they know themselves", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
