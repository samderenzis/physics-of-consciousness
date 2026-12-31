"""Level 1 - A world that is only made where somebody looks.
Status: [Speculative] a world drawn on demand; the drawing rule is the standard one for smooth random land.

Nothing exists until it is seen. Each time an explorer looks at a new spot, the world makes up its
height so that it fits what has already been seen nearby. Two explorers start on opposite sides,
each sees a strip at a time, and at last they meet in the middle.

If the world checks everything seen so far, the land is as good as real. If it only checks close by,
to save effort, does anything give it away?
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, blank, faint_grid, finish  # noqa: E402

HILL = 5.0           # how far apart two spots have to be before their heights have little in common


def alike(d):
    """How alike two heights are at distance d."""
    return (1 + d / HILL) * np.exp(-d / HILL)


def explore(size, reach, two, generator):
    """Heights, drawn in the order they are seen, checking seen spots up to `reach` away."""
    left_to_right = list(range(size))
    if two:
        half = size // 2
        columns = [c for pair in zip(range(half), range(size - 1, half - 1, -1)) for c in pair]
    else:
        columns = left_to_right
    land = np.full((size, size), np.nan)
    ys, xs = np.mgrid[0:size, 0:size]
    for x in columns:
        for y in range(size):
            y0, y1 = max(0, y - reach), y + reach + 1
            x0, x1 = max(0, x - reach), x + reach + 1
            patch = land[y0:y1, x0:x1]
            ok = ~np.isnan(patch)
            if not ok.any():
                land[y, x] = generator.normal()
                continue
            py, px, h = ys[y0:y1, x0:x1][ok], xs[y0:y1, x0:x1][ok], patch[ok]
            between = alike(np.hypot(py[:, None] - py[None], px[:, None] - px[None]))
            here = alike(np.hypot(py - y, px - x))
            weights = np.linalg.solve(between + 1e-8 * np.eye(len(h)), here)
            land[y, x] = weights @ h + np.sqrt(max(1 - weights @ here, 0)) * generator.normal()
    return land


def tear(land):
    """How rough the meeting line is beside the rest of the land (1 = no different)."""
    jump = np.sqrt((np.diff(land, axis=1) ** 2).mean(0))
    middle = land.shape[1] // 2 - 1
    others = np.delete(jump, middle)
    return jump[middle] / others.mean()


def main(quick=False):
    g = rng(9401)
    size = 24 if quick else 32
    many = 3 if quick else 24
    print("How rough the line where two explorers meet is, beside the rest (1 = no different)\n")
    print("  looks this far   beside one hill (5)   two explorers   one explorer")
    reaches, both, single, sample = [1, 2, 3, 5, 8, 12, 16], [], [], {}
    for reach in reaches:
        worlds = many if reach < 8 else max(2, many // 4)
        lands = [explore(size, reach, True, g) for _ in range(worlds)]
        both.append(np.mean([tear(w) for w in lands]))
        single.append(np.mean([tear(explore(size, reach, False, g)) for _ in range(worlds)]))
        sample[reach] = lands[0]
        print(f"  {reach:8d}         {reach / HILL:8.1f}              {both[-1]:8.2f}       {single[-1]:8.2f}")

    fig = plt.figure(figsize=(7, 9.2))
    grid = fig.add_gridspec(2, 2, height_ratios=[1, 1.05])
    for c, reach in enumerate((2, 12)):
        ax = fig.add_subplot(grid[0, c])
        ax.imshow(sample[reach], cmap="YlGnBu_r", interpolation="nearest")
        blank(ax)
        ax.set_title("Checks 2 steps away" if reach == 2 else "Checks 12 steps away")
        ax.set_xlabel("they meet down the middle", color=SOFT, fontsize=12)
    ax = fig.add_subplot(grid[1, :])
    faint_grid(ax)
    ax.plot(reaches, both, "o-", color=ORANGE, ms=8, label="two explorers who meet")
    ax.plot(reaches, single, "o-", color=BLUE, ms=8, label="one explorer")
    ax.axhline(1, color=SOFT, ls="--", lw=1.2)
    ax.set_ylim(0, max(both) * 1.12)
    ax.set_xlabel("How far around the world checks (a hill is about 5 wide)")
    ax.set_title("Roughness of the middle line (1 = like anywhere else)")
    ax.legend()
    finish(fig, __file__, "A world made only when you look tears where two explorers meet, unless it checks two hills away")


if __name__ == "__main__":
    main(quick=quick_flag())
