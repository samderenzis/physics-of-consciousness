"""Level 2 - Moods that eat each other: how many before the mind locks solid?
Status: [Proposed here] for reading it as moods; the model is a known one (Frachebourg and Krapivsky 1998).

Every spot of a sheet is in one mood. Mood 1 takes over mood 2, 2 takes 3, and so on round to the last,
which takes 1. Moods that are not next to each other in the ring leave each other alone. The toy
starts from a jumble and waits, with 3 to 20 moods, and asks whether anything is still changing.

Then it repeats this on a line, and lets a locked sheet have a few random mood changes.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, EIGHT, ORANGE, blank, faint_grid, finish  # noqa: E402


def sweep(sheet, moods, generator, restless=0.0):
    """Every spot, in random halves, meets one random neighbour and is taken over if it can be."""
    spots = generator.random(sheet.shape) < 0.5
    line = sheet.shape[0] == 1
    way = generator.integers(0, 2 if line else 4)
    axis, step = (1, 1 - 2 * (way % 2)) if line or way < 2 else (0, 1 - 2 * (way % 2))
    neighbour = np.roll(sheet, step, axis)
    eaten = spots & ((neighbour + 1) % moods == sheet)
    new = np.where(eaten, neighbour, sheet)
    if restless:
        jump = generator.random(sheet.shape) < restless
        new = np.where(jump, generator.integers(0, moods, sheet.shape), new)
    return new


def borders_alive(sheet, moods):
    """Share of neighbouring pairs in which one can take the other."""
    live = []
    for axis in ((1,) if sheet.shape[0] == 1 else (0, 1)):
        gap = (np.roll(sheet, 1, axis) - sheet) % moods
        live.append(np.mean((gap == 1) | (gap == moods - 1)))
    return float(np.mean(live))


def settle(shape, moods, sweeps, generator, restless=0.0, start=None):
    """Run it and report how alive it still is."""
    sheet = generator.integers(0, moods, shape) if start is None else start
    for _ in range(sweeps):
        sheet = sweep(sheet, moods, generator, restless)
    return sheet, borders_alive(sheet, moods)


def main(quick=False):
    g = rng(9402)
    size = 64 if quick else 100
    sweeps = 1500 if quick else 10000
    counts = [3, 4, 5, 6, 7, 8, 10, 12, 13, 14, 15, 16, 18, 20]
    print(f"Share of borders still moving after {sweeps:,} rounds\n\n  moods   on a sheet   on a line")
    sheet_life, line_life, kept = [], [], {}
    for m in counts:
        kept[m], alive = settle((size, size), m, sweeps, g)
        sheet_life.append(alive)
        line_life.append(settle((1, 4000), m, sweeps, g)[1])
        print(f"  {m:5d}   {alive:9.1%}   {line_life[-1]:9.1%}")
    big = 100 if quick else 220
    print(f"\nIs it the size? A sheet {big} wide, two tries, share of borders moving")
    for m in (10, 11, 12, 13):
        tries = [settle((big, big), m, sweeps // 2, g)[1] for _ in range(2)]
        print(f"  {m} moods: {tries[0]:.1%} and {tries[1]:.1%}")
    print("\nA locked sheet of 20 moods, given random mood changes")
    for restless in (1e-4, 1e-3, 1e-2):
        _, alive = settle((size, size), 20, sweeps // 2, g, restless, kept[20].copy())
        print(f"  one spot in {1 / restless:,.0f} each round: {alive:.1%} of borders moving")

    from matplotlib.colors import ListedColormap
    fig = plt.figure(figsize=(7, 8.8))
    grid = fig.add_gridspec(2, 2, height_ratios=[1, 1.1])
    for c, m in enumerate((5, 20)):
        ax = fig.add_subplot(grid[0, c])
        colours = ListedColormap(EIGHT[:5]) if m == 5 else "twilight"
        ax.imshow(kept[m], cmap=colours, interpolation="nearest", vmin=0, vmax=m - 1 if m == 5 else m)
        blank(ax)
        ax.set_title(f"{m} moods: " + ("never rests" if m == 5 else "locked solid"))
    ax = fig.add_subplot(grid[1, :])
    faint_grid(ax)
    ax.plot(counts, [100 * v for v in sheet_life], "o-", color=ORANGE, ms=8, label="on a sheet")
    ax.plot(counts, [100 * v for v in line_life], "o-", color=BLUE, ms=8, label="on a line")
    ax.set_xticks([3, 5, 8, 10, 12, 14, 16, 18, 20])
    ax.set_ylim(bottom=-1)
    ax.set_xlabel("Number of moods")
    ax.set_title("Borders still moving at the end, %")
    ax.legend()
    finish(fig, __file__, "Up to ten moods can chase each other for ever. With a dozen the whole mind locks solid")


if __name__ == "__main__":
    main(quick=quick_flag())
