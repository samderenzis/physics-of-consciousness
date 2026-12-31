"""Level 3 - A point of no return with no wall anywhere, and the cord that beats it.
Status: [Speculative] as a picture of the border some near-death reports describe; the
mathematics of wandering in curved space is textbook.

People who come back often say there was a border. Suppose it is not a wall but a shape. In flat
space a wanderer always comes home in the end. In space curved like a saddle everywhere, there is
so much more room further out that most who go far never find the way back, though nothing stops
them. Seen from outside the whole of that space fits in a disc, and its rim is never reached.

The toy then ties a cord to the wanderer, a steady pull towards home, and asks how strong
it has to be. Distances are in units of the curvature of the space.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.integrate import quad  # noqa: E402

from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, blank, faint_grid, finish  # noqa: E402

HOME = 1.0


def return_chance(depth, cord):
    """Exact chance of coming home from `depth` with a pull `cord` towards home."""
    if cord >= 0.5:
        return 1.0

    def weight(r):
        return 2 * np.exp((2 * cord - 1) * r) / (1 - np.exp(-2 * r))
    return quad(weight, depth, np.inf)[0] / quad(weight, HOME, np.inf)[0]


def wander(depth, cord, walkers, moments, generator, step=0.005, keep=0):
    """Random walks in the disc picture. Returns who came home, and some paths."""
    radius = np.tanh(depth / 2)
    a = generator.uniform(0, 2 * np.pi, walkers)
    z = radius * np.exp(1j * a)
    home = np.zeros(walkers, bool)
    paths = [z[:keep].copy()]
    edge = np.tanh(HOME / 2)
    for _ in range(moments):
        scale = (1 - np.abs(z) ** 2) / 2
        push = (generator.normal(size=walkers) + 1j * generator.normal(size=walkers)) * np.sqrt(step)
        move = scale * (push - cord * step * z / np.maximum(np.abs(z), 1e-9))
        z = np.where(home, z, z + move)
        far = np.abs(z)
        z = np.where(far > 1 - 1e-9, z / far * (1 - 1e-9), z)
        home |= np.abs(z) < edge
        if keep:
            paths.append(z[:keep].copy())
    return home, np.array(paths)


def main(quick=False):
    g = rng(9203)
    walkers = 800 if quick else 4000
    moments = 3000 if quick else 9000
    print("Chance of coming home, starting this far out\n")
    print("  depth   curved space (exact)   curved (walked)   flat space")
    for depth in (1.5, 2, 3, 4, 6):
        home, _ = wander(depth, 0.0, walkers, moments, g)
        print(f"  {depth:5.1f}   {return_chance(depth, 0):14.1%}   {home.mean():18.1%}         100 % in the end")
    cords = np.round(np.arange(0, 0.71, 0.05), 2)
    lines = {d: [return_chance(d, c) for c in cords] for d in (3, 6, 12)}
    print("\nWith a cord pulling home\n  pull    from 3 out   from 6 out   from 12 out")
    for i, c in enumerate(cords):
        print(f"  {c:.2f}   " + "".join(f"{lines[d][i]:10.1%}   " for d in lines))
    print("\n  the pull that matters is 0.50: exactly the outward drift that the extra room gives far from home")

    home, paths = wander(3, 0.0, 26, 2500, g, step=0.01, keep=26)
    fig = plt.figure(figsize=(7, 10))
    grid = fig.add_gridspec(2, 1, height_ratios=[1.6, 1])
    ax = fig.add_subplot(grid[0])
    ax.add_patch(plt.Circle((0, 0), 1, fc="#fafafa", ec=SOFT, lw=1.5))
    for k in np.argsort(home, kind="stable"):
        ax.plot(paths[:, k].real, paths[:, k].imag, lw=1.0, color=ORANGE if home[k] else BLUE,
                alpha=0.9 if home[k] else 0.55)
    ax.add_patch(plt.Circle((0, 0), np.tanh(HOME / 2), fc="white", ec=ORANGE, lw=2))
    ax.text(0, 0, "home", ha="center", va="center", fontsize=15)
    ax.set_xlim(-1.03, 1.03)
    ax.set_ylim(-1.03, 1.03)
    ax.set_aspect("equal")
    blank(ax)
    ax.set_title(f"26 wanderers with no cord: {int(home.sum())} came home (orange)")
    ax2 = fig.add_subplot(grid[1])
    faint_grid(ax2)
    for (d, line), colour in zip(lines.items(), ("#9dc8f7", "#519ced", "#1757ac")):
        ax2.plot(cords, [100 * v for v in line], "o-", color=colour, ms=6, label=f"from {d} out")
    ax2.axvline(0.5, color=SOFT, ls="--", lw=1.2)
    ax2.legend(loc="center left")
    ax2.set_ylim(-3, 108)
    ax2.set_xlabel("Strength of the cord pulling home")
    ax2.set_title("How many come home, %")
    finish(fig, __file__, "A point of no return with no wall: the space itself loses you, until the cord is strong enough")


if __name__ == "__main__":
    main(quick=quick_flag())
