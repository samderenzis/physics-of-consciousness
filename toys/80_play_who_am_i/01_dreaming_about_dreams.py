"""Level 1 - Dream, then dream about the dream, a thousand times.
Status: [Proposed here] for reading it as dreaming; the drift is textbook sampling.

A mind has seen a world, here a face made of dots. Asleep, it makes a new night of dots by
picking from what it remembers. The next night it remembers only the dream. One dreamer copies
sharply, the other a little blurred. A third is blurred too, but gets a few glances at the real
world each day. How much of the world is left, and how few glances are enough?
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, blank, faint_grid, finish  # noqa: E402

DOTS = 300


def world(count, generator):
    """Dots on a face: outline, two eyes, a mouth."""
    part = generator.random(count)
    a = generator.uniform(0, 2 * np.pi, count)
    x, y = np.cos(a), np.sin(a)
    eye = part > 0.5
    left = generator.random(count) < 0.5
    x = np.where(eye, np.where(left, -0.38, 0.38) + 0.13 * np.cos(a), x)
    y = np.where(eye, 0.3 + 0.13 * np.sin(a), y)
    mouth = part > 0.75
    m = generator.uniform(1.15 * np.pi, 1.85 * np.pi, count)
    x = np.where(mouth, 0.55 * np.cos(m), x)
    y = np.where(mouth, 0.05 + 0.6 * np.sin(m), y)
    return np.column_stack([x, y]) + generator.normal(0, 0.012, (count, 2))


def night(memory, blur, glances, generator):
    """One night: a new memory made from the old one, plus a few glances at the real world."""
    dream = memory[generator.integers(0, len(memory), len(memory))]
    dream = np.clip(dream + generator.normal(0, blur, dream.shape), -1.3, 1.3)
    if glances:
        dream[generator.integers(0, len(dream), glances)] = world(glances, generator)
    return dream


def likeness(dream, real):
    """How far the dream still covers the world and only the world, from 0 to 1."""
    d = np.sqrt(((dream[:, None] - real[None]) ** 2).sum(-1))
    covers, belongs = np.mean(d.min(0) < 0.07), np.mean(d.min(1) < 0.07)
    return 2 * covers * belongs / max(covers + belongs, 1e-9)


def main(quick=False):
    g = rng(9201)
    nights = 300 if quick else 1000
    real = world(DOTS, g)
    show = [0, 10, 100, nights]
    dreamers = {"Sharp dreamer": (0.0, 0), "Blurred dreamer": (0.02, 0),
                "Blurred, 9 glances a day": (0.02, 9)}
    kept, curve = {}, {}
    for name, (blur, glances) in dreamers.items():
        memory = real.copy()
        kept[name], curve[name] = [memory], [1.0]
        for n in range(1, nights + 1):
            memory = night(memory, blur, glances, g)
            if n in show:
                kept[name].append(memory)
                curve[name].append(likeness(memory, real))
    print("Likeness to the real world after so many nights\n")
    print("  dreamer                    " + "".join(f"{n:>8d}" for n in show) + "   different dots left")
    for name in dreamers:
        left = len(np.unique(np.round(kept[name][-1], 3), axis=0))
        print(f"  {name:26s} " + "".join(f"{v:8.2f}" for v in curve[name]) + f"   {left:8d}")

    print("\nBlurred dreamer: glances a day needed")
    scan, level = [0, 1, 3, 9, 30, 90], []
    base = np.mean([likeness(g.uniform(-1.3, 1.3, (DOTS, 2)), real) for _ in range(20)])
    for glances in scan:
        memory, late = real.copy(), []
        for n in range(nights):
            memory = night(memory, 0.02, glances, g)
            if n > nights // 2 and n % 10 == 0:
                late.append(likeness(memory, real))
        level.append(np.mean(late))
        print(f"  {glances:3d} of {DOTS} ({glances / DOTS:5.1%}): likeness {level[-1]:.2f}")
    print(f"  dots thrown anywhere: {base:.2f}")

    fig = plt.figure(figsize=(7, 9.4))
    grid = fig.add_gridspec(4, 4, height_ratios=[1, 1, 1, 1.5])
    for r, name in enumerate(dreamers):
        for c, dots in enumerate(kept[name]):
            ax = fig.add_subplot(grid[r, c])
            ax.scatter(*dots.T, s=5, color=[ORANGE, SOFT, BLUE][r], lw=0)
            ax.set_xlim(-1.4, 1.4)
            ax.set_ylim(-1.4, 1.4)
            ax.set_aspect("equal")
            blank(ax)
            if r == 0:
                ax.set_title(f"night {show[c]}", fontsize=12)
            if c == 0:
                ax.text(-1.4, -1.75, name, fontsize=12)
    ax = fig.add_subplot(grid[3, :])
    faint_grid(ax)
    ax.plot(range(len(scan)), level, "o-", color=BLUE, ms=8)
    ax.axhline(base, color=SOFT, ls="--", lw=1.2)
    ax.text(5, base - 0.09, "dots thrown anywhere", color=SOFT, ha="right")
    ax.set_xticks(range(len(scan)), [f"{100 * s / DOTS:.1f} %" for s in scan])
    ax.set_ylim(0, 1)
    ax.set_xlabel("Share of each day's memory taken from the real world")
    ax.set_title("How much of the world is kept (1 = all)")
    finish(fig, __file__, "A mind that only dreams of its dreams ends in fog, or in one scene for ever")


if __name__ == "__main__":
    main(quick=quick_flag())
