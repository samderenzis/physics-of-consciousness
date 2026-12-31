"""Level 4 - whether a day of feelings has to cancel out.
Status: [Proposed here].

A known formula says pleasure is need falling and displeasure is need rising: V = -dF/dt.
It has a consequence that is seldom stated. Over any stretch that ends with the needs where
they began, the feelings add up to exactly zero. One turning term breaks that: what is left
is then the area enclosed by the path, so the order in which needs are met matters.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import left_over, np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, GREEN, INK, ORANGE, clean  # noqa: E402


def feelings(x, y, turn):
    """Total feeling along a path of two needs, with the turning term of strength `turn`."""
    f = 0.5 * (x ** 2 + y ** 2)
    mid = lambda v: (v[1:] + v[:-1]) / 2  # noqa: E731
    return -(f[-1] - f[0]) + turn * 0.5 * np.sum(mid(x) * np.diff(y) - mid(y) * np.diff(x))


def wander(gen, n=600):
    """A random smooth day in which both needs end where they began."""
    s = np.linspace(0, 2 * np.pi, n)
    x = 1.5 + sum(gen.normal(0, 0.3 / k) * np.cos(k * s + gen.uniform(0, 6.28)) for k in range(1, 5))
    y = 1.5 + sum(gen.normal(0, 0.3 / k) * np.cos(k * s + gen.uniform(0, 6.28)) for k in range(1, 5))
    return x, y


def main(quick=False):
    print(toy_title(__file__), "\n")
    gen = rng(904)
    days = [wander(gen) for _ in range(50 if quick else 2000)]
    known = np.array([feelings(x, y, 0.0) for x, y in days])
    new = np.array([feelings(x, y, 1.0) for x, y in days])
    back = np.array([feelings(x[::-1], y[::-1], 1.0) for x, y in days])
    print(f"  {len(days):,} random days that end where they began")
    print(f"  known formula: the largest leftover is {left_over(np.abs(known).max())}")
    print(f"  with the turning term: leftovers spread by {new.std():.2f}, and average {new.mean():+.2f}")
    print(f"  the same day lived in reverse order leaves the opposite: correlation {np.corrcoef(new, back)[0, 1]:.2f}\n")
    if quick:
        return
    s = np.linspace(0, 2 * np.pi, 400)
    x, y = 1.5 + 0.8 * np.cos(s), 1.5 + 0.6 * np.sin(s)
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.7))
    ax[0].fill(x, y, color=GREEN, alpha=0.15, lw=0)
    ax[0].plot(x, y, color=BLUE, lw=2.4)
    for i in (40, 140, 240, 340):
        ax[0].annotate("", (x[i + 6], y[i + 6]), (x[i], y[i]), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=2.4))
    ax[0].text(1.5, 1.5, "area = what the\nday leaves behind", ha="center", va="center", fontsize=10, color=INK)
    ax[0].plot([x[0]], [y[0]], "o", ms=10, color=ORANGE, mec="white")
    ax[0].text(x[0] - 0.06, y[0], "start\nand end", ha="right", va="center", fontsize=9.5, color=INK)
    clean(ax[0], "hunger", "loneliness", "A day is a loop through your needs")
    ax[1].hist(new, bins=50, color=BLUE)
    ax[1].axvline(0, color=ORANGE, lw=2.6)
    ax[1].text(0.03, ax[1].get_ylim()[1] * 0.97, "known formula:\nevery day sums to 0", fontsize=9.5, color=INK, va="top")
    clean(ax[1], "feeling left over at the end of the day", "days out of 2,000", "2,000 made-up days, all ending where they began")
    fig.suptitle("In the known formula good and bad always cancel; one new term lets a day leave something", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
