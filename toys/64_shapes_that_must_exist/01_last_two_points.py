"""Level 1 - the last two points: why a mind closing down might become a tunnel.
Status: [Proposed here] (labels as in the README's label table).

You cannot comb a hairy ball flat: a smooth field of arrows on a closed surface must stand still
somewhere, and the still points, counted with sign, always add to two (Poincare and Hopf). Here a
field starts as pure confusion and is left to calm down. Still points meet and cancel in pairs, and
the last two cannot, because nothing is left to cancel them.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.spatial import ConvexHull  # noqa: E402

from _common import np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, ORANGE, clean  # noqa: E402


def ball(n):
    """Even points on a sphere, a pair of axes at each, the links and the triangles."""
    k = np.arange(n) + 0.5
    z, f = 1 - 2 * k / n, np.pi * (1 + 5**0.5) * k
    p = np.c_[np.sqrt(1 - z**2) * np.cos(f), np.sqrt(1 - z**2) * np.sin(f), z]
    a = np.cross(p, np.where(abs(p[:, 2:]) < 0.9, [[0, 0, 1.0]], [[1.0, 0, 0]]))
    a /= np.linalg.norm(a, axis=1, keepdims=True)
    b = np.cross(p, a)
    tri = ConvexHull(p).simplices
    flip = np.einsum("ij,ij->i", np.cross(p[tri[:, 1]] - p[tri[:, 0]], p[tri[:, 2]] - p[tri[:, 0]]), p[tri[:, 0]]) < 0
    tri[flip] = tri[flip][:, ::-1]
    e = np.unique(np.sort(np.vstack([tri[:, [0, 1]], tri[:, [1, 2]], tri[:, [2, 0]]]), axis=1), axis=0)
    return p, a, b, tri, e


def turn(p, a, b, i, j):
    """Angle to add when an arrow is carried from i to j along the shortest path."""
    d = p[j] - p[i]
    out = np.arctan2(np.einsum("ij,ij->i", d, b[i]), np.einsum("ij,ij->i", d, a[i]))
    back = np.arctan2(np.einsum("ij,ij->i", d, b[j]), np.einsum("ij,ij->i", d, a[j]))
    return back - out


def wrap(x):
    return (x + np.pi) % (2 * np.pi) - np.pi


def still_points(th, p, a, b, tri):
    """Signed still points: the turning of the field round each triangle, plus the turning of the ground."""
    s = g = 0
    for u, v in ((0, 1), (1, 2), (2, 0)):
        c = turn(p, a, b, tri[:, u], tri[:, v])
        s = s + wrap(th[tri[:, v]] - th[tri[:, u]] - c)
        g = g + c
    return np.rint((s + wrap(g)) / (2 * np.pi)).astype(int)


def calm(n, steps, seed):
    """Start from random arrows; each arrow turns towards its neighbours, with fading noise."""
    p, a, b, tri, e = ball(n)
    c = turn(p, a, b, e[:, 0], e[:, 1])
    r = rng(seed)
    th = r.uniform(-np.pi, np.pi, n)
    log = []
    marks = set(np.unique(np.geomspace(1, steps, 60).astype(int)))
    for k in range(1, steps + 1):
        d = np.sin(th[e[:, 1]] - th[e[:, 0]] - c)
        f = np.bincount(e[:, 0], d, n) - np.bincount(e[:, 1], d, n)
        th = th + 0.15 * f + 0.25 * np.exp(-6 * k / steps) * r.normal(size=n)
        if k in marks:
            q = still_points(th, p, a, b, tri)
            log.append((k, (q != 0).sum(), q.sum()))
    return p, a, b, tri, th, np.array(log)


def main(quick=False):
    print(toy_title(__file__), "\n")
    n, steps, runs = (600, 1500, 2) if quick else (2000, 12000, 6)
    ends, sums, logs, apart = [], [], [], []
    for s in range(runs):
        out = calm(n, steps, 911 + s)
        logs.append(out[5])
        ends.append(int(out[5][-1, 1]))
        sums.append((int(out[5][:, 2].min()), int(out[5][:, 2].max())))
        p, a, b, tri, th, log = out
        q = still_points(th, p, a, b, tri)
        c = p[tri[q != 0]].mean(1)
        c /= np.linalg.norm(c, axis=1, keepdims=True)
        if len(c) == 2:
            apart.append(np.degrees(np.arccos(np.clip(c[0] @ c[1], -1, 1))))
    print(f"  {runs} runs from pure confusion on {n} places")
    print(f"  still points at the start: {[int(x[0, 1]) for x in logs]}")
    print(f"  still points at the end:   {ends}")
    print(f"  their signed sum, at every moment of every run: from {min(x[0] for x in sums)} to {max(x[1] for x in sums)}")
    if apart:
        print(f"  the last two stop {min(apart):.0f} to {max(apart):.0f} degrees apart, held by the grid; on a smooth ball they would reach 180")
    print()
    if quick:
        return
    fig = plt.figure(figsize=(11.5, 4.5))
    ax = fig.add_subplot(1, 3, 1)
    for x in logs:
        ax.loglog(x[:, 0], x[:, 1], color=BLUE, lw=1.4, alpha=0.7)
    ax.axhline(2, color=ORANGE, lw=1.6)
    ax.text(1.2, 2.25, "two: cannot be undone", fontsize=9.5, color=INK)
    clean(ax, "time since the storm (log scale)", "still points left", "Confusion clears down to two")
    w = c[0]
    e1 = np.cross(w, [0.3, 0.5, 0.8])
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(w, e1)
    see = p @ w > 0.35
    x, y = p[see] @ e1, p[see] @ e2
    here = np.cos(th[see])[:, None] * a[see] + np.sin(th[see])[:, None] * b[see]
    near = np.hypot(x, y) < 0.35
    swirl = np.angle((((here @ e1) + 1j * (here @ e2)) * np.exp(-1j * np.arctan2(y, x)))[near].sum())
    for k, (goal, name) in enumerate(((np.pi / 2, "one of the two, as a whirl"), (0.0, "every arrow turned alike: a tunnel"))):
        ax = fig.add_subplot(1, 3, 2 + k)
        g = th[see] + goal - swirl
        v = np.cos(g)[:, None] * a[see] + np.sin(g)[:, None] * b[see]
        ax.quiver(x, y, v @ e1, v @ e2, color=BLUE, scale=24, width=0.0045)
        ax.plot(0, 0, "o", ms=11, mfc="none", mec=ORANGE, mew=2.4)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title(name, fontsize=10.5, color=INK)
    fig.suptitle("A calming field on a closed surface always ends with exactly two still points", fontsize=12)
    savefig(fig, __file__)



if __name__ == "__main__":
    main(quick=quick_flag())
