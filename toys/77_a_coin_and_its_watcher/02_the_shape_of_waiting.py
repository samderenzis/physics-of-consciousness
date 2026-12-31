"""Level 2 - One bit of news, delivered in different ways, and how much suspense each gives.
Status: [Proposed here] for the comparison; the measures of suspense and surprise are Ely, Frankel & Kamenica (2015).

Belief is the chance you give to heads. Suspense at a moment is how far you expect your belief to move next
(the spread of the next step). Surprise is how far it did move. The toy delivers the same coin five ways.

Control: a two-headed coin.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import AQUA, BLUE, ORANGE, SOFT, VIOLET, faint_grid, finish  # noqa: E402

STEPS = 9


def one_drop(people, generator):
    """Nothing until the landing, then everything."""
    path = np.full((people, STEPS + 1), 0.5)
    path[:, -1] = generator.integers(0, 2, people)
    return path


def told_early(people, generator):
    """The answer at the first step, then a long wait with nothing left to learn."""
    path = np.full((people, STEPS + 1), 0.5)
    path[:, 1:] = generator.integers(0, 2, people)[:, None]
    return path


def even_drip(people, generator):
    """The plan that spreads the suspense evenly: at step t belief is 0.5 +- 0.5 sqrt(t/T)."""
    path = np.full((people, STEPS + 1), 0.5)
    side = generator.choice([-1.0, 1.0], people)
    for t in range(1, STEPS + 1):
        old, new = np.sqrt((t - 1) / STEPS), np.sqrt(t / STEPS)
        stay = 0.5 * (1 + old / new)
        side = np.where(generator.random(people) < stay, side, -side)
        path[:, t] = 0.5 + 0.5 * side * new
    return path


def best_of_nine(people, generator):
    """Nine flips, and the side with most of them wins."""
    from scipy.stats import binom
    flips = generator.integers(0, 2, (people, STEPS)).cumsum(axis=1)
    path = np.full((people, STEPS + 1), 0.5)
    for t in range(1, STEPS + 1):
        path[:, t] = binom.sf(4 - flips[:, t - 1], STEPS - t, 0.5)
    return path


def two_headed(people, generator):
    """A coin whose answer is already known. The generator is drawn from so all five cost the same."""
    generator.integers(0, 2, people)
    return np.ones((people, STEPS + 1))


def felt(path):
    """Suspense and surprise at each step, and the total squared movement of belief."""
    step = np.diff(path, axis=1)
    suspense = np.empty(STEPS)
    for t in range(STEPS):
        here = np.round(path[:, t], 9)
        _, group = np.unique(here, return_inverse=True)
        spread = np.bincount(group, step[:, t] ** 2) / np.bincount(group)
        suspense[t] = np.sqrt(spread)[group].mean()
    return suspense, np.abs(step).mean(axis=0), (step ** 2).sum(axis=1).mean()


def main(quick=False):
    g = rng(9602)
    people = 20_000 if quick else 400_000
    ways = {"All at the landing": (one_drop, BLUE), "Even drips": (even_drip, ORANGE),
            "Best of nine flips": (best_of_nine, AQUA), "Told early": (told_early, VIOLET),
            "Two-headed coin": (two_headed, SOFT)}
    print(f"One bit of news over {STEPS} steps, {people} people\n")
    print("  way                  total movement   suspense   surprise")
    results = {}
    for name, (make, colour) in ways.items():
        suspense, surprise, total = felt(make(people, g))
        results[name] = (suspense, surprise, colour)
        print(f"  {name:20s} {total:12.3f} {suspense.sum():12.2f} {surprise.sum():10.2f}")
    drip, drop = results["Even drips"][0].sum(), results["All at the landing"][0].sum()
    nine = results["Best of nine flips"][0].sum()
    print(f"\n  drips against one landing: {drip / drop:.1f} times the suspense")
    print(f"  best of nine against one landing: {nine / drop:.1f} times")

    fig, (a, b) = plt.subplots(2, 1, figsize=(7, 9), height_ratios=[1, 1.1])
    names = [n for n in ways if n != "Two-headed coin"] + ["Two-headed coin"]
    values = [results[n][0].sum() for n in names]
    a.barh(range(len(names)), values, color=[results[n][2] for n in names], height=0.62)
    for i, v in enumerate(values):
        a.text(v + 0.02, i, f"{v:.2f}", va="center", fontsize=14)
    a.set_yticks(range(len(names)), names, fontsize=14, color="#191919")
    a.invert_yaxis()
    a.set_xticks([])
    a.spines["bottom"].set_visible(False)
    a.set_xlim(0, 1.8)
    a.set_title("Suspense felt over the whole wait")
    faint_grid(b)
    ticks = np.arange(1, STEPS + 1)
    for name in ("All at the landing", "Even drips", "Best of nine flips", "Told early"):
        b.plot(ticks, results[name][0], "o-", color=results[name][2], ms=6, label=name)
    b.legend(loc="upper center", ncols=2, fontsize=11.5)
    b.set_ylim(-0.02, 0.68)
    b.set_xlabel("Step of the wait")
    b.set_title("Suspense at each step")
    finish(fig, __file__, f"The same news gives {drip / drop:.0f} times the suspense when it arrives in drips")


if __name__ == "__main__":
    main(quick=quick_flag())
