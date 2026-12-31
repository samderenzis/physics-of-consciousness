"""Level 3 - how few clues in the notes are needed to fake the best early result.
Status: [Proposed here].

In 1976 nine of Pat Price's transcripts were matched to nine places and seven
came out first (Puthoff & Targ). Marks (1982) reported dates and remarks about
earlier targets in the transcripts. Here a judge has no psychic help at all. A
share of transcripts carries a clue that gives away its place in the visiting
order; the rest are matched by luck among the places left over.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

N, SEEN = 9, 7


def hits(clues, runs, g):
    """Direct hits when 'clues' transcripts are given away and the rest shuffled."""
    left = N - clues
    if left == 0:
        return np.full(runs, N)
    perm = np.argsort(g.random((runs, left)), axis=1)
    return clues + (perm == np.arange(left)).sum(1)


def main(quick=False):
    g, runs = rng(3), 5000 if quick else 200000
    share = np.arange(N + 1)
    p = np.array([(hits(int(c), runs, g) >= SEEN).mean() for c in share])
    mean = np.array([hits(int(c), runs, g).mean() for c in share])
    print("CLUES NEEDED TO MATCH THE PRICE SERIES (7 of 9 placed first), WITH NO ABILITY")
    for c in share:
        print(f"  {c} of {N} transcripts give themselves away: average {mean[c]:.1f} first places, 7 or more in {p[c]:.4f} of runs")
    need = int(np.argmax(p > 0.5))
    print(f"  so {need} give-away transcripts of {N} make the published score the likely one")
    fig, ax = plt.subplots(figsize=(9.5, 5.4))
    ax.bar(share, 100 * p, color=["#257de0" if c >= need else "0.75" for c in share], width=0.7)
    for c in share:
        ax.text(c, 100 * p[c] + 1.5, f"{100 * p[c]:.0f} %" if p[c] >= 0.005 else "under 1 %", ha="center", fontsize=10.5, color="0.25")
    ax.set(xlabel="transcripts carrying a clue to the order of visits, out of 9", ylabel="how often a judge with no psychic help\ngets 7 or more of 9 (%)", ylim=(0, 112), xticks=share)
    ax.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)
    return need


if __name__ == "__main__":
    main(quick=quick_flag())
