"""Level 2 - If flips leak through, does it take one big one, or many small ones?
Status: [Proposed here] The leak is invented; the arithmetic of many small pushes is textbook.

Small pushes from heads and tails point opposite ways, so they mostly cancel and the total grows like the
square root of the number of flips. The toy lets a leak build until it tips something over, then looks at the
flip on which it tipped, since that is the flip a person would blame. It tries events that are all alike, and
events where a few matter far more than the rest.

Controls: an edge that can't be reached, and a leak that heals.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

SPREADS = {"all alike": 0.25, "some matter more": 1.0, "a few matter hugely": 2.0}


def sizes(shape, spread, generator):
    """How much each flip matters, scaled so that the typical squared size is 1."""
    return np.exp(spread * generator.standard_normal(shape) - spread ** 2)


def tip(people, spread, edge, heal, longest, generator, block=250):
    """Add leaked flips until the total passes `edge`. Returns the flip number and size it tipped on."""
    from scipy.signal import lfilter
    total = np.zeros(people)
    when, blamed = np.zeros(people, int), np.zeros(people)
    for start in range(0, longest, block):
        left = np.flatnonzero(when == 0)
        if not len(left):
            break
        size = sizes((len(left), block), spread, generator)
        push = size * generator.choice([-1.0, 1.0], size.shape)
        keep = 1 - heal
        path, _ = lfilter([1], [1, -keep], push, axis=1, zi=keep * total[left][:, None])
        over = np.abs(path) > edge
        hit, first = over.any(axis=1), over.argmax(axis=1)
        when[left[hit]] = start + first[hit] + 1
        blamed[left[hit]] = size[hit, first[hit]]
        total[left] = path[:, -1]
    return when, blamed


def main(quick=False):
    g = rng(9702)
    people = 500 if quick else 4000
    walk = g.choice([-1, 1], (people, 1000)).sum(axis=1)
    print(f"A thousand equal small flips push as far as one flip {np.sqrt(np.mean(walk ** 2)):.0f} times bigger")
    print("If the side did not matter and every flip simply added up, it would be 1000\n")

    edge = 20
    print(f"Leaking in drips until it tips, at {edge} times a typical flip")
    print("  events                  tips after   blamed flip bigger than ...   ordinary flip blamed")
    ranks, blame = {}, {}
    for name, spread in SPREADS.items():
        when, blamed = tip(people, spread, edge, 0.0, 20_000, g)
        pool = np.sort(sizes(200_000, spread, g))
        rank = np.searchsorted(pool, blamed[when > 0]) / len(pool)
        ranks[name] = rank
        blame[name] = np.mean(rank < 0.9)
        print(f"  {name:22s} {np.median(when[when > 0]):7.0f} flips {np.median(rank):14.0%} of all flips"
              f" {blame[name]:19.0%}")
    print("  (ordinary: not among the biggest tenth)")

    print("\nWith a threshold instead, only flips above the bar get in")
    pool = np.sort(sizes(200_000, 1.0, g))
    for bar in (3, 10):
        share = 1 - np.searchsorted(pool, bar) / len(pool)
        print(f"  bar at {bar:2d} times a typical flip: one flip in {1 / share:,.0f} gets in, "
              f"and the blamed flip is always among the biggest {share:.2%}")

    print("\nControls and healing, events that matter unequally")
    quiet, _ = tip(200, 0.0, 1e9, 0.0, 1000, g)
    print(f"  an edge that can't be reached: {np.mean(quiet > 0):.0%} tip")
    for heal in (0.0, 0.001, 0.01):
        when, _ = tip(people // 4, 1.0, edge, heal, 5000, g)
        print(f"  heals {heal:.1%} per flip: {np.mean(when > 0):4.0%} have tipped after 5,000 flips")

    fig, (a, b) = plt.subplots(2, 1, figsize=(7, 9), height_ratios=[1, 1.05])
    size = sizes(3000, 1.0, g) * g.choice([-1.0, 1.0], 3000)
    total = size.cumsum()
    end = np.argmax(np.abs(total) > edge) if (np.abs(total) > edge).any() else len(total) - 1
    a.plot(total[:end + 1], color=BLUE)
    a.plot(end, total[end], "o", ms=14, color=ORANGE)
    a.annotate("the flip that\ngets the blame", (end, total[end]), (end * 0.86, total[end] * 0.28), fontsize=13,
               ha="center", va="center", arrowprops=dict(arrowstyle="-", color=SOFT))
    a.axhline(np.sign(total[end]) * edge, color=SOFT, ls="--", lw=1.2)
    a.set_yticks([0])
    a.set_xlabel("Flips so far")
    a.set_title("One leak filling up until it tips")
    faint_grid(b)
    names = list(SPREADS)
    b.bar([n.replace(" matter", "\nmatter") for n in names], [100 * blame[n] for n in names], color=ORANGE, width=0.6)
    for i, n in enumerate(names):
        b.text(i, 100 * blame[n] + 2, f"{blame[n]:.0%}", ha="center", fontsize=15)
    b.set_ylim(0, 110)
    b.set_yticks([])
    b.spines["left"].set_visible(False)
    b.set_title("How often the blamed flip was an ordinary one")
    finish(fig, __file__, "The flip that tips you over gets the blame. If flips are much alike, it was usually an ordinary one")


if __name__ == "__main__":
    main(quick=quick_flag())
