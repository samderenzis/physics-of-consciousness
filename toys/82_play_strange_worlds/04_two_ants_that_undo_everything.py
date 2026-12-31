"""Level 4 - Two ants that meet, and live each other's lives backwards.
Status: [Established] Langton's ant and its reversibility; the counts and the reading are ours.

On white ground an ant turns right, on black it turns left; it flips the colour of the ground and
steps on. Alone it makes a mess for ten thousand steps and then, with no plan, builds a straight
road for ever. The toy checks that on messy ground and with a heap of mess in the road's way.

Then it sets two ants loose on a random mess. The rule can be run backwards as well as forwards, and
one kind of meeting turns the pair round: each then walks the other's path back to its beginning,
undoing every change, until the ground is just as it was. One ant alone, and three together, are the
controls.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, blank, faint_grid, finish  # noqa: E402

DX, DY = (0, 1, 0, -1), (-1, 0, 1, 0)


def road_start(black, x, y, way, limit):
    """Steps until the ant is on a road: from then on every 104 steps repeat, one place further on."""
    black = set(black)
    turns, where = [], []
    for step in range(limit):
        spot = (x, y)
        if spot in black:
            black.remove(spot)
            way = (way - 1) % 4
        else:
            black.add(spot)
            way = (way + 1) % 4
        x, y = x + DX[way], y + DY[way]
        turns.append(way)
        where.append((x, y))
        if step % 520 == 519 and step >= 1560:
            if turns[-1040:-520] == turns[-520:] and turns[-1040:-936] == turns[-936:-832]:
                back = len(turns) - 1
                while back >= 104 and turns[back] == turns[back - 104]:
                    back -= 1
                return back, black, (x, y, way), where
    return None, black, (x, y, way), where


def messy(share, half, generator):
    """Ground with a share of black spots in a square."""
    grid = generator.random((2 * half + 1, 2 * half + 1)) < share
    return {(int(i) - half, int(j) - half) for i, j in np.argwhere(grid)}


def together(ants, ground, limit):
    """Ants moving in turn. Returns the step at which the ground is as it began (or 0), how many
    spots are changed at each step, and the ground and ants half way and at the end."""
    black, begun = set(ground), set(ground)
    ants = [list(a) for a in ants]
    changed, states = [], []
    for step in range(1, limit + 1):
        for ant in ants:
            spot = (ant[0], ant[1])
            if spot in black:
                black.remove(spot)
                ant[2] = (ant[2] - 1) % 4
            else:
                black.add(spot)
                ant[2] = (ant[2] + 1) % 4
            ant[0] += DX[ant[2]]
            ant[1] += DY[ant[2]]
        changed.append(len(black ^ begun))
        states.append([tuple(a) for a in ants])
        if black == begun:
            return step, changed, states
    return 0, changed, states


def beginnings(count, generator):
    """The first ant at the origin and the rest scattered within seven spots."""
    return [(0, 0, 0)] + [(int(generator.integers(1, 7)) * (-1) ** k, int(generator.integers(-7, 7)),
                           int(generator.integers(4))) for k in range(count - 1)]


def main(quick=False):
    g = rng(9404)
    tries = 12 if quick else 80
    limit = 40000 if quick else 150000
    clean, _, _, trail = road_start(set(), 0, 0, 0, limit)
    print(f"Clean ground: the road begins at step {clean:,}\n")
    print("  black at the start   found a road   steps (median)   fastest   slowest")
    for share in (0.02, 0.1, 0.3, 0.5):
        found = [road_start(messy(share, 20, g), 0, 0, 0, limit)[0] for _ in range(tries)]
        done = [f for f in found if f is not None]
        print(f"  {share:12.0%}         {len(done):4d} of {tries}   {np.median(done):12,.0f}   {min(done):8,}   {max(done):8,}")

    lost = []
    for _ in range(tries):
        _, black, (x, y, way), where = road_start(set(), 0, 0, 0, limit)
        ahead = (where[-1][0] - where[-1041][0], where[-1][1] - where[-1041][1])
        cx, cy = x + int(np.sign(ahead[0])) * 14, y + int(np.sign(ahead[1])) * 14
        black |= {(cx + i, cy + j) for i, j in messy(0.3, 8, g)}
        lost.append(road_start(black, x, y, way, limit)[0])
    again = [v for v in lost if v is not None]
    print(f"\nA heap of mess in the way: {len(again)} of {tries} found a road again, "
          f"after {np.median(again):,.0f} steps (median)")

    checked = 60 if quick else 400
    longest = 6000
    print(f"\nAnts on a random mess: how often it is put back exactly, within {longest:,} steps")
    example = None
    for count in (1, 2, 3):
        undone, met, swapped = [], 0, 0
        for _ in range(checked):
            ground, ants = messy(0.3, 6, g), beginnings(count, g)
            end, changed, states = together(ants, ground, longest)
            if end > 100:
                undone.append(end)
                if count == 2:
                    (ax_, ay_, _), (bx_, by_, _) = states[end // 2 - 1]
                    met += abs(ax_ - bx_) + abs(ay_ - by_) <= 1
                    (ax_, ay_, _), (bx_, by_, _) = states[end - 1]
                    swapped += (abs(ax_ - ants[1][0]) + abs(ay_ - ants[1][1]) <= 1
                                and abs(bx_) + abs(by_) <= 1)
                    if example is None and 1200 < end < 2400:
                        example = ground, ants, end, changed, states
        tail = f", after {np.median(undone):,.0f} steps (median)" if undone else ""
        print(f"  {count} ant{'s' if count > 1 else ''}: {len(undone)} of {checked} ({len(undone) / checked:.0%}){tail}")
        if count == 2:
            print(f"    side by side or on one spot exactly half way: {met} of {len(undone)}")
            print(f"    each ends beside the other's starting place: {swapped} of {len(undone)}")

    ground, ants, end, changed, _ = example
    mirror = all(changed[k] == changed[end - 2 - k] for k in range(end - 1))
    print(f"  the one drawn: {end:,} steps, most spots changed {max(changed)}, "
          f"second half an exact mirror of the first: {mirror}")

    def ground_at(step):
        black = set(ground)
        walkers = [list(a) for a in ants]
        for _ in range(step):
            for ant in walkers:
                spot = (ant[0], ant[1])
                ant[2] = (ant[2] + (-1 if spot in black else 1)) % 4
                black ^= {spot}
                ant[0] += DX[ant[2]]
                ant[1] += DY[ant[2]]
        return black, walkers

    fig = plt.figure(figsize=(7, 9.4))
    grid = fig.add_gridspec(3, 3, height_ratios=[1, 0.95, 1.05])
    views = [(0, "The start"), (end // 2, "They meet"), (end, "The end")]
    spots = np.array([p for step, _ in views for p in ground_at(step)[0]])
    low, high = spots.min(0) - 2, spots.max(0) + 2
    wide = max(high - low) + 1
    for c, (step, name) in enumerate(views):
        black, walkers = ground_at(step)
        board = np.zeros((wide, wide))
        for x, y in black:
            board[y - low[1], x - low[0]] = 1
        ax = fig.add_subplot(grid[0, c])
        ax.imshow(board, cmap="Greys", vmax=1.7, interpolation="nearest")
        for (x, y, _), colour in zip(walkers, (BLUE, ORANGE)):
            ax.plot(x - low[0], y - low[1], "o", color=colour, ms=9, mec="white")
        blank(ax)
        ax.set_title(f"{name}\n(step {step:,})", fontsize=13)
    ax = fig.add_subplot(grid[1, :])
    faint_grid(ax)
    ax.fill_between(range(1, end + 1), changed, color=ORANGE, lw=0)
    ax.axvline(end / 2, color=SOFT, ls="--", lw=1.2)
    ax.set_title("Spots of ground changed since the start")
    ax.set_xlabel("Step")
    ax = fig.add_subplot(grid[2, :])
    pts = np.array(trail[:clean + 2600])
    if np.ptp(pts[:, 1]) > np.ptp(pts[:, 0]):
        pts = pts[:, ::-1]
    ax.plot(*pts[:clean].T, color=BLUE, lw=0.5, alpha=0.8)
    ax.plot(*pts[clean:].T, color=ORANGE, lw=0.9)
    ax.set_aspect("equal")
    blank(ax)
    ax.set_title(f"One ant alone: {clean:,} steps of mess, then a road")
    finish(fig, __file__, "Two ants meet, and each walks the other's path backwards until all they did is undone")


if __name__ == "__main__":
    main(quick=quick_flag())
