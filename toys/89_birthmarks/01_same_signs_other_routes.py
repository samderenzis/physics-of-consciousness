"""Level 1 - The same signs from other routes, and which ones grow with handling.

Status: [Contested] Published counts (Charland-Verville and others 2014, tables 2 and 3). The sorting into "moves" is this study's.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag  # noqa: E402
from _weird import BLUE, INK, ORANGE, faint_grid, finish  # noqa: E402

# sign: safe of 50, after a coma of 140, lack of oxygen told years later of 45, lack of oxygen asked within days of 42
COUNTS = {
    "peace": (45, 127, 40, 37), "out of the body": (37, 111, 36, 31), "light": (42, 106, 32, 29), "altered time": (41, 105, 35, 21),
    "another world": (35, 101, 33, 25), "joy": (37, 98, 32, 23), "oneness": (39, 96, 33, 21), "border": (31, 86, 22, 20),
    "sharper senses": (34, 84, 25, 12), "sudden understanding": (25, 76, 26, 11), "a presence": (29, 71, 20, 15),
    "faster thoughts": (20, 62, 23, 13), "the dead": (17, 54, 12, 24), "events elsewhere": (14, 47, 10, 5),
    "life review": (9, 37, 11, 9), "the future": (9, 26, 8, 3)}
SIZES = np.array([50, 140, 45, 42])


def odds(a, n, c, m):
    """Odds of a sign in group one over group two, with a 90 % range."""
    o = np.log(a * (m - c) / ((n - a) * c))
    s = np.sqrt(1 / a + 1 / (n - a) + 1 / c + 1 / (m - c))
    return np.exp(o), np.exp(o - 1.645 * s), np.exp(o + 1.645 * s)


def main(quick=False):
    names = list(COUNTS)
    k = np.array([COUNTS[n] for n in names])
    share = 100 * k / SIZES
    moved = []
    for name, row in zip(names, k):
        danger = odds(row[1], 140, row[0], 50)
        later = odds(row[2], 45, row[3], 42)
        if later[1] > 1 or later[2] < 1:
            moved.append(name)
        print(f"{name:21} coma over safe {danger[0]:.2f} ({danger[1]:.2f} to {danger[2]:.2f}); years later over within days {later[0]:.2f} ({later[1]:.2f} to {later[2]:.2f})")
    print(f"widest gap between safe and coma: {np.abs(share[:, 0] - share[:, 1]).max():.0f} points; between days and years: {np.abs(share[:, 2] - share[:, 3]).max():.0f} points")
    print("move with handling:", ", ".join(moved))
    fig, axes = plt.subplots(1, 2, figsize=(13, 7), sharey=True)
    y = np.arange(len(names))[::-1]
    size = 50 if quick else 75
    for ax, (i, j), (la, lb), title in ((axes[0], (0, 1), ("life not in danger, 50", "after a coma, 140"), "Another route: much the same"),
                                        (axes[1], (3, 2), ("asked within days, 42", "told 20 years later, 45"), "Told later: some are commoner")):
        ax.hlines(y, share[:, [i, j]].min(1), share[:, [i, j]].max(1), color="#bbbbbb", lw=3, zorder=1)
        ax.scatter(share[:, i], y, s=size, color=BLUE, edgecolor="white", label=la, zorder=3)
        ax.scatter(share[:, j], y, s=size, color=ORANGE, marker="s", edgecolor="white", label=lb, zorder=3)
        ax.set_xlim(0, 100)
        ax.set_xlabel("tell of it, %")
        ax.set_title(title, pad=34)
        ax.legend(loc="lower left", bbox_to_anchor=(-.02, 1), ncol=2, columnspacing=.9, handletextpad=.2)
        faint_grid(ax, "x")
    axes[0].set_yticks(y, names, color=INK)
    finish(fig, __file__, "Danger hardly changes what people tell. Some signs are told more often by those who speak years later.", 80)
    return moved


if __name__ == "__main__":
    main(quick=quick_flag())
