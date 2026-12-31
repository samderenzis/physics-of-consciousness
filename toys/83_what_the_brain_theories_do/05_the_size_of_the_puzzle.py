"""Level 5 - the puzzle is as big as what you can't say.
Status: [Proposed here].

If the mystery of experience comes from a report that is poorer than the state, then its size can be
worked out: the share of pairs that feel different and get the same words. The toy measures it in a
small made-up mind, puts rough counts for real senses into the same formula, and shows the one place
where this account and a real extra ingredient give different answers.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

# states a person can tell apart, everyday words for them. Round figures from general knowledge, to a factor of ten
SENSES = {"colour": (2e6, 11), "pitch of a note": (1400, 7), "strength of pain": (20, 5), "whole numbers to 100": (100, 100)}


def puzzle(states, words):
    """Share of random pairs of states that differ, and yet get the same word (even spread)."""
    return max(0.0, (1 / words - 1 / states)) / (1 - 1 / states)


def made_up(bits, line, pairs, seed):
    """A mind with 2**bits states and a report line of `line` bits that keeps the top bits."""
    r = rng(seed)
    a, b = r.integers(0, 2 ** bits, (2, pairs))
    differ = a != b
    return ((a >> (bits - line)) == (b >> (bits - line)))[differ].mean()


def main(quick=False):
    print(toy_title(__file__))
    pairs, bits = (20000 if quick else 400000), 10
    lines = np.arange(0, bits + 1)
    got = np.array([made_up(bits, k, pairs, k) for k in lines])
    want = np.array([puzzle(2 ** bits, 2 ** k) for k in lines])
    print(f"  a mind of {bits} bits: measured puzzle agrees with the formula to {np.abs(got - want).max():.4f}")
    print(f"  report line of 0 bits: {got[0]:.2f}; 3 bits: {got[3]:.3f}; {bits} bits: {got[-1]:.3f}")
    for k, (s, w) in SENSES.items():
        lost = np.log2(s) - np.log2(w)
        print(f"  {k}: {np.log2(s):.1f} bits felt, {np.log2(w):.1f} said, {lost:.1f} left unsaid ({100 * lost / np.log2(s):.0f} %)")
    extra = 0.25
    fig, ax = plt.subplots(1, 2, figsize=(11, 5.4))
    names = list(SENSES)
    y = np.arange(len(names))[::-1]
    felt = [np.log2(SENSES[k][0]) for k in names]
    said = [np.log2(SENSES[k][1]) for k in names]
    ax[0].barh(y, felt, color=ORANGE, height=0.55)
    ax[0].barh(y, said, color=BLUE, height=0.55)
    ax[0].set_yticks(y, names)
    ax[0].text(said[0] + 0.4, y[0], "can't be said", va="center", color="white")
    ax[0].text(0.15, y[0] + 0.33, "said", color=BLUE, va="bottom")
    ax[0].set(xlabel="bits", title="What is felt, and what gets into words", ylim=(-0.5, 3.8))
    faint_grid(ax[0], "x")
    ax[1].plot(lines, want, "o-", color=BLUE)
    ax[1].plot(lines, extra + (1 - extra) * want, "o-", color=ORANGE)
    ax[1].text(4.6, 0.1, "only a poor report", color=BLUE)
    ax[1].text(4.2, 0.37, "something more is there", color=ORANGE)
    ax[1].set(xlabel="how much the report can carry, bits", ylabel="puzzle left", title="Widen the report line and see", ylim=(0, 1.05))
    faint_grid(ax[1])
    print(f"  the test: with a full report line the puzzle is {want[-1]:.2f} if illusionism is right, {extra:.2f} (made up) if not")
    ax[1].axhline(0, color=SOFT, lw=0.8)
    finish(fig, __file__, "If the mystery is only missing words, a mind that could say everything would not be puzzled", 74)


if __name__ == "__main__":
    main(quick=quick_flag())
