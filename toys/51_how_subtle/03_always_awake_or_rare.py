"""Level 3 - always on, awake only, or only in rare moments: which hides best?
Status: [Proposed here] (labels as in the README's label table).

Three pushes with the same average effect are looked for by averaging near ties:
  always on    nothing to compare with, so averaging never finds it, but a push that
               never changes also cannot carry which way to choose
  awake only   compare with the same brain unaware: n = 2 K p(1-p) / shift^2 a side
  rare         takes one moment in M completely: average shift 1/(2M), n = K M^2
with K = (z_a + z_b)^2, one-sided 0.005 and 80 % power, p = 1/2.
If the rare moments can be marked in advance, a handful of marked cases is enough.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402
from scipy.stats import binom, norm  # noqa: E402

BLUE, ORANGE, INK, MUTED, GRID = "#257de0", "#f47230", "#191919", "#666666", "#dddddd"
ALPHA, POWER = 0.005, 0.8
K = (norm.isf(ALPHA) + norm.ppf(POWER)) ** 2


def one_sample(shift):
    return K * 0.25 / shift ** 2


def found(shift, n, gen, runs=4000):
    """How often a push of this size is caught in n near ties."""
    hits = gen.binomial(int(n), 0.5 + shift, runs)
    return np.mean((hits / n - 0.5) / np.sqrt(0.25 / n) > norm.isf(ALPHA))


def marked_cases():
    """Fewest marked moments, all going the push's way, that clear the same bar."""
    n = 1
    while binom.sf(n - 1, n, 0.5) > ALPHA:
        n += 1
    return n


def main(quick=False):
    print(toy_title(__file__), "\n")
    gen = rng(362)
    base = one_sample(0.01)
    print(f"  A push that sways one near tie in 100, direction known: {base:,.0f} near ties; toy check finds it {found(0.01, base, gen):.0%} of the time")
    print(f"  Awake against unaware, no direction known: {2*base:,.0f} on each side")
    print("  Always on: no number of trials, because the shift is in both arms\n")
    every = np.array([10, 50, 100, 1000, 10000])
    for m in every:
        print(f"  Takes one moment in {m:>6,}: {one_sample(0.5/m):>18,.0f} near ties by averaging")
    n_mark = marked_cases()
    print(f"\n  The same moments marked beforehand: {n_mark} in a row is enough at the same bar")
    lapse = 0.05
    seen_free = np.log(0.05) / np.log(1 - 1 / 1000)
    print(f"  Easy choices: trained people slip on 0 to {lapse:.0%}, so a takeover up to one easy choice in {1/lapse:.0f} would be filed as a slip.")
    print(f"  Seeing none in {seen_free:,.0f} watched moments would rule out one in 1,000 (95 %).\n")
    if quick:
        return
    m = np.logspace(0.5, 5, 200)
    fig, ax = plt.subplots(figsize=(8.6, 5))
    ax.loglog(m, one_sample(0.5 / m), color=BLUE, lw=2)
    ax.axhline(n_mark, color=ORANGE, lw=2)
    ax.text(1.2e5, 1.6 * n_mark, f"moments marked beforehand: {n_mark}", ha="right", fontsize=10, color=INK)
    ax.text(700, 2.2e8, "found only by averaging", ha="right", fontsize=10, color=INK)
    ax.set_xticks([10, 100, 1000, 10000, 100000], ["1 in 10", "1 in 100", "1 in 1,000", "1 in 10,000", "1 in 100,000"])
    ax.set_yticks([1e1, 1e3, 1e5, 1e7, 1e9], ["10", "1,000", "100,000", "10 million", "1 billion"])
    ax.set_xlabel("how rarely it acts, when it takes the whole choice")
    ax.set_ylabel("near ties needed to catch it")
    ax.grid(color=GRID, lw=0.6)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.suptitle("[Proposed here] Rare hides better than weak, unless you know when to look", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
