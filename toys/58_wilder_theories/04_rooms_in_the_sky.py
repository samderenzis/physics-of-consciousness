"""Level 4 - one presence, cut into rooms by the growing universe.
Status: [Speculative].

Suppose bare presence is the still pattern of everything that can still answer everything
else. The universe is speeding up, so places are leaving each other's reach for good. The
toy uses the standard cosmology to ask when our patch of sky stopped being one room, and
how many separate rooms it makes as time goes on. The cosmology is established; reading a
room as a presence is speculation.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, MUTED, ORANGE, clean  # noqa: E402

H0, OM, OR = 67.4, 0.315, 9.2e-5          # Planck 2018; radiation includes neutrinos
OL = 1 - OM - OR
GYR = 977.8 / H0                          # one Hubble time, billion years (and billion light-years)


def expansion(a):
    """Growth rate in units of today's."""
    return np.sqrt(OR / a ** 4 + OM / a ** 3 + OL)


def total(f, lo, hi, n=200000):
    """Integral of f over ln(a) by the trapezium rule."""
    x = np.linspace(np.log(lo), np.log(hi), n)
    y = f(np.exp(x))
    return np.sum((y[1:] + y[:-1]) / 2) * (x[1] - x[0])


def age(a):
    """Billion years since the start."""
    return GYR * total(lambda s: 1 / expansion(s), 1e-10, a)


def reach(a):
    """Comoving distance a signal sent now can ever cover, in billion light-years."""
    return GYR * total(lambda s: 1 / (s * expansion(s)), a, a * 1e9)


def main(quick=False):
    print(toy_title(__file__), "\n")
    seen = GYR * total(lambda s: 1 / (s * expansion(s)), 1e-10, 1.0)
    print(f"  The patch of sky we can see is {seen:.1f} billion light-years in radius today.")
    print(f"  A signal sent today can ever reach {reach(1.0):.1f} billion light-years.\n")
    lo, hi = 1e-4, 1.0
    for _ in range(40):
        mid = np.sqrt(lo * hi)
        lo, hi = (mid, hi) if reach(mid) > seen else (lo, mid)
    first = age(lo)
    print(f"  Our patch stopped being one room {first:.2f} billion years after the start (redshift {1/lo-1:.1f}).\n")
    print("  age, billion years   rooms our patch makes")
    ages, rooms = [], []
    for a in (0.2, 0.5, 1.0, 2.0, 5.0, 20.0, 100.0):
        ages.append(age(a))
        rooms.append(max((seen / reach(a)) ** 3, 1))
        print(f"  {ages[-1]:18.1f} {rooms[-1]:23,.0f}")
    print()
    if quick:
        return
    a = np.logspace(-1.7, 1.6, 70)
    t, r = np.array([age(x) for x in a]), np.array([max((seen / reach(x)) ** 3, 1) for x in a])
    fig, ax = plt.subplots(figsize=(9.5, 4.8))
    ax.plot(t, r, color=BLUE, lw=2.4)
    ax.plot([first], [1], "o", ms=10, color=ORANGE, mec="white", mew=1.5)
    ax.annotate("first split", (first, 1), (first + 1.6, 1.0), fontsize=9.5, color=INK)
    ax.plot([age(1.0)], [(seen / reach(1.0)) ** 3], "o", ms=10, color=BLUE, mec="white", mew=1.5)
    ax.annotate(f"today: {(seen/reach(1.0))**3:.0f} rooms", (age(1.0), (seen / reach(1.0)) ** 3), (15.5, 13), fontsize=9.5, color=INK)
    ax.set_yscale("log")
    ax.set_yticks([1, 10, 100, 1000, 1e4, 1e5])
    ax.set_yticklabels(["1", "10", "100", "1,000", "10,000", "100,000"])
    ax.minorticks_off()
    ax.set_xlim(0, 60)
    ax.set_ylim(0.8, 2e5)
    ax.text(40, 4, "parts of the sky in different\nrooms can never again\nanswer each other", fontsize=9.5, color=MUTED)
    clean(ax, "age of the universe, billion years", "separate rooms in our patch of sky", "")
    fig.suptitle("If there is one presence, the growing universe is cutting it into rooms", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
