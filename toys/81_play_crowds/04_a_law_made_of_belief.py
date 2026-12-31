"""Level 4 - A law of nature that is only what everyone expects.
Status: [Speculative] after the idea that laws are habits (Peirce, Sheldrake); the sums are textbook.

A coin lands heads as often as people expect it to. People expect what they have seen. So the coin
obeys the crowd and the crowd obeys the coin. The toy starts forty such universes from nothing,
then makes a small share of people stubborn, so that they never learn, and then gives everyone a short memory.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, faint_grid, finish  # noqa: E402


def long_memory(universes, flips, stubborn, generator, against=0.0):
    """Beliefs that remember everything. `stubborn` is the share of people sure of heads,
    `against` the share sure of tails. Returns times and the law at those times."""
    heads = np.ones(universes)
    marks = np.unique(np.logspace(0, np.log10(flips), 160).astype(int))
    kept, k = [], 0
    for n in range(1, flips + 1):
        law = (1 - stubborn - against) * heads / (n + 1) + stubborn
        heads += generator.random(universes) < law
        if n == marks[k]:
            kept.append(law.copy())
            k += 1
    return marks, np.array(kept)


def short_memory(universes, flips, remember, stubborn, generator):
    """Beliefs that remember only the last `remember` flips."""
    seen = (generator.random((remember, universes)) < 0.5).astype(float)
    total = seen.sum(0)
    history = np.empty((flips, universes))
    for n in range(flips):
        law = (1 - stubborn) * total / remember + stubborn
        new = (generator.random(universes) < law).astype(float)
        slot = n % remember
        total += new - seen[slot]
        seen[slot] = new
        history[n] = law
    return history


def main(quick=False):
    g = rng(9304)
    flips = 10000 if quick else 100000
    free_t, free = long_memory(40, flips, 0.0, g)
    print("Everyone remembers everything, nobody stubborn")
    print(f"  after {flips:,} flips the law differs from universe to universe: "
          f"{free[-1].min():.0%} heads to {free[-1].max():.0%} heads")
    tenth = np.argmin(np.abs(free_t - flips // 10))
    print(f"  over the last nine tenths of history it moved by {np.abs(free[-1] - free[tenth]).mean():.1%} on average")
    print("\nOne share of people is sure it is always heads: distance to their law, halved after")
    for share in (0.2, 0.1, 0.02):
        half = 2 ** (1 / share)
        t, law = long_memory(400, flips, share, g)
        gap = (1 - law).mean(1)
        begin, end = np.argmin(np.abs(t - 30)), len(t) - 1
        slope = np.log(gap[end] / gap[begin]) / np.log(t[end] / t[begin])
        print(f"  {share:4.0%} stubborn: every {half:.3g}-fold more flips   (sum says power {-share:.2f}, run gives {slope:.2f})")
    _, both = long_memory(40, flips, 0.1, g, against=0.1)
    print(f"  10 % sure of heads and 10 % sure of tails: every universe ends between "
          f"{both[-1].min():.0%} and {both[-1].max():.0%} heads")

    remember = 20
    span = 3000
    plain = short_memory(40, span, remember, 0.0, g)
    frozen = np.isin(plain[-1], (0.0, 1.0)).mean()
    ruled = short_memory(400, span, remember, 0.02, g)
    when = [int(np.argmax(ruled[:, u] >= 0.999)) for u in range(400) if (ruled[:, u] >= 0.999).any()]
    print(f"\nEveryone remembers only the last {remember} flips")
    print(f"  nobody stubborn: {frozen:.0%} of universes froze into always heads or always tails")
    print(f"  2 % stubborn: {len(when) / 400:.0%} of universes became always heads, after {np.median(when):.0f} flips (median)")

    fig, (a, b, c) = plt.subplots(3, 1, figsize=(7, 9.8))
    for ax in (a, b, c):
        faint_grid(ax)
        ax.set_ylim(-4, 104)
        ax.set_yticks([0, 50, 100])
    a.plot(free_t, 100 * free, color=BLUE, lw=1, alpha=0.75)
    a.set_xscale("log")
    a.set_title("Long memory: every universe settles on its own law\n(% heads)")
    b.plot(100 * plain[:600], color=BLUE, lw=1, alpha=0.6)
    b.set_title(f"Memory of {remember} flips: every law becomes all or nothing")
    c.plot(100 * ruled[:600, :40], color=ORANGE, lw=1, alpha=0.6)
    c.set_title("The same, with 2 % who are sure of heads")
    c.set_xlabel("Flips")
    finish(fig, __file__, "If laws were made of belief, a few stubborn people would rule any universe that forgets")


if __name__ == "__main__":
    main(quick=quick_flag())
