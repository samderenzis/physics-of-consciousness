"""Level 2 - Aware, but nothing to tell: does it look like a dream or like a blank?
Status: [Proposed here] a second look at public recordings, not scored.

For each patch of the scalp, places the slow waves before "I was aware but can't say
of what" on a line from blank (0) to dream (1). The theory's sharp form expects 0,
a forgotten dream expects 1. The published analysis of the same recordings found 1-like.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from _common import quick_flag, np, plt, savefig  # noqa: E402

R = json.load(open(os.path.join(HERE, "..", "..", "data", "section67_test", "data", "second_look.json")))
SOFT, BLUE, GREY = "#52514e", "#2a78d6", "#d9d8d4"


def main(quick=False):
    names = ["slow waves, back third", "same, medians", "same, odd recordings clipped", "slow waves, back fifth",
             "slow over fast, back third", "fast 25 to 40, back third"]
    fig, ax = plt.subplots(figsize=(8.4, 4.2))
    for i, n in enumerate(names):
        q = R[n]
        lo, hi = np.clip(q["place95"], -1, 1.6)
        ax.plot([lo, hi], [i, i], color=BLUE, lw=2)
        ax.plot(q["place"], i, "o", ms=9, color=BLUE, mec="white", mew=2)
        print(f"{n:32s} place {q['place']:+.2f}  95% {q['place95'][0]:+.2f} to {q['place95'][1]:+.2f}   dream against aware p = {q['p_dream_vs_aware']:.3f}   aware against blank p = {q['p_aware_vs_blank']:.2f}")
    pl = [p["place"] for p in R["patches"]]
    ax.plot(pl, np.full(12, len(names)), "o", ms=8, mfc="none", mec=BLUE)
    print(f"twelve patches of scalp: {min(pl):+.2f} to {max(pl):+.2f}")
    for x, t in ((0, "like a blank"), (1, "like a dream")):
        ax.axvline(x, color=SOFT, lw=1, ls=(0, (3, 2)))
        ax.text(x, -0.75, t, ha="center", fontsize=9, color=SOFT, bbox=dict(fc="white", ec="none", pad=2))
    ax.set(yticks=range(len(names) + 1), yticklabels=names + ["slow waves, 12 patches"], xlim=(-1.05, 1.65), ylim=(6.5, -1.1), xlabel="place between blank and dream")
    for s in ("top", "left", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GREY)
    ax.tick_params(length=0, labelsize=9, colors=SOFT)
    fig.suptitle('"I was aware, but can\'t say of what": 25 sleepers')
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
