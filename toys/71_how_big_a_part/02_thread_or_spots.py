"""Level 2 - Thread or spots.
Status: [Proposed here]. The geometry is textbook (concentration of measure); reading sides as kinds of being is ours.

Picture the source as having n independent sides, far too many to imagine. Consciousness is k of
them. Take a random piece of the source, which is an arrow in n directions of length 1. The part
of it that lies in the mind sides has

    average share      f = k / n
    relative spread    = sqrt( 2 (n - k) / (k (n + 2)) )  which is close to  sqrt(2 / k)

So what decides between a thread (every piece holds the same thin share) and spots (some pieces
hold none) is not how small the share is. It is k, how many sides the sliver itself has. A body
made of m random pieces is steadier still: sqrt(2 / (k m)).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402

from _weird import BLUE, INK, ORANGE, AQUA, faint_grid, finish  # noqa: E402


def pieces(k, share, count, gen):
    """Shares of random unit arrows, drawn as real arrows where that is small enough to hold."""
    n = int(round(k / share))
    out = np.empty(count)
    for i in range(count):
        arrow = gen.normal(size=n)
        out[i] = (arrow[:k] ** 2).sum() / (arrow ** 2).sum()
    return n, out / share


def main(quick=False):
    print(toy_title(__file__) + "\n")
    gen = rng(820)
    share, count = 0.01, 400 if quick else 4000
    print(f"   The sliver is 1 % of the source each time. {count:,} random pieces, a quarter as many for the last row.\n")
    print("   sides in the sliver   sides in all   spread (theory)      pieces with almost none (under 1/20 of average)")
    kept = {}
    for k in (1, 10, 100, 1000):
        n, s = pieces(k, share, count if k < 1000 else count // 4, gen)
        kept[k] = s
        theory = np.sqrt(2 * (n - k) / (k * (n + 2)))
        print(f"   {k:>12,}   {n:>17,}     {100 * s.std():6.1f} % ({100 * theory:5.1f} %)     {100 * (s < 0.05).mean():5.1f} %")
    atoms = 1.4 / 0.018 * 6.022e23
    print(f"\n   A brain or a rock of 1.4 kg has about {atoms:.0e} molecules. Even with a one-sided sliver its")
    print(f"   share would be steady to {np.sqrt(2 / atoms):.0e}. So in anything you can see, random slivers are always a thread.")
    print("   Spots can only come from arrangement, never from luck.")
    print(f"\nIn one line: a one-sided sliver is missing from {100 * (kept[1] < 0.05).mean():.0f} % of tiny pieces; "
          f"a thousand-sided one from {100 * (kept[1000] < 0.05).mean():.0f} %.")
    fig, ax = plt.subplots(1, 2, figsize=(11, 5), sharey=True)
    for a, k, colour, word in ((ax[0], 1, ORANGE, "Sliver with one side: spots"),
                               (ax[1], 1000, BLUE, "Sliver with 1,000 sides: a thread")):
        s = kept[k][:150]
        a.scatter(np.arange(len(s)), s, s=26, color=colour, edgecolor="white", lw=0.5)
        a.axhline(1, color=AQUA, lw=1.5)
        a.set_title(word)
        a.set_xlabel("150 random pieces of the source")
        a.set_xticks([])
        faint_grid(a)
    ax[0].set_ylabel("how much sliver it holds (average = 1)")
    ax[0].text(2, 5.2, "many hold almost nothing", color=INK)
    ax[1].text(2, 5.2, "all hold the same thin share", color=INK)
    ax[0].set_ylim(-0.2, 6)
    finish(fig, __file__, "Both slivers are 1 % of the source. One comes in spots, the other runs through everything.", 62)


if __name__ == "__main__":
    main(quick=quick_flag())
