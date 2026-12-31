"""Level 1 - The whole that never changed.
Status: [Proposed here]. The quantum sums are textbook; reading them as a picture of the source is ours.

Part 1. A ring of quantum needles, each pulled to point the same way as its neighbours, with a
sideways push h that keeps them undecided:

    H = -sum_i z_i z_(i+1) - h sum_i x_i.

The lowest state is even: up and down count exactly alike, so the whole never takes a side.
We ask two questions of it. Which way does the whole lean? If one needle asks the needle
opposite, how often do they agree?

Part 2. A whole that does not change at all, made of a clock and a pointer (Page and Wootters
1983). Stepping both together leaves the whole exactly as it was. Yet for each clock reading
the pointer points somewhere else.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402

from _weird import BLUE, INK, ORANGE, SOFT, faint_grid, finish  # noqa: E402


def lowest_even_state(n, h):
    """Lowest state of the ring, by Lanczos on the full space."""
    from scipy.sparse.linalg import LinearOperator, eigsh
    size = 2 ** n
    idx = np.arange(size)
    z = 1 - 2 * ((idx[:, None] >> np.arange(n)) & 1)
    bond = -(z * np.roll(z, -1, axis=1)).sum(axis=1).astype(float)

    def act(v):
        v = v.ravel()
        out = bond * v
        for i in range(n):
            out -= h * v[idx ^ (1 << i)]
        return out

    start = np.ones(size)            # starts even, and the rule keeps it even
    val, vec = eigsh(LinearOperator((size, size), matvec=act, dtype=float), k=1, which="SA", v0=start)
    v = vec[:, 0]
    flip = size - 1 - idx            # every needle turned over
    v = v + v[flip]                  # rounding can let a trace of the odd state in
    return val[0], v / np.linalg.norm(v), z


def ring_block(n, pushes):
    print(f"Part 1. {n} needles in a ring. The weaker the sideways push, the stronger the pull.\n")
    print("   push h   the whole leans   two opposite needles agree")
    lean, agree = [], []
    for h in pushes:
        _, v, z = lowest_even_state(n, h)
        p = v ** 2
        lean.append(float((p * z.mean(axis=1)).sum()))
        c = float((p * z[:, 0] * z[:, n // 2]).sum())
        agree.append((1 + c) / 2)
        side = "not at all" if abs(lean[-1]) < 1e-12 else f"{lean[-1]:+.1e}"       # anything smaller is rounding
        print(f"   {h:5.2f}      {side:>10s}           {100 * agree[-1]:5.1f} %")
    return np.array(lean), np.array(agree)


def clock_block(steps):
    """|whole> = sum_t |t>|pointer turned t times>; step both and compare with itself."""
    turn = 2 * np.pi / steps
    rot = np.array([[np.cos(turn / 1), -np.sin(turn / 1)], [np.sin(turn / 1), np.cos(turn / 1)]])
    pointer = [np.linalg.matrix_power(rot, t) @ np.array([1.0, 0.0]) for t in range(steps)]
    whole = np.array(pointer) / np.sqrt(steps)
    stepped = np.roll(whole @ rot.T, 1, axis=0)
    same = float((whole * stepped).sum())
    seen = [np.degrees(np.arctan2(p[1], p[0])) % 360 for p in pointer]
    print(f"\nPart 2. A whole with a clock of {steps} readings and a pointer inside it.")
    print(f"   step everything once: the whole matches what it was to {100 * same:.6f} %")
    print("   what the clock part finds the pointer doing:", ", ".join(f"{s:.0f}" for s in seen), "degrees")
    return same, np.array(seen)


def main(quick=False):
    print(toy_title(__file__) + "\n")
    n = 8 if quick else 12
    pushes = (3.0, 2.0, 1.5, 1.2, 1.0, 0.8, 0.6, 0.4, 0.2)
    lean, agree = ring_block(n, pushes)
    same, seen = clock_block(12)
    print(f"\nIn one line: the whole never leans (beyond rounding), its parts agree up to "
          f"{100 * agree.max():.0f} %, and a whole that never changes ({100 * same:.0f} % the same) holds a moving pointer.")
    fig, ax = plt.subplots(1, 2, figsize=(11, 5))
    x = np.arange(len(pushes))
    ax[0].plot(x, 100 * agree, "o-", color=BLUE)
    ax[0].plot(x, 50 + 50 * lean, "s-", color=ORANGE)
    ax[0].text(len(x) - 1.1, 80, "two parts agree", ha="right", color=INK)
    ax[0].text(len(x) - 1.1, 52.5, "the whole: no side taken", ha="right", color=INK)
    ax[0].set_xticks([0, len(x) - 1], ["weak pull", "strong pull"])
    ax[0].set_ylim(45, 103)
    ax[0].set_ylabel("same way up, %")
    ax[0].set_title("Asked from inside, there is a side")
    faint_grid(ax[0])
    t = np.arange(len(seen))
    ax[1].plot(t, seen, "o-", color=BLUE)
    ax[1].axhline(0, color=ORANGE)
    ax[1].text(len(t) - 1, 12, "change in the whole: none", ha="right", color=INK)
    ax[1].set_xlabel("what the clock inside reads")
    ax[1].set_ylabel("where the pointer is, degrees")
    ax[1].set_title("Time, seen only from inside")
    faint_grid(ax[1])
    ax[1].spines["left"].set_color(SOFT)
    finish(fig, __file__, "The whole never took a side and never moved. Its parts found both.")


if __name__ == "__main__":
    main(quick=quick_flag())
