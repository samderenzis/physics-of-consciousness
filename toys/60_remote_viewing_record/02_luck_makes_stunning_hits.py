"""Level 2 - how many astonishing hits luck alone hands out in a programme this size.
Status: [Proposed here].

A viewer makes 20 separate statements about a hidden place, and each is right by
luck with chance q. The binomial tail gives the share of sessions that look
stunning. Utts (1995) counts more than 26,000 trials at SRI. The value of q is
an assumption, since nobody published how often a loose statement fits a random
place, so three values are shown.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402
from math import comb  # noqa: E402

TRIALS, STATEMENTS = 26000, 20


def tail(k, n, q):
    return sum(comb(n, j) * q**j * (1 - q)**(n - j) for j in range(k, n + 1))


def main(quick=False):
    ks = np.arange(8, 21)
    print(f"STUNNING HITS FROM LUCK ALONE ({TRIALS:,} trials, {STATEMENTS} statements each)")
    curves = {}
    for q in (1 / 4, 1 / 3, 1 / 2):
        curves[q] = np.array([TRIALS * tail(int(k), STATEMENTS, q) for k in ks])
        print(f"  each statement right by luck {q:.0%}: sessions with 12 or more right {curves[q][4]:8.1f};  15 or more {curves[q][7]:8.2f}")
    n = 3000 if quick else TRIALS
    best = rng(2).binomial(STATEMENTS, 1 / 3, n).max()
    print(f"  one pretend programme of {n:,} trials with no ability at all: best session {best} of {STATEMENTS} right")
    fig, ax = plt.subplots(figsize=(9.5, 5.6))
    for (q, y), c in zip(curves.items(), ("0.65", "#257de0", "0.25")):
        ax.semilogy(ks, y, "o-", color=c, lw=2)
        i, dx, dy, side = {1 / 4: (3, -0.25, 0.12, "right"), 1 / 3: (9, 0.25, 1.6, "left"), 1 / 2: (7, 0.4, 2.6, "left")}[q]
        ax.text(ks[i] + dx, y[i] * dy, f"{100 * q:.0f} % of loose\nstatements fit", fontsize=11, color=c, ha=side)
    ax.axhline(1, color="#c0392b", lw=1, ls=":")
    ax.text(8, 1.25, "one such session", color="#c0392b", ha="left", fontsize=10.5)
    ax.set(xlabel=f"statements right, out of {STATEMENTS}", ylabel=f"sessions like this expected from luck\nin {TRIALS:,} trials", ylim=(1e-3, 4e4))
    ax.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)
    return curves


if __name__ == "__main__":
    main(quick=quick_flag())
