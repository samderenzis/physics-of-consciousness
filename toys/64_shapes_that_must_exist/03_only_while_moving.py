"""Level 3 - order that exists only while it moves.
Status: [Proposed here] (labels as in the README's label table).

On a flat sheet, things that only nudge their neighbours cannot all agree once there are enough of
them: small errors pile up (Mermin and Wagner 1966). Let the same things move along the way they
point, as birds do, and a flat flock of any size holds together (Toner and Tu 1995). The cortex is a
flat sheet. Same rule, same noise here; only the moving is switched on or off.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.spatial import cKDTree  # noqa: E402

from _common import np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, ORANGE, clean  # noqa: E402


def agree(n, speed, noise, steps, seed, density=3.0):
    """Final agreement (0 to 1) of n units that each copy the average heading of those nearby."""
    r = rng(seed)
    size = np.sqrt(n / density)
    x, th = r.uniform(0, size, (n, 2)), r.normal(0, 0.3, n)
    got, pairs = [], None
    for k in range(steps):
        if pairs is None or speed > 0:
            pairs = cKDTree(x, boxsize=size).query_pairs(1.0, output_type="ndarray")
        z = np.exp(1j * th)
        i, j = pairs.T
        s = z + (np.bincount(i, z[j].real, n) + np.bincount(j, z[i].real, n)) + 1j * (np.bincount(i, z[j].imag, n) + np.bincount(j, z[i].imag, n))
        th = np.angle(s) + noise * r.uniform(-np.pi, np.pi, n)
        x = (x + speed * np.c_[np.cos(th), np.sin(th)]) % size
        if k > steps // 2:
            got.append(abs(np.exp(1j * th).mean()))
    return np.mean(got), x, th, size


def main(quick=False):
    print(toy_title(__file__), "\n")
    sizes = (128, 512) if quick else (128, 512, 2048, 8192)
    steps, noise, tries = (300, 0.45, 1) if quick else (2000, 0.45, 3)
    table, last = {0.0: [], 1.0: []}, {}
    for v in table:
        for n in sizes:
            runs = [agree(n, v, noise, max(200, int(steps * min(1, 2048 / n))) if n > 2048 else steps, 931 + q) for q in range(tries)]
            table[v].append(np.mean([q[0] for q in runs]))
            last[v] = runs[0]
    print("  units      standing still   moving")
    for k, n in enumerate(sizes):
        print(f"  {n:6d}        {table[0.0][k]:.2f}          {table[1.0][k]:.2f}")
    lost = [1 - table[v][-1] / table[v][0] for v in (0.0, 1.0)]
    print(f"\n  Same rule, same noise. From the smallest sheet to the largest, the still one loses {lost[0]:.0%} of its agreement, the moving one {lost[1]:.0%}.")
    print("  The noise was picked where the gap is easy to see. With half as much noise the two hardly differ at these sizes.\n")
    if quick:
        return
    fig, ax = plt.subplots(1, 3, figsize=(12, 4.3), gridspec_kw={"width_ratios": [1.2, 1, 1]})
    for v, col, name in ((1.0, BLUE, "moving"), (0.0, ORANGE, "standing still")):
        ax[0].semilogx(sizes, table[v], "o-", color=col, lw=2.4, ms=7, mec="white")
        ax[0].text(sizes[-1], table[v][-1] + 0.05, name, ha="right", fontsize=9.5, color=INK)
    ax[0].set_ylim(0, 1)
    clean(ax[0], "how many units (log scale)", "agreement", "Size hurts the still one far more")
    for q, v, name in ((ax[1], 0.0, "standing still: patches"), (ax[2], 1.0, "moving: one direction")):
        m, x, th, size = last[v]
        half = (x < size * 0.7).all(1)
        q.quiver(*x[half].T, np.cos(th[half]), np.sin(th[half]), th[half], cmap="twilight", scale=60, width=0.003)
        q.set_aspect("equal")
        q.set_xticks([])
        q.set_yticks([])
        q.set_title(f"{name} ({m:.2f})", fontsize=10.5, color=INK)
    fig.suptitle("A flat sheet agrees with itself better while its contents keep moving", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
