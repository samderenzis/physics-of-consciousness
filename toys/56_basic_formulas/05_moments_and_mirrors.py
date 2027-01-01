"""Level 5 - how long a moment should last, and how deep self-knowledge can go.
Status: [Proposed here].

Two more added terms, each with a number. If a moment costs something for every instant it is
held open, there is a best length: tau * ln(F0 / (price * tau)). And if each level of
thinking about thinking keeps only a share M of what the level below knew, the ladder has
a last rung: ln(d0 / d_min) / ln(1 / M).

Both have edges. If the price is so high that price * tau reaches F0, settling never pays and the best moment
is nought. The ladder has a last rung only for M between 0 and 1: at 1 it never ends, and above 1, which
a ratio is free to reach, the formula says nothing.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, MUTED, ORANGE, clean  # noqa: E402


def best_moment(price, tau=0.1, start=10.0):
    """Length of moment that costs least, seconds."""
    return tau * np.log(max(start / (price * tau), 1.0))


def rungs(keep, d0=2.0, floor=0.5):
    """Levels of self-knowledge before it falls below what can be told from guessing."""
    if keep <= 0 or d0 <= floor:
        return 0.0
    return np.log(d0 / floor) / np.log(1 / keep) if keep < 1 else np.inf


def main(quick=False):
    print(toy_title(__file__), "\n")
    print("  price of felt time   best moment      price of felt time in slower tissue (tau 0.2 s)")
    for p in (0.5, 1, 5, 20, 100):
        print(f"  {p:10.1f} nats/s {best_moment(p):12.2f} s {best_moment(p, tau=0.2):25.2f} s")
    print("\n  share kept per level   levels before guessing")
    for m in (0.5, 0.7, 0.8, 0.9):
        print(f"  {m:20.0%} {rungs(m):24.1f}")
    print(f"  {1:20.0%} {'no last rung':>24s}" if np.isinf(rungs(1.0)) else "  wrong")
    print()
    if quick:
        return
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.5))
    p = np.logspace(-0.5, 1.7, 100)
    ax[0].semilogx(p, [best_moment(v) for v in p], color=BLUE, lw=2.4)
    ax[0].axhspan(0.2, 0.5, color=MUTED, alpha=0.12, lw=0)
    ax[0].text(0.36, 0.215, "0.2 to 0.5 s, the usual estimates", fontsize=9.5, color=MUTED)
    ax[0].set_xticks([0.5, 1, 5, 20])
    ax[0].set_xticklabels(["0.5", "1", "5", "20"])
    ax[0].minorticks_off()
    clean(ax[0], "price of felt time, nats a second", "best length of a moment, s", "Moments end because holding them open costs")
    k = np.arange(0, 13)
    for m, c, s in ((0.9, BLUE, "-"), (0.8, INK, "--"), (0.6, ORANGE, "-.")):
        ax[1].plot(k, 2 * m ** k, color=c, ls=s, lw=2.2, marker="o", ms=5, mec="white")
        ax[1].text(k[4] + 0.15, 2 * m ** 4 + 0.05, f"keeps {m:.0%}", fontsize=9.5, color=INK)
    ax[1].axhline(0.5, color=MUTED, lw=1.2)
    ax[1].text(12, 0.53, "below this it is guessing", ha="right", fontsize=9.5, color=MUTED)
    clean(ax[1], "levels: I see, I know I see, I know I know ...", "how well you can tell right from wrong", "Self-knowledge has a last rung")
    fig.suptitle("Two limits that follow from one added term each", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
