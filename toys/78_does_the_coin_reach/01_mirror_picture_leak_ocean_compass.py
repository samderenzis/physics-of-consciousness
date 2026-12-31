"""Level 1 - Six answers to "does a coin flip reach consciousness?", and whether any report could tell them apart.
Status: [Proposed here] Every layer is invented. The toy shows what each answer would look like, not which is true.

Awareness is a layer that takes in the flip (heads +1, tails -1, times how much it matters) and makes the
report. Consciousness is a second layer under it, built six ways:
  mirror     nothing reaches it
  picture    it is nothing beyond what is in awareness at that moment
  drips      every flip leaves a little, and it stays
  threshold  only a big flip gets through, and then it stays
  ocean      every flip leaves a little, shared over something a million times larger
  compass    the flip turns what it points at, and never how much of it there is
A return path of strength g lets the deep layer colour the next report. An outsider who knows the coin and
all six designs reads the reports and says which one it has. 50 % is a guess.

Control: the mirror against a second mirror.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import AQUA, BLUE, GREEN, INK, ORANGE, SOFT, VIOLET, YELLOW, faint_grid, finish  # noqa: E402

NAMES = ["mirror", "picture", "drips", "threshold", "ocean", "compass"]
COLOURS = [BLUE, YELLOW, ORANGE, VIOLET, AQUA, GREEN]
LEAK, BAR, VAST = 0.1, 12.0, 1e6


def events(people, flips, generator):
    """What each flip brings: a side, times how much it matters. Most matter little and a few a lot."""
    size = np.exp(generator.standard_normal((people, flips)))
    return generator.choice([-1.0, 1.0], (people, flips)) * size


def deep_layer(name, came):
    """The state of consciousness after each flip, for one of the six answers."""
    if name == "mirror":
        return np.zeros_like(came)
    if name == "picture":
        return came.copy()
    if name == "drips":
        return LEAK * came.cumsum(axis=1)
    if name == "threshold":
        return np.where(np.abs(came) > BAR, came, 0.0).cumsum(axis=1)
    if name == "ocean":
        return LEAK * came.cumsum(axis=1) / VAST
    if name == "compass":
        return np.ones_like(came)
    raise ValueError(name)


def coloured(name, came, back):
    """What the return path adds to each report: the deep state left by the flip before, times `back`.

    The compass sends back how much of it there is, which never changes, so it adds nothing that varies.
    """
    deep = deep_layer(name, came)
    add = np.zeros_like(came)
    add[:, 1:] = back * deep[:, :-1]
    return np.zeros_like(came) if name == "compass" else add


def told_apart(first, second, back, people, flips, generator):
    """How often the outsider names the right one of two answers from the reports alone."""
    came = events(people, flips, generator)
    gap = coloured(first, came, back) - coloured(second, came, back)
    # The reports are gap plus noise of size 1 when `first` is true, so the best guess sums gap times report.
    distance = np.sqrt((gap ** 2).sum(axis=1))
    draw = generator.standard_normal(people)
    right = np.where(distance > 0, draw < distance / 2, generator.random(people) < 0.5)
    return right.mean()


def flips_needed(first, second, back, generator, target=0.95):
    """Flips before the outsider is right 95 times in 100, by doubling. Infinity past 65,536."""
    flips = 16
    while flips <= 65_536:
        people = max(100, min(2000, 6_000_000 // flips))
        if told_apart(first, second, back, people, flips, generator) >= target:
            return flips
        flips *= 2
    return np.inf


def main(quick=False):
    g = rng(9701)
    flips = 1000
    came = events(1, flips, g)
    print("The same thousand flips, seen by six kinds of consciousness\n")
    print("  answer       moved once by the biggest flip   where it stands at the end")
    biggest = np.abs(came[0]).argmax()
    for name in NAMES:
        deep = deep_layer(name, came)[0]
        jump = abs(deep[biggest] - (deep[biggest - 1] if biggest else 0))
        print(f"  {name:10s} {jump:20.6f} {deep[-1]:27.6f}")

    people = 1000 if quick else 4000
    print(f"\nTelling them apart from {flips} reports (50 % is a guess)")
    grids = {}
    for back in (0.0, 0.3):
        grid = np.full((6, 6), 0.5)
        for i in range(6):
            for j in range(6):
                if i >= j:
                    grid[i, j] = told_apart(NAMES[i], NAMES[j], back, people, flips, g)
        grids[back] = grid
        low = [grid[i, j] for i in range(6) for j in range(i)]
        print(f"  return path {back:.1f}: worst pair {min(low):.0%}, best pair {max(low):.0%}, "
              f"mirror against mirror {grid[0, 0]:.0%}")

    print("\nFlips needed to tell each from the mirror, right 95 times in 100")
    print("  answer        return 0.01            0.1              1")
    for name in NAMES[1:]:
        needed = [flips_needed(name, "mirror", b, g) for b in (0.01, 0.1, 1.0)]
        if name == "drips":
            drips = needed
        if name == "ocean":     # the drips' answer times VAST, because the flips needed grow as 1 / (leak x return)
            needed = [n * VAST for n in drips]
        print(f"  {name:10s}" + "".join(f"{n:15,.0f}" if np.isfinite(n) else "          never" for n in needed))
    print(f"  (the ocean row is worked out from the drips row, since both grow the same way; at one flip every "
          f"ten seconds\n   its first figure is {drips[0] * VAST / 3.156e6:,.0f} years)")

    fig = plt.figure(figsize=(7, 11))
    spec = fig.add_gridspec(2, 1, height_ratios=[1.25, 1])
    top = spec[0].subgridspec(6, 1, hspace=0.12)
    for k, (name, colour) in enumerate(zip(NAMES, COLOURS)):
        ax = fig.add_subplot(top[k])
        deep = deep_layer(name, came)[0]
        ax.plot(deep, color=colour, lw=1.4 if name == "picture" else 3)
        ax.set_xlim(-260, 1010)
        ax.set_ylim(-52, 52)
        ax.set_xticks([])
        ax.set_yticks([])
        for side in ax.spines.values():
            side.set_visible(False)
        ax.text(-20, 0, name, fontsize=14, fontweight="bold", color=INK, ha="right", va="center")
        if k == 0:
            ax.set_title("What a thousand flips do to consciousness, by each answer")
    low = fig.add_subplot(spec[1])
    faint_grid(low)
    for shift, back, colour, label in ((-0.2, 0.0, SOFT, "nothing comes back up"),
                                       (0.2, 0.3, ORANGE, "a little comes back up")):
        scores = [100 * grids[back][i, 0] for i in range(1, 6)]
        low.bar(np.arange(5) + shift, scores, 0.38, color=colour, label=label)
        for x, v in enumerate(scores):
            low.text(x + shift, v + 1.5, f"{v:.0f}", ha="center", fontsize=12)
    low.axhline(50, color=INK, lw=1.2, ls="--")
    low.set_xticks(range(5), NAMES[1:], fontsize=12.5)
    low.set_ylim(0, 128)
    low.set_yticks([0, 50, 100])
    low.legend(loc="upper center", ncols=2)
    low.set_title("Told from the mirror by its reports, % right (50 is a guess)")
    finish(fig, __file__, "Six answers, one set of reports: unless something comes back up, nobody can tell")


if __name__ == "__main__":
    main(quick=quick_flag())
