"""Level 2 - How many people the sheet needs before it can sink a version.

Status: [Proposed here] The share with a growing light is a guess between the published figures.
"""
import os
import sys

from scipy.stats import binom

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag  # noqa: E402
from _weird import BLUE, GREEN, INK, ORANGE, VIOLET, faint_grid, finish  # noqa: E402


def needed(p, bar=.5, wrong=.05, right=.80):
    """Smallest n where a count above luck (bar) is reached with chance `right` if the truth is p."""
    for n in range(5, 4000):
        k = int(binom.ppf(1 - wrong, n, bar)) + 1
        if binom.sf(k - 1, n, p) >= right and all(binom.sf(int(binom.ppf(1 - wrong, m, bar)), m, p) >= right for m in range(n, n + 6)):
            return n, k
    return None, None


def main(quick=False):
    usable = {"light grew": .25, "went through a tunnel or dark": .40, "tells the return": .55, "met a border": .45}
    clear = .80                                            # gave a clear answer and passed the made-up features
    table = {}
    for p in (.65, .70, .80):
        n, k = needed(p)
        table[p] = n
        print(f"if {100*p:.0f} in 100 answer one way: {n} clear answers, pass at {k}; "
              + ", ".join(f"{name}: {np.ceil(n/(s*clear)):.0f} people in all" for name, s in usable.items()))
    print("clear answers needed at 7 in 10:", table[.70])
    people = np.arange(20, 501, 20 if quick else 5)
    fig, ax = plt.subplots(figsize=(10.5, 5.6))
    for c, (name, s) in zip((ORANGE, BLUE, GREEN, VIOLET), usable.items()):
        got = []
        for m in people:
            n = max(5, int(m * s * clear))
            got.append(100 * binom.sf(int(binom.ppf(.95, n, .5)), n, .70))
        smooth = np.maximum.accumulate(np.minimum.accumulate(got[::-1])[::-1])
        ax.plot(people, smooth, color=c, lw=3)
        j = np.searchsorted(smooth, 55 if name != "tells the return" else 90)
        print(f"{name}: chance of settling it with 220 people {np.interp(220, people, smooth):.0f} %")
        ax.text({"light grew": 240, "went through a tunnel or dark": 240, "tells the return": 12, "met a border": 330}[name],
                {"light grew": 60, "went through a tunnel or dark": 73, "tells the return": 88, "met a border": 90}[name], name, color=c, fontsize=13)
        assert j >= 0
    ax.axvline(220, color=INK, lw=1.5, ls="--")
    ax.text(224, 6, "220 people", color=INK)
    ax.set_ylim(0, 102)
    ax.set_xlabel("people who fill in the sheet")
    ax.set_ylabel("chance of a clear answer, %")
    faint_grid(ax)
    finish(fig, __file__, "About 220 people settle the four main questions, if 7 in 10 answer one way.", 62)


if __name__ == "__main__":
    main(quick=quick_flag())
