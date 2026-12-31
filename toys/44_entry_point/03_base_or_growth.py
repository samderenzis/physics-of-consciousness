"""Level 3 - a constant base with growing awareness, against consciousness that grows.
Status: [Proposed here] (labels as in the README's label table).

Two stories about the same child, from birth to 3 years.
  Base story    (this study's author): the base B is full from the start; awareness a(t) grows.
  Growth story  the base itself grows with it:  B(t) = b0 + (1 - b0) a(t).
First: with one measure, whose reading is gain times base, the two are the same
curve and no data can separate them. Second: with a second marker that reads the
base without going through awareness, they separate at once. The marker's spread is
taken from section 10's table: waking to dreamless sleep moves it by 0.28 with a
spread of 0.055 between people, so its full range is about 5 spreads.
Third: whether such a marker exists at birth.
All curves and children here are simulated.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import left_over, np, plt, quick_flag, rng, savefig  # noqa: E402
from scipy.stats import norm  # noqa: E402

BLUE, ORANGE = "#257de0", "#f47230"
MONTHS = np.array([0.0, 3, 6, 12, 18, 24, 36])
RANGE = 0.28 / 0.055                                # marker range in spreads, section 10
MID, WIDTH = 18.0, 4.5                              # when awareness is half grown, months


def awareness(t):
    return 1 / (1 + np.exp(-(t - MID) / WIDTH))


def growth(t, b0):
    return b0 + (1 - b0) * awareness(t)


def pick_rate(b0, per_age, truth, gen, runs):
    """Share of simulated studies in which the better-fitting story is the true one."""
    t = np.repeat(MONTHS, per_age)
    a = awareness(t)
    a0 = a - a.mean()
    level = 1.0 if truth == "base" else growth(t, b0)
    y = RANGE * level + gen.normal(size=(runs, len(t)))
    y0 = y - y.mean(1, keepdims=True)
    slope = (y0 * a0).sum(1) / (a0 ** 2).sum()
    expected = RANGE * (1 - b0)                     # the slope the growth story predicts
    says_growth = slope > expected / 2
    return np.mean(says_growth if truth == "growth" else ~says_growth)


def children_needed(b0, gen, runs):
    def good(k):
        return min(pick_rate(b0, k, w, gen, runs) for w in ("base", "growth")) >= 0.9
    lo, hi = 0, 1
    while not good(hi):
        lo, hi = hi, 2 * hi
    while hi - lo > 1:
        mid = (lo + hi) // 2
        lo, hi = (lo, mid) if good(mid) else (mid, hi)
    return hi


def main(quick=False):
    gen = rng(4103)
    runs = 1000 if quick else 6000
    t = np.linspace(0, 36, 145)
    base_reading = awareness(t) * 1.0               # gain grows, base full
    b = growth(t, 0.1)
    growth_reading = (awareness(t) / b) * b         # gain and base both change
    print("ONE MEASURE")
    print(f"  largest difference between the two stories' readings: {left_over(np.max(abs(base_reading - growth_reading)))}")
    print("  A reading of gain times base cannot say which of the two grew, however many children are measured.")

    print("\nTWO MEASURES: add a marker that reads the base directly")
    print(f"  its range from dreamless sleep to waking is {RANGE:.1f} times the spread between people")
    print("  if the newborn's base is    children in all to tell the stories apart (9 in 10, both ways)")
    need = {}
    for b0 in (0.5, 0.8, 0.9, 0.95):
        need[b0] = children_needed(b0, gen, runs)
        print(f"    {b0:4.0%} of the adult's {need[b0] * len(MONTHS):8d}   ({need[b0]} at each of {len(MONTHS)} ages)")
    print("\n  To claim 'no growth' and not just 'none seen', the two ages must agree within a stated margin:")
    for m in (0.25, 0.10, 0.05):
        d = m * RANGE
        n = 2 * (norm.ppf(0.95) + norm.ppf(0.90)) ** 2 / d ** 2
        print(f"    within {m:4.0%} of the range: {int(np.ceil(n)):4d} newborns and as many adults")

    print("\nDOES SUCH A MARKER EXIST?")
    print("  In adults, yes: how rich the brain's answer to a nudge is. It is high awake and dreaming, low in dreamless sleep.")
    print("  At 3 to 4 months it behaves the same way. In newborns it is the other way round: richest in the bursts of sleep")
    print("  (Rossi Sebastiano et al. 2026). So today it cannot be read as a base marker at birth.")
    print("  And a base that stayed full even in dreamless sleep would leave this marker, and every known one, with nothing to read.")

    fig, ax = plt.subplots(1, 3, figsize=(15.6, 4.9))
    a = ax[0]
    a.plot(t, base_reading, color=BLUE, lw=6, alpha=0.45, label="base full, awareness grows")
    a.plot(t, growth_reading, color=ORANGE, lw=2, ls="--", label="both grow")
    a.set(title="One measure: the same curve", xlabel="months after birth", ylabel="score on a self-recognition test")
    c = ax[1]
    b0, per = 0.5, 6
    for lab, col, f, dx in (("base full, awareness grows", BLUE, lambda q: np.ones_like(q), -0.35), ("both grow", ORANGE, lambda q: growth(q, b0), 0.35)):
        c.plot(t, f(t), color=col, lw=2.5, label=lab)
        ages = np.repeat(MONTHS, per)
        c.plot(ages + dx, f(ages) + gen.normal(size=len(ages)) / RANGE, "o", color=col, ms=5, alpha=0.55, mec="white", mew=0.5)
    c.set(title="A marker of the base: two different curves", xlabel="months after birth", ylabel="share of the adult waking level")
    d = ax[2]
    k = np.arange(len(need))
    v = [need[q] * len(MONTHS) for q in need]
    d.bar(k, v, 0.55, color=BLUE)
    for i, q in enumerate(v):
        d.text(i, q + max(v) * 0.02, f"{q}", ha="center", fontsize=10)
    d.set_xticks(k, [f"{q:.0%}" for q in need])
    d.set(title="Children needed to tell them apart", xlabel="newborn's base, as a share of the adult's, if it does grow", yticks=[])
    for q in ax:
        q.spines[["top", "right"]].set_visible(False)
    d.spines["left"].set_visible(False)
    a.set_ylim(0, 1.25)
    c.set_ylim(0, 1.9)
    a.legend(frameon=False, loc="upper left", fontsize=9)
    c.legend(frameon=False, loc="upper left", fontsize=9)
    c.text(36, 0.03, "simulated children", ha="right", fontsize=8.5, color="0.4")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
