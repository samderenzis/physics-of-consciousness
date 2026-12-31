"""Level 2 - Laws that began as habits.
Status: [Proposed here]. The urn is textbook (Polya). Laws as habits is Peirce's idea (1891).

A source with no preference has nothing to choose a law with. Suppose its first acts were pure
chance and each act made the same act a little likelier. Drop a red or a blue ball in an urn,
matching one drawn at random: the mix settles, but where it settles is an accident.

After N acts the next act moves the mix by about 1/N, so a habit as old as the universe should
still be drifting by about

    (1/a) da/dt ~ 1 / (age of the universe) .

Atomic clocks have looked. The fine-structure constant drifts by 1.8 (2.5) parts in 10^19 a
year (Filzinger and others 2023), which is no drift at all as far as anyone can tell.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402

from _weird import BLUE, EIGHT, INK, ORANGE, faint_grid, finish  # noqa: E402

AGE = 13.8e9                      # years
DRIFT, ERROR = 1.8e-19, 2.5e-19   # per year, Filzinger and others 2023


def urns(count, acts, gen):
    red, total = np.ones(count), 2.0
    out = np.empty((acts, count))
    for t in range(acts):
        red += gen.random(count) < red / total
        total += 1
        out[t] = red / total
    return out


def main(quick=False):
    print(toy_title(__file__) + "\n")
    gen = rng(730)
    acts = 500 if quick else 5000
    runs = urns(400, acts, gen)
    ends = runs[-1]
    late = np.abs(runs[-1] - runs[acts // 2]).mean()
    print(f"   400 worlds, {acts:,} acts each. Where they settled: from {ends.min():.2f} to {ends.max():.2f}, spread {ends.std():.2f}")
    print(f"   (every value equally likely would give {1 / np.sqrt(12):.2f}). Moved in the second half: {late:.3f} on average")
    plain = 1 / AGE
    limit = abs(DRIFT) + 2 * ERROR
    print(f"\n   a habit as old as the universe should drift by   {plain:.1e} a year")
    print(f"   clocks allow at most (two error bars)             {limit:.1e} a year")
    print(f"   so the plain habit is {plain / limit:.1e} times too restless: it is ruled out")
    votes = 1 / (AGE * limit ** 2)
    print(f"\n   a habit settled by votes jitters by 1/sqrt(votes x age) a year instead.")
    print(f"   it survives if at least {votes:.1e} acts have been cast, about 1 for every {7e27 / votes:.0f} atoms in one person.")
    print(f"\nIn one line: laws learned slowly with age are out by a factor of {plain / limit:.0e}; laws settled by a vast vote are still in.")
    fig, ax = plt.subplots(1, 2, figsize=(11, 5))
    for i in range(8):
        ax[0].plot(np.arange(1, acts + 1), runs[:, i], color=EIGHT[i], lw=2)
    ax[0].set_xscale("log")
    ax[0].set_ylim(0, 1)
    ax[0].set_xlabel("acts so far")
    ax[0].set_ylabel("the law it settles into")
    ax[0].set_title("Eight worlds, same rule, eight laws")
    faint_grid(ax[0])
    vals = np.log10([plain, limit])
    ax[1].barh([1, 0], vals + 20, left=-20, color=[ORANGE, BLUE], height=0.45)
    ax[1].text(vals[0] - 0.2, 1, "habit as old as the universe", ha="right", va="center", color="white", fontsize=11)
    ax[1].text(vals[1] + 0.2, 0, "the most clocks allow", va="center", color=INK, fontsize=11)
    ax[1].set_yticks([])
    ax[1].set_xticks([-20, -18, -16, -14, -12, -10], [f"$10^{{{k}}}$" for k in (-20, -18, -16, -14, -12, -10)])
    ax[1].set_xlabel("drift of a law in one year")
    ax[1].set_title("Are the laws still settling?")
    faint_grid(ax[1], "x")
    finish(fig, __file__, "Habits can make laws, but slow ones would still show, and clocks see nothing.")


if __name__ == "__main__":
    main(quick=quick_flag())
