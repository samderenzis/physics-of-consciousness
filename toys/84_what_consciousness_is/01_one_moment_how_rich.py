"""Level 1 - Penrose's clock doesn't know how rich a moment is.
Status: [Proposed here].

In Orch OR a moment ends when gravity can no longer hold several arrangements of the same matter. The
time depends on how much mass is in two minds. The toy gives the matter 2, 4, 8 up to a million
arrangements at once and works out the energy that sets the clock. Then it adds a term that makes a
choice among more alternatives take longer, at the rate people are measured to need (Hick 1952).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402


def share_of_energy(arrangements, units, pairs, seed):
    """Mean gravity energy between two random arrangements, over that of one unit in two places times the units.

    Every unit sits left or right. Far-apart units add. Equal weights: the average runs over all pairs,
    a pair of an arrangement with itself included, which costs nothing.
    """
    r = rng(seed)
    if arrangements <= 4096:
        x = r.integers(0, 2, (arrangements, units), dtype=np.int8).astype(np.float32) * 2 - 1
        same = (x @ x.T) / units
        return ((1 - same) / 2).mean()
    a = r.integers(0, 2, (pairs, units), dtype=np.int8)
    b = r.integers(0, 2, (pairs, units), dtype=np.int8)
    return (a != b).mean() * (1 - 1 / arrangements)


def main(quick=False):
    print(toy_title(__file__))
    units, pairs = (256 if quick else 2048), (500 if quick else 4000)
    bits = np.arange(1, 21)
    share = np.array([np.mean([share_of_energy(2 ** int(b), units, pairs, s) for s in range(40 if b < 6 else 2)]) for b in bits])
    time = share[0] / share
    print(f"  energy that sets the clock: {share[0]:.3f} with 2 arrangements, {share[-1]:.3f} with {2 ** 20:,}")
    print(f"  so a moment that settles 20 bits is about {1 / time[-1]:.1f} times shorter than one that settles 1 bit")
    print("  the exact rule for the average is (1 - 1/ways)/2, so twice is the limit; taken pair by pair there is no difference at all")
    base, per_bit = 0.025, 0.150        # s; one gamma beat, and roughly Hick's cost of a bit in choosing
    slow = base * time + per_bit * bits
    print(f"  with a cost of {1000 * per_bit:.0f} ms a bit: 1 bit takes {slow[0]:.3f} s, 20 bits take {slow[-1]:.2f} s")
    print(f"  the new constant says one {1000 * base:.0f} ms beat pays for {base / per_bit:.2f} bits, or {1 / per_bit:.1f} bits a second")
    print(f"  copies per bit if 1e13 tubulins carry 10 bits: {1e13 / 10:.0e}")
    fig, ax = plt.subplots(figsize=(11, 5.4))
    ax.plot(bits, 1000 * base * time, "o-", color=BLUE)
    ax.plot(bits, 1000 * slow, "o-", color=ORANGE)
    ax.set_yscale("log")
    ax.set_yticks([10, 30, 100, 300, 1000, 3000], ["10 ms", "30 ms", "0.1 s", "0.3 s", "1 s", "3 s"])
    ax.minorticks_off()
    ax.set_ylim(8, 6000)
    ax.text(12, 27, "gravity alone: any choice takes one beat", color=BLUE, va="top", ha="center")
    ax.text(12, 900, "with a price on choosing", color=ORANGE, va="top", ha="left")
    ax.set_xticks([1, 5, 10, 15, 20], ["1\n(2 ways)", "5", "10\n(1,000 ways)", "15", "20\n(a million)"])
    ax.set(xlabel="how much is settled in the moment, bits", ylabel="how long the moment lasts")
    ax.axhline(300, color=SOFT, lw=0.8, ls=":")
    faint_grid(ax)
    finish(fig, __file__, "Choosing between two ways or a million takes gravity the same time. A moment has a length and no depth", 74)


if __name__ == "__main__":
    main(quick=quick_flag())
