"""Level 4 - The last road: links live only while they are used, and when upkeep runs short one road is left.
Status: [Proposed here] The rule is a published model of slime-mould networks; space as such a network is this study's play.

Space is a web of 2,500 points scattered in a block, each tied to its neighbours. Something
flows from the sliver (a small ball at one end) to the whole (the entire far face).
Each link follows the slime-mould rule of Tero, Kobayashi and Nakagaki (2007): it grows with
what it carries and fades otherwise, dD/dt = |Q| - D. A link is drawn as a pipe whose
area goes with the root of its strength (steady flow in a pipe). At the start the pipes
fill the block. That sets the pipe size, so it is not free.
Where no pipe is left there is no space, and no light gets through.
Dull version: links are cut blindly until just as few are left.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.sparse import coo_matrix  # noqa: E402
from scipy.sparse.csgraph import connected_components, dijkstra  # noqa: E402
from scipy.sparse.linalg import splu  # noqa: E402
from scipy.spatial import cKDTree  # noqa: E402
from _common import np, plt, quick_flag, rng  # noqa: E402
from _view import march, say, sky, strip, verdict  # noqa: E402
from _weird import BLUE, ORANGE, blank, finish  # noqa: E402

BOX = np.array([36.0, 24.0, 24.0])
SLIVER = np.array([4.0, 12.0, 12.0])


def web(n, g):
    """Scattered points tied to their neighbours."""
    x = g.random((n, 3)) * BOX
    near = (np.prod(BOX) / n) ** (1 / 3)
    e = cKDTree(x).query_pairs(1.7 * near, output_type="ndarray")
    return x, e, np.linalg.norm(x[e[:, 0]] - x[e[:, 1]], axis=1), near


def live(x, e, long_, near, steps, dt=0.2):
    """Let the web adapt. Returns the strengths at chosen moments."""
    n = len(x)
    give = np.linalg.norm(x - SLIVER, axis=1) < 1.6 * near
    take = x[:, 0] > BOX[0] - near
    push = np.where(give, 1.0 / give.sum(), 0.0)
    D, out = np.ones(len(e)), []
    free = np.flatnonzero(~take)
    spot = -np.ones(n, int)
    spot[free] = np.arange(len(free))
    for k in range(steps + 1):
        if k in (0, steps // 8, steps // 3, steps):
            out.append(D.copy())
        c = (D + 1e-9) / long_
        i = np.r_[e[:, 0], e[:, 1], np.arange(n)]
        j = np.r_[e[:, 1], e[:, 0], np.arange(n)]
        dia = np.bincount(e[:, 0], c, n) + np.bincount(e[:, 1], c, n)
        L = coo_matrix((np.r_[-c, -c, dia], (i, j)), shape=(n, n)).tocsr()[free][:, free]
        h = np.zeros(n)
        h[free] = splu(L.tocsc()).solve(push[free])
        Q = np.abs(c * (h[e[:, 0]] - h[e[:, 1]]))
        D = D + dt * (Q / Q.max() - D)               # strengths measured against the busiest link
    return out


def block_out(x, e, D, near, fine=2):
    """1 where there is no pipe, 0 inside one."""
    shape = (BOX * fine).astype(int)
    solid = np.ones(shape)
    r = 0.62 * near * np.sqrt(np.sqrt(np.clip(D / D.max(), 0, 1)))
    grid = [np.arange(s) for s in shape]
    for (a, b), rad in zip(e[r > 0.25 * near], r[r > 0.25 * near]):
        p, q = x[a] * fine, x[b] * fine
        m = max(2, int(np.linalg.norm(q - p) / 0.8))
        for t in np.linspace(0, 1, m):
            c = p + t * (q - p)
            lo = np.maximum(0, np.floor(c - rad * fine)).astype(int)
            hi = np.minimum(shape, np.ceil(c + rad * fine) + 1).astype(int)
            if np.any(hi <= lo):
                continue
            X, Y, Z = np.ix_(*(grid[k][lo[k]:hi[k]] - c[k] for k in range(3)))
            solid[lo[0]:hi[0], lo[1]:hi[1], lo[2]:hi[2]][X ** 2 + Y ** 2 + Z ** 2 <= (rad * fine) ** 2] = 0
    return solid


def road(x, e, D, long_, near):
    """The strongest way from the sliver to the far face, as a line of points."""
    n = len(x)
    cost = long_ / np.maximum(D, 1e-12)
    G = coo_matrix((np.r_[cost, cost], (np.r_[e[:, 0], e[:, 1]], np.r_[e[:, 1], e[:, 0]])), shape=(n, n)).tocsr()
    a = int(np.argmin(np.linalg.norm(x - SLIVER, axis=1)))
    d, pre = dijkstra(G, indices=a, return_predecessors=True)
    far = np.flatnonzero(x[:, 0] > BOX[0] - near)
    k = int(far[np.argmin(d[far])])
    way = [k]
    while way[-1] != a and pre[way[-1]] >= 0:
        way.append(pre[way[-1]])
    return x[way[::-1]]


def travel(solid, way, S, frames=40, fine=2):
    """Walk the road and look toward the far face at every step."""
    seg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(way, axis=0), axis=1))]
    s = np.linspace(0, seg[-1], frames)
    P = np.stack([np.interp(s, seg, way[:, k]) for k in range(3)], 1)
    film = []
    for p in P:
        goal = np.array([1.0, 0, 0])
        img = march(12.0 * solid, p * fine, goal, S, step=0.5, reach=BOX[0] * fine * 1.6,
                    end=lambda q: (q[:, 0] > solid.shape[0] - 1.5).astype(float))
        film.append(img + 0.02 * S["ok"])
    return np.array(film)


def main(quick=False):
    S = sky(3.0)
    fine = sky(1.5)
    g = rng(504)
    n = 900 if quick else 2500
    steps = 60 if quick else 120
    x, e, long_, near = web(n, g)
    D = live(x, e, long_, near, steps)
    left = [int(np.sum(d > 0.05 * d.max())) for d in D]
    print(f"{n} points, {len(e)} links. Links still alive as upkeep runs short: {', '.join(map(str, left))}")
    way = road(x, e, D[-1], long_, near)
    straight = np.linalg.norm(way[-1] - way[0]) / np.linalg.norm(np.diff(way, axis=0), axis=1).sum()
    print(f"  the last road has {len(way) - 1} links and is {100 / straight - 100:.0f} % longer than a straight line")
    rows = {}
    for tag, d in zip(("at the start", "early", "later", "at the end"), D):
        rows[tag] = verdict(travel(block_out(x, e, d, near), way, S), S)
        print(say(f"the same walk {tag}", rows[tag]))
    film = travel(block_out(x, e, D[-1], near), way, fine)

    keepers = g.choice(len(e), left[-1], replace=False)
    dull = np.zeros(len(e))
    dull[keepers] = 1
    A = coo_matrix((np.ones(len(keepers)), (e[keepers, 0], e[keepers, 1])), shape=(n, n))
    lab = connected_components(A, directed=False)[1]
    a = int(np.argmin(np.linalg.norm(x - SLIVER, axis=1)))
    through = np.any(x[lab == lab[a], 0] > BOX[0] - near)
    print(f"  dull: {len(keepers)} links kept blindly; is there still any way through? {'yes' if through else 'no'}")
    print(say("dull: links cut blindly", verdict(travel(block_out(x, e, dull, near), way, S), S)))

    tries = 4 if quick else 16
    hits = grow = 0
    for _ in range(tries):
        m = int(g.integers(600, 1500))
        y, f, lo, nr = web(m, g)
        d = live(y, f, lo, nr, int(g.integers(20, 120)))[-1]
        v = verdict(travel(block_out(y, f, d, nr), road(y, f, d, lo, nr), S), S)
        hits, grow = hits + v["tunnel"], grow + v["grows"]
    print(f"other webs and stopping times by dice: {hits} of {tries} make a tunnel, {grow} grow")

    fig = plt.figure(figsize=(11, 9.4))
    gs = fig.add_gridspec(2, 4, height_ratios=[1, 1])
    for c, (d, name) in enumerate(zip(D, ("full of links", "a few minutes in", "later", "the last roads"))):
        ax = fig.add_subplot(gs[0, c])
        k = np.argsort(d, kind="stable")
        k = k[d[k] > 0.05 * d.max()]
        if len(k) > 2500:
            k = g.choice(k, 2500, replace=False)
        for i in k:
            a_, b_ = x[e[i]]
            s = d[i] / d.max()
            ax.plot([a_[1], b_[1]], [a_[0], b_[0]], color=ORANGE if s > 0.5 and c else BLUE,
                    lw=0.4 + 3 * s if c else 0.4, alpha=0.35 + 0.6 * s if c else 0.25, solid_capstyle="round")
        ax.set(xlim=(0, BOX[1]), ylim=(0, BOX[0]), aspect="equal", title=name.replace("a few minutes in", "early"))
        blank(ax)
    v = verdict(film, fine)
    early = travel(block_out(x, e, D[1], near), way, fine)
    lit = np.argsort(-early[:30].sum((1, 2)), kind="stable")[:3]
    axs = [fig.add_subplot(gs[1, c]) for c in range(4)]
    strip(axs[:3], early, fine, np.sort(lit), ["early: a glint", "early", "early"])
    strip(axs[3:], film, fine, [20], ["the last roads: dark"])
    print(say("the last road, finer picture", v))
    finish(fig, __file__, "Keep only the links that are used and space shrinks to a few crooked roads. Their bends hide the light.", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
