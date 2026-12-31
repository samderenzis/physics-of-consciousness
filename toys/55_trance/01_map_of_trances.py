"""Level 1 - a map of the trances, beside meditation, dreaming, sleep and anaesthesia.
Status: [Contested].

One row per state, one column per ingredient of ordinary experience. A filled
circle means present, a half circle means reduced or mixed, an empty circle
means absent, a question mark means nobody asked in the studies read. The first
column is what an instrument or an onlooker sees; the other six are what people
say. The cells are this study's reading of the papers in sources.md, so they
are judgements and not data, which is why the label is not Established.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

Y, H, N, Q = 1.0, 0.5, 0.0, -1.0
COLS = ["looks\nawake", "says they\nwere aware", "in control of\nown actions", "feels like\nusual self",
        "takes in the\nsurroundings", "inner sights,\nthoughts", "remembered\nafterwards"]
ROWS = [
    ("ordinary waking", (Y, Y, Y, Y, Y, Y, Y), "everyone", "other"),
    ("long drive on autopilot", (Y, Y, H, Y, H, Y, H), "simulator, 20 sessions each", "trance"),
    ("hypnosis, strong responders", (Y, Y, H, Y, H, Y, Y), "85 pain trials, many scans", "trance"),
    ("hypnosis told to forget", (Y, Y, H, Y, H, Y, N), "64 tested, memory came back", "trance"),
    ("shamanic drumming journey", (Y, Y, H, H, H, Y, Y), "15 scanned, 24 by EEG", "trance"),
    ("self-started cognitive trance", (Y, Y, N, H, H, Y, Y), "27 recorded, 17 rated", "trance"),
    ("fast-breathing sessions", (Y, Y, Q, H, H, Y, Y), "30 scanned, 14 by EEG", "trance"),
    ("channelling, still aware", (Y, Y, H, H, Q, Y, H), "13 recorded", "trance"),
    ("possession trance, Bali", (Y, Q, N, N, Y, Q, N), "7 recorded, all blank after", "trance"),
    ("sleepwalking", (H, H, H, H, H, H, H), "35 interviewed", "trance"),
    ("meditation, no viewpoint", (Y, Y, H, N, H, H, Y), "7 of 46", "other"),
    ("dreaming", (H, Y, H, H, N, Y, H), "textbook", "other"),
    ("dreamless sleep", (N, N, N, N, N, N, N), "textbook", "other"),
    ("deep anaesthesia", (N, N, N, N, N, N, N), "textbook", "other"),
]
BLUE, GREY, DARK = "#257de0", "0.62", "0.25"


def main(quick=False):
    M = np.array([r[1] for r in ROWS])
    word = {Y: "yes", H: "part", N: "no", Q: "?"}
    print("MAP OF THE TRANCES (what is seen from outside, then six things people report)")
    print("  " + " | ".join(c.replace("\n", " ") for c in COLS))
    for name, cells, ev, _ in ROWS:
        print(f"  {name:32s} " + " ".join(f"{word[c]:>5s}" for c in cells) + f"   [{ev}]")
    tr = np.array([r[3] == "trance" for r in ROWS])
    lost = lambda c: int(((M[tr, c] == H) | (M[tr, c] == N)).sum())  # noqa: E731
    print(f"  of {tr.sum()} trances: control reduced or gone in {lost(2)}, usual self in {lost(3)}, awareness in {lost(1)}, memory in {lost(6)}")
    loose = [r[0] for r, m in zip(ROWS, M) if m[1] == Y and m[2] in (H, N)]
    rev = [r[0] for r, m in zip(ROWS, M) if m[1] == N and m[2] in (H, Y)]
    print(f"  aware with control reduced or gone: {len(loose)} rows;  in control with no awareness: {len(rev)} rows")
    busy = [r[0] for r, m in zip(ROWS, M) if m[4] == Y and m[6] == N]
    print(f"  dealing with the surroundings yet nothing remembered: {', '.join(busy)}")

    fig, ax = plt.subplots(figsize=(14.5, 9.6))
    for r in range(len(ROWS)):
        ax.plot([-0.6, len(COLS) - 0.5], [r, r], color="0.92", lw=1, zorder=0)
        for c in range(len(COLS)):
            v, col = M[r, c], (GREY if c == 0 else BLUE)
            if v == Q:
                ax.text(c, r, "?", ha="center", va="center", fontsize=16, color="0.35")
                continue
            ax.plot(c, r, "o", ms=19, mfc="white", mec=col, mew=1.7, zorder=2)
            if v == Y:
                ax.plot(c, r, "o", ms=19, mfc=col, mec=col, mew=1.7, zorder=3)
            elif v == H:
                ax.plot(c, r, "o", ms=19, mfc=col, mec=col, mew=1.7, zorder=3, fillstyle="left", markerfacecoloralt="white")
        ax.text(len(COLS) - 0.4, r, ROWS[r][2], va="center", fontsize=11, color="0.3")
    ax.plot([0.5, 0.5], [-1.7, len(ROWS) - 0.5], color="0.75", lw=1)
    for y in (0.5, 9.5):
        ax.plot([-0.6, len(COLS) + 1.9], [y, y], color="0.55", lw=1, ls=":")
    ax.text(0, -1.5, "seen from\noutside", ha="center", va="center", fontsize=10.5, color="0.4")
    ax.text(3.5, -1.5, "what people say", ha="center", va="center", fontsize=11, color=BLUE)
    ax.text(len(COLS) - 0.4, -0.75, "how many people", fontsize=11, color="0.15", va="center")
    ax.set_xticks(range(len(COLS)), COLS, fontsize=10.5)
    ax.set_yticks(range(len(ROWS)), [r[0] for r in ROWS], fontsize=12)
    ax.xaxis.tick_top()
    ax.tick_params(length=0)
    ax.set(xlim=(-0.6, len(COLS) + 1.95), ylim=(len(ROWS) + 0.2, -1.85))
    ax.text(-0.5, len(ROWS) + 0.0, "full: present      half: reduced or mixed      empty: absent      ?: not asked", fontsize=10.5, color="0.35", va="center")
    ax.spines[:].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
