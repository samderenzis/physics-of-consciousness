"""Level 3 - What if looking at something pulled you towards it?
Status: [Proposed here] a world whose only force is attention.

Three hundred dots, no gravity, one rule: you drift towards whatever you are looking at. What the world
turns into depends only on where dots like to look: at the nearest other, at whoever is most
looked at nearby, only back at someone who looks at them, or at the nearest while backing away
from those who stare. The dull control looks at a stranger picked by lot. It turned out not to be
dull, so the last block mixes the two and asks how many need to look at strangers.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.spatial import cKDTree  # noqa: E402

from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, blank, faint_grid, finish  # noqa: E402

DOTS = 300
STEP = 0.004


def look(spots, habit, before, strangers, open_minded):
    """Whom each dot looks at now. `open_minded` dots look at their stranger whatever the habit."""
    if habit == "stranger":
        return strangers
    _, near = cKDTree(spots).query(spots, k=13)
    if habit == "famous":
        stared = np.bincount(before, minlength=DOTS)
        near = near[:, 1:]
        return near[np.arange(DOTS), np.argmax(stared[near] - 1e-3 * np.arange(12), axis=1)]
    return np.where(open_minded, strangers, near[:, 1])


def live(habit, moments, generator, open_share=0.0):
    """Run one world. Returns where everyone ends and how far they still move."""
    spots = generator.random((DOTS, 2))
    open_minded = generator.random(DOTS) < open_share
    strangers = (np.arange(DOTS) + generator.integers(1, DOTS, DOTS)) % DOTS
    seen = look(spots, "nearest", None, strangers, open_minded)
    for t in range(moments):
        if t == moments - 100:
            late = spots.copy()
        seen = look(spots, habit, seen, strangers, open_minded)
        toward = spots[seen] - spots
        gap = np.hypot(*toward.T)
        move = toward / np.maximum(gap, 1e-9)[:, None] * np.minimum(gap / 2, STEP)[:, None]
        if habit == "both":
            move[seen[seen] != np.arange(DOTS)] = 0
        if habit == "shy":
            push = np.zeros_like(spots)
            np.add.at(push, seen, move)
            move = move + 1.2 * push
        spots = np.clip(spots + move, 0, 1)
    return spots, float(np.hypot(*(spots - late).T).mean())


def clumps(spots, reach=0.01):
    """Groups of dots that touch: how many dots in each, and where they are."""
    parent = list(range(DOTS))

    def top(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for i, j in cKDTree(spots).query_pairs(reach):
        parent[top(i)] = top(j)
    group = [top(i) for i in range(DOTS)]
    sizes = np.bincount(group, minlength=DOTS)
    there = np.flatnonzero(sizes)
    return sizes[there], spots[there]


def main(quick=False):
    g = rng(9403)
    moments = 800 if quick else 2000
    worlds = 4 if quick else 12
    habits = {"nearest": "At the nearest", "famous": "At the most looked at",
              "both": "Only if they look back", "shy": "At the nearest, shy of stares",
              "stranger": "At a stranger, by lot"}
    print(f"{DOTS} dots, {worlds} worlds of each kind\n")
    print("  looks                            groups   biggest   alone   still moving")
    ends, facts = {}, {}
    for habit, name in habits.items():
        rows = []
        for w in range(worlds):
            spots, moving = live(habit, moments, g)
            sizes, places = clumps(spots)
            rows.append([len(sizes), sizes.max(), np.sum(sizes == 1) / DOTS, moving])
            if w == 0:
                ends[habit] = places, sizes
        facts[habit] = np.mean(rows, axis=0)
        f = facts[habit]
        print(f"  {name:31s} {f[0]:6.0f}   {f[1]:7.0f}   {f[2]:5.0%}   {f[3]:8.4f}")
    print("\n  known share of random dots whose nearest neighbour's nearest is them: 62.2 % on a flat sheet")

    shares = [0, 0.02, 0.05, 0.1, 0.2, 0.4, 0.7, 1.0]
    biggest = []
    print("\nThe rest look at the nearest, some at a stranger\n  look at strangers   groups   biggest group")
    for share in shares:
        sizes = [clumps(live("nearest", moments, g, share)[0])[0] for _ in range(worlds)]
        biggest.append(np.mean([s.max() for s in sizes]) / DOTS)
        print(f"  {share:12.0%}        {np.mean([len(s) for s in sizes]):6.0f}   {biggest[-1]:10.0%}")

    fig, axes = plt.subplots(3, 2, figsize=(7, 10.6))
    words = {"nearest": "At the nearest:\n{0:.0f} small clumps", "famous": "At the most looked at:\n{0:.0f} clumps",
             "both": "Only if they look back:\ncouples, {2:.0%} left alone", "shy": "Nearest, but shy of stares:\n{0:.0f} clumps",
             "stranger": "At a stranger, by lot:\n{0:.0f} clumps"}
    for ax, (habit, (places, sizes)) in zip(axes.ravel(), ends.items()):
        ax.scatter(*places.T, s=8 * sizes, color=ORANGE if habit == "both" else BLUE, alpha=0.65, lw=0)
        ax.set_title(words[habit].format(*facts[habit]))
        ax.set_xlim(-0.03, 1.03)
        ax.set_ylim(-0.03, 1.03)
        ax.set_aspect("equal")
        blank(ax)
    last = axes[2, 1]
    faint_grid(last)
    last.plot([100 * s for s in shares], [100 * b for b in biggest], "o-", color=ORANGE, ms=7)
    last.set_ylim(0, 100)
    last.set_xlabel("% who look at a stranger")
    last.set_title("% of dots in the\nbiggest group")
    finish(fig, __file__, "Look at the nearest and the world splits into a hundred cliques. It comes together only if everyone looks at strangers")


if __name__ == "__main__":
    main(quick=quick_flag())
