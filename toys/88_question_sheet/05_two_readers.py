"""Level 5 - Two readers who can't see the guesses: what their disagreement does to a real difference.

Status: [Proposed here] Assumes the two readers slip independently.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402


def main(quick=False):
    r = rng(8305)
    n = 20000 if quick else 200000
    fig, ax = plt.subplots(figsize=(10, 5.4))
    agree = np.linspace(.5, 1, 51)
    right = (1 + np.sqrt(np.clip(2 * agree - 1, 0, None))) / 2      # both right or both wrong: a^2 + (1-a)^2
    shrink = 2 * right - 1
    ax.plot(100 * agree, 20 * shrink, color=BLUE, lw=3)
    for g in (.70, .80, .90):
        a = (1 + np.sqrt(2 * g - 1)) / 2
        x = r.random((2, n)) < np.array([[.60], [.40]])
        seen = np.where(r.random((2, n)) < a, x, ~x).mean(1)
        print(f"readers agree on {100*g:.0f} %: each is right {100*a:.0f} % of the time, a real gap of 20 points looks like {20*(2*a-1):.1f} (by dice {100*(seen[0]-seen[1]):.1f}), and {1/(2*a-1)**2:.1f} times the people are needed")
        ax.plot(100 * g, 20 * (2 * a - 1), "o", color=ORANGE, ms=12)
        ax.text(100 * g + 1, 20 * (2 * a - 1) - 1.5, f"{20*(2*a-1):.0f} points,\n{1/(2*a-1)**2:.1f} times the people", color=ORANGE, va="top")
    ax.axhline(20, color=SOFT, ls="--")
    ax.text(51, 20.3, "the real gap", color=SOFT)
    ax.set_xlim(50, 104)
    ax.set_ylim(0, 23)
    ax.set_xlabel("marks on which two readers agree, %")
    ax.set_ylabel("how big a real 20-point gap looks")
    faint_grid(ax)
    finish(fig, __file__, "Careless reading hides real differences. Below 9 in 10 agreement, fix the rules before counting.", 62)


if __name__ == "__main__":
    main(quick=quick_flag())
