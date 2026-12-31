"""Level 2 - if the world leaned toward being noticed, it would be a telephone.
Status: [Proposed here].

Suppose an outcome that somebody will notice comes up a little more often than its odds. Take two linked
particles far apart. One person decides which of their own outcomes rings a bell. The lean then shows at
the other end at once. The toy finds how small a lean could be seen, and how fast one could talk with it.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402


def chance(chi):
    """Chance of the noticed outcome when both had odds of a half and noticing adds chi to the log odds."""
    return np.exp(chi / 2) / (np.exp(chi / 2) + np.exp(-chi / 2))


def tries_to_see(lean):
    """Tries for a one-sided 5 % test with an 80 % chance of finding it."""
    return (1.645 + 0.842) ** 2 / (4 * lean ** 2)


def bits_per_pair(lean):
    p = 0.5 + lean
    return 1 + p * np.log2(p) + (1 - p) * np.log2(1 - p)


def send(message, lean, pairs, seed):
    """Send yes/no signs by choosing which outcome rings. Returns the share read correctly at the far end."""
    r = rng(seed)
    ups = r.binomial(pairs, np.where(message == 1, 0.5 + lean, 0.5 - lean))
    return ((ups > pairs / 2) == (message == 1)).mean()


def main(quick=False):
    print(toy_title(__file__))
    lean = 0.001
    print(f"  a lean of {lean}: chi = {np.log((0.5 + lean) / (0.5 - lean)):.4f}, chance {chance(np.log((0.5 + lean) / (0.5 - lean))):.4f}")
    print(f"  tries needed to see it: {tries_to_see(lean):,.0f}")
    print(f"  as a telephone: {bits_per_pair(lean):.2e} bits a pair, {1e6 * bits_per_pair(lean):.1f} bits a second at a million pairs a second")
    msg = rng(5).integers(0, 2, 200 if quick else 5000)
    for pairs in (100_000, 1_000_000, 3_000_000):
        print(f"  {pairs:,} pairs a sign: {100 * send(msg, lean, pairs, 6):.1f} % read correctly, whatever the distance")
    x = np.logspace(-6, -1.3, 100)
    fig, ax = plt.subplots(figsize=(11, 5.4))
    ax.loglog(x, tries_to_see(x), color=BLUE)
    ax.loglog(x, 1 / bits_per_pair(x), color=ORANGE)
    ax.plot([lean, lean], [tries_to_see(lean), 1 / bits_per_pair(lean)], "o", color=SOFT)
    ax.text(3e-5, tries_to_see(3e-5) * 2.4, "tries to see that it leans", color=BLUE)
    ax.text(2.2e-6, 1 / bits_per_pair(2.2e-6) * 0.012, "pairs to send one bit\nfaster than light", color=ORANGE, va="top")
    ax.set_xticks([1e-6, 1e-5, 1e-4, 1e-3, 1e-2], ["1 in a million", "", "1 in 10,000", "1 in 1,000", "1 in 100"])
    ax.set_yticks([1e3, 1e6, 1e9, 1e12], ["a thousand", "a million", "a billion", "a trillion"])
    ax.set(xlabel="how far the odds lean toward the outcome that gets noticed", ylabel="")
    faint_grid(ax, "both")
    finish(fig, __file__, "Any lean that could be seen could also be used to talk faster than light", 74)


if __name__ == "__main__":
    main(quick=quick_flag())
