"""Level 1 - a map of the states people report from deep meditation.
Status: [Contested] (labels as in the README's label table).

One row per state, one column per ingredient of ordinary experience. A filled
circle means present, a half circle means faded or changed, an empty circle
means reported absent, a question mark means nobody knows. The first column is
a brain measurement; the next five are what people say; so a row where the
first column is filled and "aware" is empty is a state that measurement and
report describe differently. The cells are this study's reading of the papers
listed in sources.md, which is why the label is not Established.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

Y, H, N, Q = 1.0, 0.5, 0.0, -1.0
COLS = ["brain looks\nawake", "says they\nwere aware", "sense\nof \u201cme\u201d", "body\nedges", "thoughts,\nsights, sounds", "remembered\nafterwards"]
ROWS = [
    # state, cells, evidence
    ("ordinary waking", (Y, Y, Y, Y, Y, Y), "everyone"),
    ("dreaming", (H, Y, H, H, Y, H), "textbook"),
    ("open body edges", (Y, Y, H, H, H, Y), "46 trained people, recorded"),
    ("no viewpoint", (Y, Y, N, N, H, Y), "7 of those 46"),
    ("awareness, almost no content", (Y, Y, N, N, N, Y), "1,403 surveyed, few recorded"),
    ("aware in dreamless sleep", (N, H, H, Q, N, H), "12 interviewed, 11 recorded"),
    ("reported gap (cessation)", (Y, N, N, N, N, N), "3 people brief, 5 or fewer long"),
    ("dreamless sleep", (N, N, N, N, N, N), "textbook"),
    ("deep anaesthesia", (N, N, N, N, N, N), "textbook"),
]
BLUE, GREY = "#257de0", "0.62"


def main(quick=False):
    M = np.array([r[1] for r in ROWS])
    word = {Y: "yes", H: "part", N: "no", Q: "?"}
    print("MAP OF THE STATES (brain sign, then five things people report)")
    head = [c.replace("\n", " ") for c in COLS]
    print("  " + " | ".join(head))
    for (name, cells, ev) in ROWS:
        print(f"  {name:30s} " + " ".join(f"{word[c]:>5s}" for c in cells) + f"   [{ev}]")
    aware_no_self = [r[0] for r, m in zip(ROWS, M) if m[1] == Y and m[2] == N]
    self_no_aware = [r[0] for r, m in zip(ROWS, M) if m[1] == N and m[2] > N]
    print(f"  aware with no sense of me:  {len(aware_no_self)} rows ({', '.join(aware_no_self)})")
    print(f"  a sense of me with no awareness: {len(self_no_aware)} rows")
    gap = M[[r[0].startswith("reported gap") for r in ROWS]][0]
    asleep = M[[r[0] == "dreamless sleep" for r in ROWS]][0]
    differs = [head[i] for i in np.flatnonzero(gap != asleep)]
    print(f"  what separates a reported gap from dreamless sleep: {', '.join(differs)} (none of the {len(COLS) - 1} reported columns does)")

    fig, ax = plt.subplots(figsize=(13.5, 7.4))
    for r in range(M.shape[0]):
        ax.plot([-0.6, M.shape[1] - 0.5], [r, r], color="0.92", lw=1, zorder=0)
        for c in range(M.shape[1]):
            v, col = M[r, c], (GREY if c == 0 else BLUE)
            if v == Q:
                ax.text(c, r, "?", ha="center", va="center", fontsize=17, color="0.35")
                continue
            ax.plot(c, r, "o", ms=21, mfc="white", mec=col, mew=1.8, zorder=2)
            if v == Y:
                ax.plot(c, r, "o", ms=21, mfc=col, mec=col, mew=1.8, zorder=3)
            elif v == H:
                ax.plot(c, r, "o", ms=21, mfc=col, mec=col, mew=1.8, zorder=3, fillstyle="left", markerfacecoloralt="white")
        ax.text(M.shape[1] - 0.35, r, ROWS[r][2], va="center", fontsize=11, color="0.3")
    ax.plot([0.5, 0.5], [-1.6, M.shape[0] - 0.5], color="0.75", lw=1)
    ax.text(0, -1.35, "measured", ha="center", fontsize=11, color="0.4")
    ax.text(3, -1.35, "what people say", ha="center", fontsize=11, color=BLUE)
    ax.text(M.shape[1] - 0.35, -0.72, "how many people", fontsize=11, color="0.15", va="center")
    ax.set_xticks(range(M.shape[1]), COLS, fontsize=10.5)
    ax.set_yticks(range(M.shape[0]), [r[0] for r in ROWS], fontsize=12)
    ax.xaxis.tick_top()
    ax.tick_params(length=0)
    ax.set(xlim=(-0.6, M.shape[1] + 2.0), ylim=(M.shape[0] + 0.15, -1.65))
    ax.xaxis.set_ticks_position("none")
    ax.tick_params(axis="x", labeltop=True, labelbottom=False, pad=2)
    ax.text(-0.5, M.shape[0] + 0.0, "full: present      half: faded or partial      empty: absent      ?: not known",
            fontsize=10.5, color="0.35", va="center")
    ax.spines[:].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
