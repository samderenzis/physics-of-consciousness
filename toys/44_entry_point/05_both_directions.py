"""Level 5 - run it both ways: growing up, going under, coming back, declining, dying.
Status: [Proposed here] (labels as in the README's label table).

A good account of how a mind comes together should also work when it comes apart.
Eight measured facts are set against seven accounts:  +1 it leads you to expect the
fact, 0 it says nothing, -1 the fact counts against it. Every score is this study's
own judgement, made once and not checked by anyone blind to the idea. The program
adds them up, then drops each fact in turn to see how much the order depends on one.
The second part puts mirror self-recognition on one chart from both ends of life.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig  # noqa: E402

BLUE, ORANGE = "#257de0", "#f47230"
ACCOUNTS = ["gathered", "gathered\nand snaps", "tuned\nin", "switched\non", "narrowed", "made by\nthe brain", "full in\nevery state"]
FACTS = [
    # fact, scores in the order above, source
    ("brain signals get simpler before birth", (0, 0, 0, 0, 1, 0, 0), "Frohlich 2024"),
    ("the answer to a sound gets richer, 27 to 35 weeks", (1, 1, 1, 1, -1, 1, 0), "Saadatmehr 2026"),
    ("three changes bunch at 34 to 37 weeks", (1, 1, -1, 1, 0, 1, 0), "toy 44.1"),
    ("newborn's richest answer is in sleep, not awake", (-1, -1, -1, -1, 0, 0, 0), "Rossi Sebastiano 2026"),
    ("dreamless sleep and anaesthesia flatten the answer", (1, 1, 1, 1, -1, 1, -1), "Casali 2013"),
    ("going under and coming back need different doses", (-1, 1, 0, 1, 0, 1, 0), "section 5"),
    ("a burst of linked activity in some dying brains", (0, 0, 0, 0, 1, 0, 0), "Xu 2023: 2 of 4"),
    ("brief clear spells late in dementia", (0, 0, 1, 0, 1, 0, 0), "section 29"),
]
# mirror self-recognition, per cent; toddlers were 18 to 22 months old
UP = [("toddlers,\nVanuatu", 7), ("toddlers,\nCanada", 68)]
DOWN = [("moderately\nsevere", 100, 50), ("severe", 62.5, 100), ("very\nsevere", 0, None)]
SEVERE = (50, 75)                                   # the two studies of the severe stage, 1988 and 1992


def main(quick=False):
    M = np.array([f[1] for f in FACTS])
    names = [a.replace("\n", " ") for a in ACCOUNTS]
    total = M.sum(0)
    print("EIGHT FACTS, SEVEN ACCOUNTS (+1 expected, 0 silent, -1 against)")
    for (fact, row, src) in FACTS:
        print(f"  {fact:52s} {' '.join(f'{v:+d}' if v else ' 0' for v in row)}   [{src}]")
    print("  totals:")
    for i in np.argsort(-total, kind="stable"):
        against = int((M[:, i] < 0).sum())
        lo, hi = min(total[i] - M[:, i]), max(total[i] - M[:, i])
        print(f"    {names[i]:22s} {total[i]:+d}   ({against} against; {lo:+d} to {hi:+d} when any one fact is dropped)")
    best = int(total.max())
    print(f"  The ordinary view, that the brain makes it, comes out on {best:+d}, and nothing beats it here.")
    fund = [i for i in range(len(names)) if names[i] not in ("made by the brain",)]
    top = max(total[i] for i in fund)
    print("  Closest behind: " + " and ".join(names[i] for i in fund if total[i] == top) + f", on {top:+d}.")
    print("  A base that stays full in every state is silent on seven of the eight facts, and the one that speaks counts against it,")
    print("  because silence is what a constant gives you.")

    print("\nKNOWING YOURSELF IN A MIRROR, FROM BOTH ENDS OF LIFE")
    for lab, v in UP:
        print(f"  growing up, {lab.replace(chr(10), ' ')}: {v} %")
    for lab, v, hand in DOWN:
        extra = f"; notice a mark on their own hand: {hand} %" if hand is not None else ""
        v = f"{SEVERE[0]} % and {SEVERE[1]} % in two studies" if lab == "severe" else f"{v} %"
        print(f"  Alzheimer's, {lab.replace(chr(10), ' ')}: {v}{extra}")
    print("  In the severe stage every person noticed the mark on their hand while up to half did not know their own face,")
    print("  so responding outlasts recognising yourself. That is the order the two-track idea expects.")
    print("  The milder group does not fit it: all knew their face and only half reacted to the hand mark.")
    print("  Coming round from anaesthesia does not run in that order: planning skills came back first (Mashour 2021).")

    fig, ax = plt.subplots(1, 2, figsize=(16.2, 6.2), width_ratios=[1.75, 1])
    a = ax[0]
    for r in range(M.shape[0]):
        for c in range(M.shape[1]):
            v = M[r, c]
            if v:
                a.scatter([c], [r], s=430, color=BLUE if v > 0 else ORANGE, zorder=2)
                a.text(c, r, "+" if v > 0 else "\u2212", color="white", ha="center", va="center", fontsize=15, fontweight="bold", zorder=3)
            else:
                a.plot([c], [r], "o", color="0.8", ms=4)
    for c, t in enumerate(total):
        a.text(c, len(FACTS) + 0.05, f"{t:+d}", ha="center", va="center", fontsize=13, color="0.1")
    a.axhline(len(FACTS) - 0.5, color="0.7", lw=1)
    a.set_yticks(list(range(len(FACTS))) + [len(FACTS)], [f[0] for f in FACTS] + ["total"], fontsize=10)
    a.set_xticks(range(len(ACCOUNTS)), ACCOUNTS, fontsize=9.5)
    a.xaxis.tick_top()
    a.tick_params(length=0)
    a.set(xlim=(-0.6, len(ACCOUNTS) - 0.4), ylim=(len(FACTS) + 0.5, -0.6))
    a.spines[:].set_visible(False)
    b = ax[1]
    x = [0, 1, 2.6, 3.6, 4.6]
    v = [q[1] for q in UP] + [q[1] for q in DOWN]
    b.bar(x, v, 0.6, color=BLUE, label="knows own face in a mirror")
    b.plot([3.6, 3.6], SEVERE, color="0.15", lw=1.5)
    hx = [2.6, 3.6]
    b.plot(hx, [DOWN[0][2], DOWN[1][2]], "D", color=ORANGE, ms=10, mec="white", mew=1.5, label="notices a mark on own hand", zorder=4)
    for xi, vi, t in zip(x, v, ("7", "68", "100", "50 to 75", "0")):
        b.text(xi + (0.0 if t != "50 to 75" else 0.0), (vi if t != "50 to 75" else 75) + 2.5, t, ha="center", fontsize=10, color="0.15",
               bbox=dict(fc="white", ec="none", pad=0.6))
    b.set_xticks(x, [q[0] for q in UP] + [q[0] for q in DOWN], fontsize=8.5)
    b.text(0.5, 113, "growing up", ha="center", fontsize=11)
    b.text(3.6, 113, "Alzheimer's disease", ha="center", fontsize=11)
    b.plot([1.8, 1.8], [0, 118], color="0.8", lw=1)
    b.set(ylim=(0, 150), yticks=[0, 50, 100], ylabel="per cent of people")
    b.legend(frameon=False, loc="upper left", fontsize=9.5, ncol=1)
    b.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
