"""Level 1 - the remote viewing programme on one page: who ran it, under which name, and when.
Status: [Established].

Dates are from the closing review (AIR 1995), Kress (1977) and the Federation of
American Scientists page. Where they disagree by a year the drawing takes the
review's date. The money is the total the Federation gives, not an audited sum.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import plt, savefig, quick_flag  # noqa: E402

BARS = [("research at SRI, California", 1972, 1989, 0, "#257de0"), ("research at SAIC, California", 1990, 1995, 0, "#8bb9ee"),
        ("CIA pays (Scanate)", 1972, 1977, 1, "0.45"), ("Gondola Wish, Grill Flame (Army)", 1977, 1983, 2, "0.45"),
        ("Center Lane (Army)", 1983, 1985, 3, "0.45"), ("Sun Streak, then Star Gate (DIA)", 1985, 1995, 4, "0.45")]
MARKS = [(1976, "SRI's main\npaper"), (1978, "Nature: a repeat\nfails"), (1988, "National Research Council:\n'virtually nonexistent'"),
         (1995, "review: never used\nto guide an operation")]
TOTAL, LATE = 20.0, 11.0  # million dollars, whole programme and mid-1980s to early 1990s


def main(quick=False):
    years = max(b[2] for b in BARS) - min(b[1] for b in BARS)
    print("THE PROGRAMME ON ONE PAGE")
    for name, a, b, _, _ in BARS:
        print(f"  {a}-{b}  {name}")
    print(f"  about ${TOTAL:.0f} million over {years} years = ${TOTAL / years * 1000:,.0f} thousand a year; ${LATE:.0f} million of it ({LATE / TOTAL:.0%}) from the mid-1980s on")
    fig, ax = plt.subplots(figsize=(12, 5.4))
    for name, a, b, row, col in BARS:
        ax.barh(row, b - a, left=a, height=0.62, color=col, edgecolor="white")
        inside = b - a > 7
        ax.text(a + 0.2 if inside else b + 0.2, row, name, va="center", fontsize=11, color="white" if inside else "0.2")
    for x, t in MARKS:
        ax.plot([x, x], [4.55, 5.75], color="#c0392b", lw=1.2, ls=":", zorder=0)
        ax.text(x + 0.1, 5.05, t, fontsize=10, color="#c0392b", va="top", ha="left")
    ax.set(xlim=(1971, 1999.5), ylim=(5.9, -0.6), xlabel="year")
    ax.set_yticks([])
    ax.spines[["left", "top", "right"]].set_visible(False)
    savefig(fig, __file__)
    return TOTAL / years


if __name__ == "__main__":
    main(quick=quick_flag())
