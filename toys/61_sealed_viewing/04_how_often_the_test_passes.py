"""Level 4 - how often the test passes by luck, and how often if the ability is real.
Status: [Proposed here].

A session is four yes/no answers. The bar is the smallest number right that luck
reaches less than once in 100 tests. Each test is then simulated in full, card
by card, for a viewer with a strong habit of answering one way and no ability,
and for viewers whose answers are right with chance p. The last line shows what
stopping whenever you are ahead does to the luck figure.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402
from scipy.stats import binom  # noqa: E402

SESSIONS, PER, HABIT = 250, 4, (0.8, 0.7, 0.6, 0.75)
REAL = {0.5146: "as in the half set aside", 0.5283: "as in the whole record", 0.5438: "as in the first half", 0.55: "one point in 20", 0.60: "strong"}


def bar(tries):
    return int(binom.isf(0.01, tries, 0.5)) + 1


def main(quick=False):
    g, runs = rng(4), 400 if quick else 20000
    tries, need = SESSIONS * PER, bar(SESSIONS * PER)
    print(f"THE TEST: {SESSIONS} sessions, {tries:,} answers, pass at {need} right (luck gets there {binom.sf(need - 1, tries, 0.5):.2%})")
    passed = 0
    path_pass = 0
    for _ in range(runs):
        cards = g.integers(0, 16, SESSIONS)
        bits = (cards[:, None] >> np.arange(3, -1, -1)) & 1
        right = ((g.random((SESSIONS, PER)) > HABIT) == bits).sum(1)
        passed += right.sum() >= need
        n = PER * np.arange(1, SESSIONS + 1)
        z = (np.cumsum(right) - n / 2) / np.sqrt(n / 4)
        path_pass += (z[19::5] > 2.326).any()
    print(f"  no ability, strong habits: passes {passed / runs:.2%} of {runs:,} tests; if you may stop when ahead: {path_pass / runs:.1%}")
    for p, why in REAL.items():
        sim = (g.binomial(tries, p, runs) >= need).mean()
        n80 = next(s for s in range(10, 20001, 10) if binom.sf(bar(s * PER) - 1, s * PER, p) >= 0.8)
        print(f"  really right {p:.1%} ({why}): passes {sim:.0%}; sessions for an 80 % chance of passing about {n80:,}")
    s = np.arange(25, 1501, 25)
    fig, ax = plt.subplots(figsize=(10.5, 5.8))
    for (p, why), c in zip(REAL.items(), ("0.75", "0.55", "#8bb9ee", "#257de0", "#0b3f80")):
        y = [100 * binom.sf(bar(k * PER) - 1, k * PER, p) for k in s]
        ax.plot(s, y, color=c, lw=2.3)
        ax.text(1515, {0.5146: y[-1], 0.5283: 84, 0.5438: 90, 0.55: 96, 0.60: 102}[p], f"{100 * p:.1f} % right, {why}", color=c if c != "0.75" else "0.5", va="center", fontsize=10.5)
    ax.plot(s, [100 * binom.sf(bar(k * PER) - 1, k * PER, 0.5) for k in s], color="#c0392b", lw=2)
    ax.text(1515, 2.5, "luck alone", color="#c0392b", va="center", fontsize=10.5)
    ax.axvline(SESSIONS, color="0.4", lw=1, ls=":")
    ax.text(SESSIONS + 12, 104, f"our test, {SESSIONS} sessions", fontsize=10.5, color="0.3", va="center")
    ax.set(xlabel="sessions", ylabel="chance of passing the test (%)", ylim=(0, 108), xlim=(0, 2250), xticks=range(0, 1501, 250))
    ax.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)
    return need


if __name__ == "__main__":
    main(quick=quick_flag())
