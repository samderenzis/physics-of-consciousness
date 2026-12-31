"""Level 1 - How many worlds fit in one source.
Status: [Proposed here]. The geometry is textbook; reading directions as worlds is ours.

Think of a world as one direction in a source with n independent sides. Two worlds with nothing in
common are at right angles, and only n of those fit. But let them be ALMOST at right angles, leaning
along each other by no more than e, and the number that fits explodes. (The overlap is the lean squared.)

    worlds that fit ~ exp( c n e^2 ) ,    chance of finding one inside another = overlap^2 ~ 1 / n .

So the vaster the source, the more worlds it holds and the less they touch.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402

from _weird import BLUE, INK, ORANGE, faint_grid, finish  # noqa: E402


def fill(n, limit, misses, cap, gen):
    """Keep adding random directions that clear every earlier one; stop after many misses in a row."""
    kept = np.empty((cap, n))
    count = miss = 0
    while miss < misses and count < cap:
        batch = gen.normal(size=(64, n))
        batch /= np.linalg.norm(batch, axis=1, keepdims=True)
        for v in batch:
            if count and np.abs(kept[:count] @ v).max() > limit:
                miss += 1
            else:
                kept[count] = v
                count, miss = count + 1, 0
            if miss >= misses or count >= cap:
                break
    return count


def main(quick=False):
    print(toy_title(__file__) + "\n")
    gen, limit = rng(1010), 0.4
    sides = (10, 20, 30, 40, 50) if quick else (10, 20, 30, 40, 50, 60)
    print(f"   one world may lean along another by at most {limit}\n")
    print("   sides   worlds quite separate   worlds nearly separate (found by trying, so at least)")
    found = []
    for n in sides:
        found.append(fill(n, limit, 300 if quick else 1500, 20000, gen))
        print(f"   {n:>5}   {n:>21}   {found[-1]:>12,}")
    rate = np.polyfit(sides[1:], np.log(found[1:]), 1)[0]
    print(f"\n   every {np.log(10) / rate:.0f} more sides make room for ten times as many. At 1,000 sides that would be about 10^{rate * 1000 / np.log(10):.0f}.")
    n = 1000
    a = gen.normal(size=(400, n))
    a /= np.linalg.norm(a, axis=1, keepdims=True)
    touch = ((a @ a.T)[np.triu_indices(400, 1)] ** 2).mean()
    print(f"   at {n:,} sides, two random worlds overlap in {touch:.1e} of themselves (theory {1 / n:.1e})")
    print(f"\nIn one line: a source with {sides[-1]} sides holds {found[-1]:,} nearly separate worlds, not {sides[-1]}, and the number grows tenfold every {np.log(10) / rate:.0f} sides.")
    fig, ax = plt.subplots(figsize=(10, 5.2))
    ax.plot(sides, found, "o-", color=BLUE)
    ax.plot(sides, sides, "s-", color=ORANGE)
    ax.set_yscale("log")
    ax.set_xlabel("sides the source has")
    ax.set_ylabel("worlds that fit")
    ax.text(sides[-1] - 1, found[-1] * 1.35, f"{found[-1]:,} nearly separate", ha="right", color=INK)
    ax.text(sides[-1], sides[-1] * 0.45, f"{sides[-1]} quite separate", ha="right", color=INK)
    ax.set_ylim(5, max(found) * 3)
    faint_grid(ax)
    finish(fig, __file__, "Let worlds touch very slightly, and one source has room for enormously many.", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
