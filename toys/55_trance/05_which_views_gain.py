"""Level 5 - which views of consciousness do the trances favour?
Status: [Proposed here].

Eight findings about trance against six accounts. +1: the account would lead
you to expect it. 0: silent. -1: it goes against the account. The marks are
this study's own judgement, not blind and not data, so the toy also drops each
finding in turn, and it asks the question that matters most for the author's
interest: is there any finding that an always-on awareness expects and the
ordinary view does not?
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

ACCOUNTS = ["the brain builds\na model of me", "thinking about\none's own mind", "a shared\nworkspace", "variety of signals\nmeans richness",
            "awareness is\nalways on", "another mind acts\nthrough the body"]
FINDINGS = [
    ("control goes, awareness stays", (1, 1, 0, 0, 1, 1)),
    ("easily hypnotised people notice their intentions late", (1, 1, 0, 0, 0, 0)),
    ("control and viewpoint are lost in different practices", (1, -1, 0, 0, 1, 0)),
    ("a full blank can be a locked memory", (1, 0, 1, 0, 1, 0)),
    ("\u201csomeone else moved me\u201d can be made by suggestion", (1, 1, 0, 0, 0, -1)),
    ("richer reports with a simpler signal", (0, 0, 0, -1, 0, 0)),
    ("whether the blank comes follows the setting", (1, 0, 0, 0, 0, -1)),
    ("an unbroken inner stream while the body speaks unheard", (1, 0, -1, 0, 1, 1)),
]
BLUE, ORANGE = "#257de0", "#f47230"


def main(quick=False):
    M = np.array([f[1] for f in FINDINGS])
    print("EIGHT FINDINGS, SIX ACCOUNTS (+1 expected, 0 silent, -1 against)")
    for name, row in FINDINGS:
        print(f"  {name:58s} " + " ".join(f"{v:+d}" if v else " 0" for v in row))
    tot = M.sum(0)
    for j, a in enumerate(ACCOUNTS):
        drop = tot[j] - M[:, j]
        print(f"  {a.replace(chr(10), ' '):38s} {tot[j]:+d}  ({drop.min():+d} to {drop.max():+d} when any one finding is dropped)")
    only = [FINDINGS[i][0] for i in range(len(M)) if M[i, 4] > M[i, 0]]
    print(f"  findings an always-on awareness expects and the ordinary view does not: {len(only)}")

    fig, ax = plt.subplots(figsize=(14, 7))
    for r in range(M.shape[0]):
        for c in range(M.shape[1]):
            v = M[r, c]
            if v:
                ax.plot(c, r, "o", ms=26, color=BLUE if v > 0 else ORANGE)
                ax.text(c, r - 0.02, "+" if v > 0 else "\u2212", ha="center", va="center", color="white", fontsize=17)
            else:
                ax.plot(c, r, "o", ms=6, color="0.8")
    for c in range(M.shape[1]):
        ax.text(c, M.shape[0] - 0.1, f"{tot[c]:+d}" if tot[c] else "0", ha="center", va="center", fontsize=16, color="0.15")
    ax.text(-0.62, M.shape[0] - 0.1, "total", ha="right", va="center", fontsize=12)
    ax.axhline(M.shape[0] - 0.5, color="0.7", lw=1)
    ax.set_yticks(range(M.shape[0]), [f[0] for f in FINDINGS], fontsize=11.5)
    ax.set_xticks(range(M.shape[1]), ACCOUNTS, fontsize=10.5)
    ax.xaxis.tick_top()
    ax.tick_params(length=0)
    ax.set(xlim=(-0.6, M.shape[1] - 0.4), ylim=(M.shape[0] + 0.4, -0.6))
    ax.spines[:].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
