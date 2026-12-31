"""Level 1 - Eight sizes, seven questions.
Status: [Proposed here]. What each size predicts is this study's own reading, written out so anyone can change it.

Eight answers to "how big a part is consciousness of the fundamental?" are asked seven yes-or-no
questions. 1 = yes, 0 = no, None = the idea does not say. A question splits two sizes when one says
yes and the other no. We count how many of the 28 pairs each question splits, find the smallest
set of questions that splits as many as can be split, and ask how much lost memory spoils the gap test.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, toy_title  # noqa: E402

from itertools import combinations  # noqa: E402

from _weird import BLUE, INK, ORANGE, blank, finish  # noqa: E402

ASKS = ("Can it truly stop?", "Does a rock have some?", "Does it come in amounts?", "Is there a first moment of it?",
        "Is there a third thing, not mind or matter?", "Is it the same in everyone?", "Does arrangement decide where?")
SIZES = {
    "the whole of it": (0, 1, 0, 0, 0, 1, 0),
    "one side of it": (0, 1, 0, 0, 0, 1, 0),
    "a sliver: thread": (0, 1, 0, 0, 1, 1, 0),
    "a sliver: spots": (1, 0, None, 1, 1, None, 1),
    "a minor ingredient": (1, None, 1, None, None, 0, None),
    "only a possibility": (1, 0, 1, 1, 0, 0, 1),
    "an edge": (1, 0, 0, 1, 1, 1, 1),
    "a share that changes": (0, 1, 1, 0, None, 1, 0),
}


def splits(i):
    names = list(SIZES)
    return {(a, b) for a, b in combinations(names, 2)
            if None not in (SIZES[a][i], SIZES[b][i]) and SIZES[a][i] != SIZES[b][i]}


def main(quick=False):
    print(toy_title(__file__) + "\n")
    every = [splits(i) for i in range(len(ASKS))]
    can = set().union(*every)
    pairs = len(SIZES) * (len(SIZES) - 1) // 2
    for ask, s in zip(ASKS, every):
        print(f"   {ask:<46} splits {len(s):>2} of {pairs} pairs")
    never = [p for p in combinations(SIZES, 2) if p not in can]
    print(f"\n   all seven together split {len(can)}. Never split:", "; ".join(" / ".join(p) for p in never))
    best = next(c for r in range(1, len(ASKS) + 1) for c in combinations(range(len(ASKS)), r)
                if len(set().union(*(every[i] for i in c))) == len(can))
    print(f"   fewest questions that do as well ({len(best)}):", "; ".join(ASKS[i] for i in best))
    gap = {name: SIZES[name][0] for name in SIZES}
    never_stop = [n for n, v in gap.items() if v == 0]
    print(f"\n   'Can it truly stop?' makes only two groups: {len(never_stop)} say no, {len(gap) - len(never_stop)} say yes.")
    print("   And a gap in memory looks the same as a gap in awareness. If an experience is wholly forgotten with")
    print("   chance q, then 37 reports of 'nothing' favour a true stop over lost memory by only q^-37:")
    for q in (1.0, 0.95, 0.78):
        print(f"      forgotten {100 * q:3.0f} % of the time: {q ** -37:,.0f} to 1")
    print(f"\nIn one line: one question splits at most {max(len(s) for s in every)} of {pairs} pairs; {len(best)} questions do all that can be done, and {len(never)} pairs stay unsplit.")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(11, 7))
    for r, (name, row) in enumerate(SIZES.items()):
        for c, v in enumerate(row):
            colour = {1: BLUE, 0: "#f7c3a7", None: "#ededed"}[v]
            ax.add_patch(plt.Rectangle((c, -r), 0.94, 0.9, color=colour))
            ax.text(c + 0.47, -r + 0.45, {1: "yes", 0: "no", None: "open"}[v], ha="center", va="center",
                    color="white" if v == 1 else INK)
        mine = "sliver" in name
        ax.text(-0.1, -r + 0.45, name, ha="right", va="center", fontweight="bold" if mine else "normal",
                color=ORANGE if mine else INK)
    heads = ("truly\nstops?", "in a\nrock?", "in\namounts?", "a first\nmoment?", "a third\nthing?", "same in\neveryone?", "arrangement\ndecides?")
    for c, h in enumerate(heads):
        ax.text(c + 0.47, 1.05, h, ha="center", va="bottom", fontsize=11, color=INK)
    ax.set_xlim(-2.9, 7)
    ax.set_ylim(-7.1, 2)
    blank(ax)
    finish(fig, __file__, "How each size of consciousness would show itself (the author's view in orange).", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
