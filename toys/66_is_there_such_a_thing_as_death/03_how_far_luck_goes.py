"""Level 3 - How far luck goes: a child's words about a past life, and a face seen at the hour of death.
Status: [Proposed here] (labels as in the README's label table).

In studied cases about 77 % of a child's statements about a past life turn out right for the person who is
found. The first half asks how many ordinary dead people the same words would fit, which nobody has
measured, and works out where luck stops being enough. The second half takes the 1894 survey of about
17,000 people, where 1 in 43 visions of a living person fell within twelve hours of that person's death, and
asks what worry about someone gravely ill and dates that drift together would have to amount to.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.stats import binom  # noqa: E402

from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, GREEN, INK, MUTED, ORANGE, clean  # noqa: E402

RIGHT = 0.767          # share of statements right where a record was made first
AFTER = 0.784          # share right where it was not
RADIUS = 25.0          # km, median distance between the two homes
PEOPLE, DEATHS, YEARS = 400.0, 0.009, 3.0  # people per square km, deaths a year each, years searched: round figures
SEEN, FORGOTTEN = 322, 4      # visions of a known person reported, and the committee's factor for forgotten ones
HITS_RAW, HITS = 62, 30       # with a death, as reported, and after the committee's own cuts
LUCK = 1 / 19000              # chance that a given person dies in a given 24 hours


def pool():
    """How many people died near enough and recently enough to be found."""
    return np.pi * RADIUS**2 * PEOPLE * DEATHS * YEARS


def lucky(p, k):
    """Expected number of dead people for whom at least the usual share of k statements is right by luck."""
    need = int(np.ceil(RIGHT * k - 1e-9))
    return pool() * binom.sf(need - 1, k, p)


def edge(k):
    """How often a statement must fit an ordinary dead person before luck finds one match."""
    p = np.linspace(0.01, 0.95, 2000)
    return p[np.argmax(lucky(p, k) >= 1)]


def a_childs_words(quick, ax):
    """How many dead people a child's words would fit by luck."""
    print(f"  Dead people within reach of a search: about {pool():,.0f}")
    print(f"  Written down first: {RIGHT:.1%} right. Not written first: {AFTER:.1%} right.")
    print("  Memory reshaped afterwards should have pushed the second well above the first. It didn't.\n")
    ks = (8, 15, 25, 40)
    print("  A statement has to fit this share of ordinary dead people before luck finds one good match:")
    for k in ks:
        print(f"    {k:2d} statements: {edge(k):.0%}")
    print("\n  Dead people who would fit 15 statements by luck:")
    for p in (0.1, 0.2, 0.3, 0.4, 0.5):
        print(f"    each statement fits {p:.0%} of people: {lucky(p, 15):,.4f}")
    print("\n  'I had a brother' fits most people. A right name or a right way of dying fits very few.\n")
    if quick:
        return
    p = np.linspace(0.05, 0.6, 200)
    for k, col in zip(ks, (ORANGE, BLUE, GREEN, MUTED)):
        ax.plot(p * 100, lucky(p, k), color=col, lw=2.4, label=f"{k} statements")
    ax.legend(frameon=False, loc="lower right")
    ax.axhline(1, color=INK, lw=1)
    ax.text(48.5, 0.12, "above this line,\nluck alone finds someone", fontsize=9.5, color=INK)
    ax.set_yscale("log")
    ax.set_ylim(1e-6, 3e4)
    clean(ax, "how many ordinary dead people one statement fits (%)", "dead people who would fit by luck", "")
    ax.set_title("Past-life matches: everything hangs on how ordinary the child's words are", fontsize=10.5, loc="left")


def hits(worry, daily, window):
    """Visions expected near a death when a share of them are of someone gravely ill and dates drift by some days."""
    per_day = worry * daily + (1 - worry) * LUCK
    return SEEN * FORGOTTEN * (1 - (1 - per_day) ** window)


def hour_of_death(quick, ax):
    """What worry and loose dates would need to be to give the survey's count."""
    total = SEEN * FORGOTTEN
    print(f"  Visions, with forgotten ones allowed for: {total:,}")
    print(f"  With a death: {HITS_RAW} as reported, {HITS} after cuts, which is 1 in {total / HITS:.0f}")
    print(f"  Expected by luck: {total * LUCK:.3f}. The finding is {HITS / (total * LUCK):.0f} times that.\n")
    print(f"  Dates drifting together, and nothing else, would need a window of {HITS / total / LUCK:.0f} days.")
    print("  Worry about someone gravely ill does far better. Share of visions that must be of such a person:")
    grid = np.linspace(0, 1, 2001)
    for daily in (1 / 60, 1 / 20):
        for window in (1, 3, 7):
            y = hits(grid, daily, window)
            ok = grid[np.argmax(y >= HITS)] if y.max() >= HITS else None
            txt = f"{ok:.0%}" if ok is not None else "not possible"
            print(f"    1 in {1 / daily:.0f} die each day, dates good to {window} day{'s' if window > 1 else ''}: {txt}")
    print("\n  The survey's page read here gives no count of who knew that the person was ill.\n")
    if quick:
        return
    for window, col in ((1, MUTED), (3, BLUE), (7, ORANGE)):
        y = hits(grid, 1 / 20, window)
        ax.plot(grid * 100, y, color=col, lw=2.6)
        i = np.argmin(abs(y - 52)) if y.max() > 52 else len(grid) - 1
        ax.text(grid[i] * 100 + 0.8, min(y[i], 52) - 2.5, f"dates good to\n{window} day{'s' if window > 1 else ''}", fontsize=9.5, color=INK)
    ax.axhspan(HITS, HITS_RAW, color=MUTED, alpha=0.15, lw=0)
    ax.text(56, HITS + 1.5, "what the survey found, after cuts and before", fontsize=9.5, color=INK)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 70)
    clean(ax, "visions that were of someone known to be gravely ill (%)", "visions that fall on a death", "")
    ax.set_title("Luck cannot explain the 1894 survey. Worry and loose dates could", fontsize=10.5, loc="left")


def main(quick=False):
    print(toy_title(__file__), "\n")
    fig = None if quick else plt.figure(figsize=(9.5, 10))
    g = None if quick else fig.add_gridspec(2, 1)
    a_childs_words(quick, None if quick else fig.add_subplot(g[0]))
    hour_of_death(quick, None if quick else fig.add_subplot(g[1]))
    if quick:
        return
    fig.suptitle("Two old findings, and what an ordinary cause would need", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
