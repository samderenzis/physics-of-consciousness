"""Level 5 - eight findings from meditation set against five accounts of consciousness.
Status: [Proposed here] (labels as in the README's label table).

+1 the account leads you to expect the finding, 0 it says nothing, -1 the finding
counts against it. Every score is this study's own judgement, made once and not
checked by anyone blind to the idea. The program adds them up, drops each finding
in turn, and then grants the one point a believer in a fundamental consciousness
would ask for: that feeling awareness is everywhere should count as evidence.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

ACCOUNTS = ["the brain makes it,\nself is one part", "the brain makes it by\nthinking about itself", "always on,\nunder everything", "the brain\nfilters it", "gathered from\nsmall pieces"]
FACTS = [
    ("aware, but no sense of \u201cme\u201d", (1, -1, 1, 0, 0)),
    ("aware, with almost no content", (0, -1, 1, -1, 0)),
    ("brain change tracks how far the self fades", (1, 1, 0, 1, 0)),
    ("body edges fade with no teaching at all", (1, 0, 0, 0, 0)),
    ("simple lights match the visual brain", (1, 1, 0, 0, 0)),
    ("some people report a complete gap", (1, 1, -1, 0, 1)),
    ("brain signals get richer as content fades", (0, 0, 0, 1, 0)),
    ("no brain activity in meditators after death", (1, 1, 0, 0, 0)),
]
FELT = (0, 0, 1, 1, 0)          # "it feels universal", counted only in the last test
BLUE, ORANGE = "#257de0", "#f47230"


def main(quick=False):
    M = np.array([f[1] for f in FACTS])
    names = [a.replace("\n", " ") for a in ACCOUNTS]
    total = M.sum(0)
    print("EIGHT FINDINGS, FIVE ACCOUNTS (+1 expected, 0 silent, -1 against)")
    for fact, row in FACTS:
        print(f"  {fact:46s} " + " ".join(f"{v:+d}" if v else " 0" for v in row))
    for i in np.argsort(-total, kind="stable"):
        left = total[i] - M[:, i]
        print(f"  {names[i]:46s} {total[i]:+d}  ({left.min():+d} to {left.max():+d} when any one finding is dropped)")
    granted = total + np.array(FELT)
    print("  counting 'it feels universal' as evidence: " + "; ".join(f"{n} {v:+d}" for n, v in zip(names, granted)))
    sure = np.array([0, 2, 3, 4])      # findings with many people or a preregistered result
    print("  only the better-supported findings (rows 1, 3, 4, 5): " + "; ".join(f"{n} {v:+d}" for n, v in zip(names, M[sure].sum(0))))

    fig, ax = plt.subplots(figsize=(13.5, 6.6))
    for r in range(M.shape[0]):
        for c in range(M.shape[1]):
            v = M[r, c]
            if v:
                ax.scatter([c], [r], s=480, color=BLUE if v > 0 else ORANGE, zorder=2)
                ax.text(c, r, "+" if v > 0 else "\u2212", color="white", ha="center", va="center", fontsize=16, fontweight="bold", zorder=3)
            else:
                ax.plot(c, r, "o", color="0.8", ms=5)
    for c, t in enumerate(total):
        ax.text(c, len(FACTS) + 0.1, f"{t:+d}" if t else "0", ha="center", va="center", fontsize=14)
    ax.axhline(len(FACTS) - 0.45, color="0.7", lw=1)
    ax.set_yticks(list(range(len(FACTS))) + [len(FACTS) + 0.1], [f[0] for f in FACTS] + ["total"], fontsize=11.5)
    ax.set_xticks(range(len(ACCOUNTS)), ACCOUNTS, fontsize=10.5)
    ax.xaxis.tick_top()
    ax.tick_params(length=0)
    ax.set(xlim=(-0.6, len(ACCOUNTS) - 0.4), ylim=(len(FACTS) + 0.6, -0.6))
    ax.spines[:].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
