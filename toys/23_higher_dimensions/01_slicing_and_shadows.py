"""Level 1 - downward by slicing and by shadow: what a lower space sees of a higher object.
Status: [Established] (labels as in the README's label table).

Two ways a higher-dimensional thing can show up in a lower space, the
Flatland picture made numerical.

Slicing. A 4-ball of radius R drifting through our 3-space at speed v is
seen as a 3-ball whose radius sqrt(R^2 - w(t)^2) grows from nothing and
shrinks to nothing. One step down (2-space sliced by a line) the toy shows a
second effect: a single connected horseshoe meets the line in two separate
pieces. Nothing inside the line joins them, so to anyone living in the line
they are two objects with no path between them, although in the higher
space they are one.

Shadows. Projecting a 3-D voxel object onto a 2-D screen (each pixel lit if
any voxel in its column is filled) keeps the outline and loses the depth.
The toy counts how many 3-D objects share the shadow of a random one, and
the fraction of the object's information the shadow keeps.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402


def slice_radius(R, w):
    w = np.asarray(w, float)
    return np.where(np.abs(w) < R, np.sqrt(np.clip(R**2 - w**2, 0, None)), 0.0)


def horseshoe(n=200):
    """Boolean 2-D grid with a U shape (one connected component)."""
    y, x = np.mgrid[0:n, 0:n] / n
    r = np.hypot(x - 0.5, y - 0.35)
    ring = (r > 0.2) & (r < 0.3)
    bottom = ring & (y <= 0.35)
    arms = ((np.abs(x - 0.25) < 0.05) | (np.abs(x - 0.75) < 0.05)) & (y > 0.35) & (y < 0.85)
    return bottom | arms


def components_1d(row):
    """Number of runs of True in a 1-D boolean array."""
    row = np.asarray(row, bool)
    return int(np.sum(row[1:] & ~row[:-1]) + row[0])


def components_2d(mask):
    """Connected components (4-neighbour) by flood fill."""
    mask = mask.copy()
    n = 0
    H, W = mask.shape
    for i in range(H):
        for j in range(W):
            if mask[i, j]:
                n += 1
                stack = [(i, j)]
                mask[i, j] = False
                while stack:
                    a, b = stack.pop()
                    for da, db in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        u, v = a + da, b + db
                        if 0 <= u < H and 0 <= v < W and mask[u, v]:
                            mask[u, v] = False
                            stack.append((u, v))
    return n


def shadow_information(N=16, density=0.15, seed=2301):
    """Bits in a random N^3 voxel object and bits its OR-shadow keeps."""
    g = rng(seed)
    obj = g.random((N, N, N)) < density
    shadow = obj.any(axis=2)
    lit = int(shadow.sum())
    # every lit column could be any of the 2^N - 1 non-empty columns
    preimage_bits = lit * np.log2(2.0**N - 1)
    # information in the object: N^3 voxels with entropy H(p) each
    p = density
    h = -(p * np.log2(p) + (1 - p) * np.log2(1 - p))
    obj_bits = N**3 * h
    # information the shadow carries: N^2 pixels with P(lit) = 1-(1-p)^N
    q = 1 - (1 - p) ** N
    hq = -(q * np.log2(q) + (1 - q) * np.log2(1 - q)) if 0 < q < 1 else 0.0
    shadow_bits = N**2 * hq
    return obj_bits, shadow_bits, preimage_bits, lit


def main(quick=False):
    R, v = 1.0, 0.5
    ts = np.linspace(-3, 3, 13)
    radii = slice_radius(R, v * ts)
    print("A 4-ball of radius 1 crossing our space at speed 0.5: radius of what we see")
    print("  t:      " + " ".join(f"{t:5.1f}" for t in ts))
    print("  radius: " + " ".join(f"{r:5.2f}" for r in radii))

    n = 120 if quick else 200
    U = horseshoe(n)
    print(f"\nHorseshoe in 2-D: {components_2d(U)} connected piece")
    for frac in (0.2, 0.5, 0.7):
        row = U[int(frac * n)]
        print(f"  line at height {frac:.1f}: {components_1d(row)} separate piece(s)")

    N = 10 if quick else 16
    ob, sb, pre, lit = shadow_information(N=N)
    print(f"\nRandom {N}^3 object (15 % filled): {ob:.0f} bits; its shadow carries at most {sb:.0f} bits "
          f"({100 * sb / ob:.1f} %)")
    print(f"  objects sharing this one shadow: 2^{pre:.0f}")

    fig, ax = plt.subplots(1, 3, figsize=(11, 3.4))
    tt = np.linspace(-3, 3, 400)
    ax[0].plot(tt, slice_radius(R, v * tt))
    ax[0].set(xlabel="time", ylabel="radius seen in 3-D", title="4-ball crossing 3-space")
    ax[1].imshow(U, origin="lower", cmap="Greys")
    for frac in (0.2, 0.5, 0.7):
        ax[1].axhline(frac * n, color="tab:red", lw=0.8)
    ax[1].set(title="one shape, two pieces on a line", xticks=[], yticks=[])
    ax[2].bar(["object", "shadow"], [ob, sb], color=["tab:blue", "tab:orange"])
    ax[2].set(ylabel="bits", title="a shadow keeps little")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
