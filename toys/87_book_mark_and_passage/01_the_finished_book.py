"""Level 1 - If the base holds every moment at once, a coin still to be flipped reads as well as one that has landed.

Status: [Proposed here] Every reader here is made up. The published sizes are quoted, not recomputed.
"""
import os
import sys

from scipy.stats import norm

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, INK, SOFT, blank, finish  # noqa: E402


def main(quick=False):
    edge = .01
    kinds = ["you will\nsee it", "only others\nwill see it", "nobody\never will"] * 2
    readers = {"reads what exists now": [1, 1, 1, 0, 0, 0], "your own future eyes": [1, 0, 0, 1, 0, 0], "finished book": [1, 1, 1, 1, 1, 1],
               "finished book, where a\npage needs some reader": [1, 1, 0, 1, 1, 0], "ordinary view": [0, 0, 0, 0, 0, 0]}
    z = norm.ppf(.95) + norm.ppf(.80)
    above = z**2 * .25 / edge**2
    same = 2 * .25 * (norm.ppf(.95) + norm.ppf(.90))**2 / (edge / 2)**2
    print(f"to show that a 1 % edge is there: {above:,.0f} tries for each kind of coin")
    print(f"to show that two edges are the same to within half: {same:,.0f} tries each")
    print(f"with a 5 % edge: {above/25:,.0f} and {same/25:,.0f}")
    r = rng(8201)
    n = int(same / 25)
    reps = 200 if quick else 2000
    good = 0
    for _ in range(reps):
        a, b = r.binomial(n, .5 + .05, 2) / n
        good += min(a, b) - .5 > 1.645 * .5 / n**.5 and abs(a - b) + 1.645 * (.5 / n)**.5 < .025
    print(f"check by dice, 5 % edge and {n:,} tries each: a true book passes {100*good/reps:.0f} % of the time")
    print("published, 72 studies with a fixed set of answers: about 0.01 for targets already fixed, no different for targets not yet chosen -> test T5: TIE (same, but near nothing)")
    fig, ax = plt.subplots(figsize=(11, 5.4))
    for i, (name, row) in enumerate(readers.items()):
        for j, v in enumerate(row):
            ax.add_patch(plt.Rectangle((j, -i), .94, .88, color=BLUE if v else "#ececec"))
            ax.text(j + .47, -i + .44, "above\nluck" if v else "luck", ha="center", va="center", color="white" if v else SOFT, fontsize=12)
        ax.text(-.08, -i + .44, name, ha="right", va="center", fontsize=13)
    for j, k in enumerate(kinds):
        ax.text(j + .47, 1.12, k, ha="center", va="bottom", fontsize=12)
    for x, words in ((1.47, "the coin has landed"), (4.47, "the coin is still to be flipped")):
        ax.text(x, 1.95, words, ha="center", fontsize=14, fontweight="bold", color=INK)
    ax.plot([2.97, 2.97], [-4.1, 2.2], color=INK, lw=1.5)
    ax.set_xlim(-2.4, 6)
    ax.set_ylim(-4.1, 2.35)
    blank(ax)
    finish(fig, __file__, "Six kinds of coin tell the readers apart. Only a finished book reads a coin still to be flipped for someone else.", 66)


if __name__ == "__main__":
    main(quick=quick_flag())
