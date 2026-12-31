"""Level 4 - do writers reach for what can't be said when they want a mystery?
Status: [Proposed here].

One idea says a sense is puzzling in step with what words leave out. If so, the least sayable senses
should be the favourite examples of a mystery. The toy sets the order wanted beside how often each
sense stands next to the word "qualia" in PubMed titles and abstracts. The mark was fixed first.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, toy_title  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

# sense: (place in the order wanted, 1 = least sayable; PubMed records on 31 December 2026)
SENSES = {"smell": (1, 2), "colour": (2, 26), "sound": (3, 18), "pain": (4, 13), "number": (5, 1)}


def rank_link(a, b):
    """Rank correlation without ties."""
    ra, rb = np.argsort(np.argsort(a)), np.argsort(np.argsort(b))
    n = len(a)
    return 1 - 6 * ((ra - rb) ** 2).sum() / (n * (n * n - 1))


def main(quick=False):
    print(toy_title(__file__))
    want = np.array([-v[0] for v in SENSES.values()])
    seen = np.array([v[1] for v in SENSES.values()])
    for k, (place, n) in SENSES.items():
        print(f"  {k:7s} wanted at place {place}, found {n:2d} times")
    both = rank_link(want, seen)
    print(f"  rank link {both:.2f}; win at 0.90, loss at 0.30: undecided")
    print(f"  without smell {rank_link(want[1:], seen[1:]):.2f}: smell alone breaks the order (seen after the fact)")
    total = seen.sum()
    print(f"  only {total} mentions in all, and people write about what they know, so this can't settle it")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(10, 6))
    x = np.arange(len(SENSES))
    ax.bar(x, seen, color=[ORANGE] + [BLUE] * 4, width=0.6)
    for k, n in zip(x, seen):
        ax.text(k, n + 0.5, str(n), ha="center")
    ax.annotate("should be the tallest", (0, 4.4), (0, 14), ha="center", color=ORANGE, arrowprops={"arrowstyle": "->", "color": ORANGE})
    ax.set_xticks(x, list(SENSES))
    ax.set(xlabel="hardest to put into words   ...   easiest", ylabel="times named beside \"qualia\"")
    ax.text(4.4, 24, "PubMed titles and abstracts", ha="right", color=SOFT)
    faint_grid(ax)
    finish(fig, __file__, "Four senses fall in the right order. Smell, the hardest to say, is hardly mentioned", 58)


if __name__ == "__main__":
    main(quick=quick_flag())
