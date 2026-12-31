"""Level 4 - Eight kinds of other universe, and the author's view.
Status: [Proposed here]. The physics of each kind is described as the literature has it; the fit is this study's judgement.

Each kind is asked six questions about the author's view: one vast source, consciousness a small
sliver of it. 1 = yes, 0 = no, None = open. A kind fits without help when the source can lie beneath
it, its worlds may differ in what they hold, and nothing it needs contradicts a timeless source.
The last line is not a multiverse at all: other slivers lying across this same universe.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, toy_title  # noqa: E402

from _weird import BLUE, INK, ORANGE, blank, finish  # noqa: E402

ASKS = ("message\npossible?", "source can\nlie beneath?", "worlds differ\nin slivers?", "a mind there\nis yours?",
        "a sign to\nlook for?", "seen so\nfar?")
KINDS = {
    "space past our horizon": (0, 1, 0, 0, 0, 0),
    "bubbles of inflation": (0, 1, 1, 0, 1, 0),
    "quantum branches": (0, 1, 0, None, 0, 0),
    "sheets in a higher space": (None, 1, 1, 0, 1, 0),
    "one universe after another": (0, 1, None, 0, 1, 0),
    "born inside black holes": (0, 1, 1, 0, 1, 0),
    "all of mathematics": (0, 0, 1, 0, 0, 0),
    "other slivers, right here": (None, 1, 1, 0, 1, 0),
}


def main(quick=False):
    print(toy_title(__file__) + "\n")
    short = [a.replace("\n", " ") for a in ASKS]
    for i, ask in enumerate(short):
        yes = [k for k, row in KINDS.items() if row[i] == 1]
        print(f"   {ask:<26} yes for {len(yes)}: {', '.join(yes) if yes else 'none'}")
    fits = [k for k, r in KINDS.items() if r[1] == 1 and r[2] == 1]
    testable = [k for k in fits if KINDS[k][4] == 1]
    print(f"\n   fit the author's view without help: {len(fits)} of {len(KINDS)} ({', '.join(fits)})")
    print(f"   of those, with something to look for: {len(testable)}")
    print("   Seen so far: none of them. No other universe of any kind has been detected.")
    print("   A message is open in two: gravity could cross between sheets, and slivers here might touch. Neither has been seen.")
    print("   'All of mathematics' is the one clash: there, structure is the bottom layer and nothing lies beneath it.")
    print(f"\nIn one line: six cannot pass a message and two are open, none has been seen, {len(fits)} of {len(KINDS)} fit the author's view, and one of those needs no other universe.")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(11, 7))
    for r, (name, row) in enumerate(KINDS.items()):
        for c, v in enumerate(row):
            colour = {1: BLUE, 0: "#f7c3a7", None: "#ededed"}[v]
            ax.add_patch(plt.Rectangle((c, -r), 0.94, 0.9, color=colour))
            ax.text(c + 0.47, -r + 0.45, {1: "yes", 0: "no", None: "open"}[v], ha="center", va="center",
                    color="white" if v == 1 else INK)
        own = name.startswith("other slivers")
        ax.text(-0.1, -r + 0.45, name, ha="right", va="center", color=ORANGE if own else INK, fontweight="bold" if own else "normal")
    for c, h in enumerate(ASKS):
        ax.text(c + 0.47, 1.05, h, ha="center", va="bottom", fontsize=11, color=INK)
    ax.set_xlim(-2.9, 6)
    ax.set_ylim(-7.1, 2)
    blank(ax)
    finish(fig, __file__, "Other universes, asked about one vast source (orange: no other universe needed).", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
