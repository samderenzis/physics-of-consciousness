"""Level 1 - eight real people, walked round the colours.
Status: [Proposed here].

Hong and others measured the smallest steps eight people can tell, over a whole plane of colours.
Here a small change of colour is carried round rings about grey on each person's own ruler. Beside
it stands level ground: the nearest ruler with no curve, put through 6,000 made-up trials and refitted.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from _common import np, plt, quick_flag, toy_title  # noqa: E402
from _walk import eight_people, ring, table, turn  # noqa: E402
from _weird import BLUE, INK, ORANGE, SOFT, faint_grid, finish  # noqa: E402


def main(quick=False):
    print(toy_title(__file__))
    rings = (0.2, 0.3, 0.4, 0.5, 0.6)
    got = np.array([[turn(g, ring(r, 120 if quick else 720)) for r in rings] for g in eight_people().values()])
    rows = table("turns_eight_people.tsv")
    level = np.array([[float(r[f"level_mean_{q}"]) for q in rings] for r in rows])
    wide = np.array([[float(r[f"level_spread_{q}"]) for q in rings] for r in rows])
    trials = np.array([[float(r[f"spread_{q}"]) for q in rings] for r in rows])
    band = 1.96 * np.sqrt((wide ** 2).mean(0) / 8)
    print("  ring    mean turn   people turning with the walk   level ground     spread of people   spread from trials alone")
    for i, r in enumerate(rings):
        print(f"  {r}    {got[:, i].mean():6.0f}      {(got[:, i] > 0).sum()} of 8                       {level[:, i].mean():4.0f} +- {band[i]:.0f}"
              f"         {got[:, i].std(ddof=1):4.0f}               {np.sqrt((trials[:, i] ** 2).mean()):4.0f}")
    print(f"  Ring 0.4 was chosen beforehand, with a mark of 20 degrees. The mean there is {got[:, 2].mean():.0f}: the mark is missed.")
    print(f"  On ring 0.6, seen afterwards, all eight turn with the walk, from {got[:, 4].min():.0f} to {got[:, 4].max():.0f} degrees, {got[:, 4].mean():.0f} on average.")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(11, 6.4))
    ax.fill_between(rings, level.mean(0) - band, level.mean(0) + band, color=SOFT, alpha=0.25, lw=0)
    ax.text(0.605, level.mean(0)[-1], "level ground,\nsame trials", color=SOFT, va="center")
    for row in got:
        ax.plot(rings, row, "o-", color=BLUE, alpha=0.4, lw=1.6, ms=4)
    ax.plot(rings, got.mean(0), "o-", color=ORANGE, lw=4, ms=9)
    ax.text(0.605, got[:, -1].mean(), "mean of\nthe eight", color=ORANGE, va="center", fontweight="bold")
    ax.axhline(0, color=INK, lw=1)
    ax.axvline(0.4, color=SOFT, ls=":", lw=1.5)
    ax.text(0.396, 172, "ring chosen beforehand", color=SOFT, ha="right")
    ax.set(xlim=(0.19, 0.68), xlabel="how strong the colours on the ring are (share of the screen's range)", ylabel="turned on coming home, degrees")
    ax.set_xticks(rings)
    faint_grid(ax)
    finish(fig, __file__, "Pale rings turn against the walk, strong ones with it, and they cancel in between", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
