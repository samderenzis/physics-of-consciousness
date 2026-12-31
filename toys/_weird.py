"""Shared drawing pieces for the toys of sections 69 to 82: large type, one calm palette, titles that say what happened."""
import textwrap

from _common import plt, savefig, toy_status

BLUE, ORANGE, AQUA, YELLOW = "#257de0", "#f47230", "#00b894", "#f2a600"
PINK, GREEN, VIOLET, RED = "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"
INK, SOFT, GRID = "#191919", "#666666", "#e4e4e4"
EIGHT = [BLUE, ORANGE, AQUA, YELLOW, PINK, GREEN, VIOLET, RED]

plt.rcParams.update({
    "font.size": 13, "axes.titlesize": 14, "axes.labelsize": 13, "axes.edgecolor": SOFT,
    "axes.labelcolor": INK, "text.color": INK, "xtick.color": SOFT, "ytick.color": SOFT,
    "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False,
    "legend.fontsize": 12, "lines.linewidth": 2, "axes.titlelocation": "left",
})


def blank(ax):
    """A panel with no axes, for pictures."""
    ax.set_xticks([])
    ax.set_yticks([])
    for side in ax.spines.values():
        side.set_visible(False)


def faint_grid(ax, axis="y"):
    ax.grid(axis=axis, color=GRID, lw=0.8)
    ax.set_axisbelow(True)


def finish(fig, toy_file, title, width=50):
    """Save with a large wrapped title that says what happened, label first."""
    text = "\n".join(textwrap.wrap(f"[{toy_status(toy_file)}] {title}", width))
    fig.suptitle(text + "\n", fontsize=16, fontweight="bold", x=0.02, ha="left")
    savefig(fig, toy_file)
