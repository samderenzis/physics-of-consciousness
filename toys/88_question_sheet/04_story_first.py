"""Level 4 - Why the open story has to come before the list.

Status: [Proposed here] The told and asked counts are real (section 68). How easily a list plants an answer is a guess, tried over a range.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, faint_grid, finish  # noqa: E402


# said yes when asked, and had told it unasked (section 68, 121 people at most)
COUNTS = {"time stopped": (48, 9, 27), "more real than waking": (74, 14, 0), "at one with everything": (54, 14, 0), "a border": (43, 21, 0), "a tunnel": (33, 25, 0), "a light": (65, 55, 0)}


def main(quick=False):
    r = rng(8304)
    told = {k: t / y for k, (y, t, _) in COUNTS.items()}
    ratio = {}
    for plant in (.05, .10, .20):
        now = []
        for k in told:
            have = .45
            story = have * told[k]
            after = have * (told[k] + (1 - told[k]) * .5) + (1 - have) * plant      # half of the forgotten come back, some are planted
            now.append(after / story)
        ratio[plant] = now
        print(f"list first, 1 in {1/plant:.0f} takes up an item they never had: the story holds "
              + ", ".join(f"{k} {v:.1f}" for k, v in zip(told, now)) + " times as often")
    false = {p: .55 * p / (.45 * (told['time stopped'] + (1 - told['time stopped']) * .5) + .55 * p) for p in ratio}
    print("of the stories that then hold stopped time, planted: " + ", ".join(f"{100*v:.0f} % at 1 in {1/p:.0f}" for p, v in false.items()))
    n = 300 if quick else 3000
    boot = [np.mean(r.random(48) < 9 / 48) for _ in range(n)]
    print(f"stopped time is told unasked by {100*9/48:.0f} % of those who say yes, give or take {100*1.96*np.std(boot):.0f}")
    fig, ax = plt.subplots(figsize=(10.8, 5.6))
    keys = sorted(told, key=told.get)
    for i, k in enumerate(keys):
        ax.plot([100 * told[k], 100], [i, i], color="#d9d9d9", lw=6, solid_capstyle="round", zorder=1)
        ax.plot(100 * told[k], i, "o", color=BLUE, ms=15, zorder=2)
        ax.plot(100, i, "o", color=ORANGE, ms=15, zorder=2)
        ax.text(100 * told[k], i + .27, f"{100*told[k]:.0f}", ha="center", color=BLUE)
    ax.set_yticks(range(len(keys)), keys)
    ax.text(100 * told[keys[-1]], len(keys) - .35, "told unasked", color=BLUE, ha="right")
    ax.text(101, len(keys) - .35, "yes when asked", color=ORANGE, ha="center")
    ax.set_ylim(-.6, len(keys))
    ax.set_xlim(0, 112)
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_xlabel("of 100 people who say yes when asked")
    faint_grid(ax, "x")
    finish(fig, __file__, "People leave the strangest parts out. So hear the story first, then ask, and never the other way round.", 62)


if __name__ == "__main__":
    main(quick=quick_flag())
