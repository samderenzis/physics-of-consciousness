"""Level 2 - The budding world: glue tiny squares at random and small worlds bud off on thin necks.
Status: [Proposed here] Random surfaces and their necks are established mathematics; the tunnel reading is this study's play.

A surface is glued from squares, every gluing equally likely (Schaeffer's tree method).
Such surfaces are known to be full of small worlds joined to the big one by thin necks
(Jain and Mathur 1992). A person stands at a random corner. Rings are drawn at equal
distance from them, on the side that leads to the bulk of the surface. If a later ring
is shorter than an earlier one, there is a neck on the way out.
Put in: the ring lengths are read as a round space, so the light is round by assumption.
Dull versions: a flat sheet of the same squares, and a flat sheet of random triangles.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.spatial import Delaunay  # noqa: E402
from scipy.sparse import coo_matrix, csr_matrix  # noqa: E402
from scipy.sparse.csgraph import dijkstra  # noqa: E402
from _common import np, plt, quick_flag, rng  # noqa: E402
from _view import say, sky, strip, throat_film, verdict  # noqa: E402
from _weird import AQUA, BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402


def random_surface(faces, g):
    """Corners and edges of a surface glued at random from squares, by Schaeffer's method.

    A random tree is walked round once. Each step along a new branch changes a height by
    -1, 0 or 1. Every corner of the walk is then joined to the next corner one lower.
    """
    ups = np.zeros(2 * faces + 1, int)
    ups[g.permutation(2 * faces + 1)[:faces]] = 1
    steps = 2 * ups - 1                              # one more down than up: the cycle lemma
    walk = np.cumsum(steps)
    k = int(np.argmin(walk)) + 1
    steps = np.roll(steps, -k)[:-1]                  # now a tree walk that never dips below zero
    label, node, stack, corner = [0], 0, [0], [0]
    for s in steps:
        if s > 0:
            label.append(label[node] + int(g.integers(-1, 2)))
            node = len(label) - 1
            stack.append(node)
        else:
            stack.pop()
            node = stack[-1]
        corner.append(node)
    corner = np.array(corner[:-1])
    lab = np.array(label)
    low, root = lab.min(), len(lab)
    a, b, last = [], [], {}
    m = len(corner)
    for i in range(2 * m - 1, -1, -1):               # twice round, backwards, so "next" wraps
        v = corner[i % m]
        if i < m:
            a.append(v)
            b.append(root if lab[v] == low else corner[last[lab[v] - 1] % m])
        last[lab[v]] = i
    return len(lab) + 1, np.array(a), np.array(b)


def flat_squares(n):
    i = np.arange(n * n).reshape(n, n)
    return n * n, np.r_[i[:, :-1].ravel(), i[:-1].ravel()], np.r_[i[:, 1:].ravel(), i[1:].ravel()]


def flat_triangles(n, g):
    t = Delaunay(g.random((n, 2))).simplices
    e = np.unique(np.sort(np.r_[t[:, :2], t[:, 1:], t[:, ::2]], 1), axis=0)
    return n, e[:, 0], e[:, 1]


def graph(surface):
    n, a, b = surface
    m = coo_matrix((np.ones(2 * len(a)), (np.r_[a, b], np.r_[b, a])), shape=(n, n)).tocsr()
    m.data[:] = 1
    return m


def rings(G, start):
    """Length of each ring round start that faces the bulk, out to where half the surface is behind it."""
    n = G.shape[0]
    d = dijkstra(G, unweighted=True, indices=start).astype(int)
    order = np.argsort(d, kind="stable")[::-1]
    boss = np.arange(n)
    size = np.ones(n, int)

    def find(i):
        while boss[i] != i:
            boss[i] = boss[boss[i]]
            i = boss[i]
        return i

    ptr, idx = G.indptr, G.indices
    big, out, k = order[0], [], 0
    for r in range(d.max(), 0, -1):                  # add corners from far to near
        layer = []
        while k < n and d[order[k]] == r:
            v = order[k]
            layer.append(v)
            for u in idx[ptr[v]:ptr[v + 1]]:
                if d[u] >= r:
                    x, y = find(v), find(u)
                    if x != y:
                        x, y = (x, y) if size[x] >= size[y] else (y, x)
                        boss[y] = x
                        size[x] += size[y]
            k += 1
        for v in layer:                              # the bulk is the biggest far-off piece
            if size[find(v)] > size[find(big)]:
                big = find(v)
        top = find(big)
        out.append((r, sum(find(v) == top for v in layer), size[top]))
    out = out[::-1]
    return np.array([(r, c) for r, c, s in out if s >= n / 2], float)


def film_for(R, S):
    return throat_film(R[:, 0], R[:, 1] / (2 * np.pi), R[0, 0], R[-1, 0], S)[0]


def size_only(R, frames=40):
    """The light radius along the walk, without drawing it. Same rule as the film."""
    s = np.linspace(R[0, 0], R[-1, 0], frames)
    here = np.interp(s, R[:, 0], R[:, 1])
    return np.array([np.degrees(np.arcsin(min(1, min(r, R[R[:, 0] >= a, 1].min()) / r))) for a, r in zip(s, here)])


def crowd(G, people, g, S):
    """Many people at random corners. Who has a tunnel on the way out?"""
    got = {"none": 0, "tunnel": 0, "grows": 0, "neck": [], "best": None, "far": []}
    for start in g.choice(G.shape[0], people, replace=False):
        R = rings(G, int(start))
        if len(R) < 3:
            got["none"] += 1
            continue
        a = size_only(R)
        got["neck"].append(np.sin(np.radians(a.min())))
        if a.min() > 46:
            got["none"] += 1
            continue
        v = verdict(film_for(R, S), S)
        got["tunnel"] += v["tunnel"]
        got["none"] += not v["tunnel"]
        got["grows"] += v["grows"]
        if v["tunnel"]:
            got["far"].append(R[int(np.argmin(R[:, 1] / np.maximum.accumulate(R[:, 1]))), 0])
        if v["tunnel"]:                              # the one to draw: a roomy bud first, then a growing light
            rank = (got["far"][-1] >= 5, v["grows"], v["run"])
            if got["best"] is None or rank > got["best"][0]:
                got["best"] = (rank, R, v, int(start))
    return got


def main(quick=False):
    S = sky(3.0)
    g = rng(502)
    faces, people = (6000, 30) if quick else (30000, 100)
    G = graph(random_surface(faces, g))
    print(f"a surface of {faces} squares glued at random: {G.shape[0]} corners")
    side = int(np.sqrt(G.shape[0]))
    worlds = [("glued at random", G), ("dull: flat squares", graph(flat_squares(side))),
              ("dull: flat random triangles", graph(flat_triangles(G.shape[0], g)))]
    res = {}
    print("from a random corner, on the way out to the bulk")
    for name, W in worlds:
        c = res[name] = crowd(W, people, g, S)
        print(f"  {name:30s} tunnel for {c['tunnel']:3d} of {people}, light grows for {c['grows']:3d}; "
              f"middle neck is {np.median(c['neck']):.2f} of the ring before it")
    c = res["glued at random"]
    share = c["tunnel"] / people
    print(f"  so {100 * (1 - share):.0f} % would report none. The narrowest place was typically {np.median(c['far']):.0f} steps out")
    each = [crowd(graph(random_surface(2000 if quick else 6000, g)), 20 if quick else 40, g, S) for _ in range(4 if quick else 12)]
    per = np.array([100 * e["tunnel"] / (20 if quick else 40) for e in each])
    print(f"  {len(per)} other worlds glued the same way, {20 if quick else 40} people in each: tunnel for {per.mean():.0f} % on average, "
          f"{per.min():.0f} to {per.max():.0f} % from world to world; grows for {sum(e['grows'] for e in each)} people in all")

    _, R, v, start = c["best"]
    fine = sky()
    film = film_for(R, fine)
    print(say("one person, picked to draw", verdict(film, fine)))

    # chance of wandering back once through: the way back is a thin neck, the way on is the whole world
    d = dijkstra(G, unweighted=True, indices=start).astype(int)
    neck = int(R[int(np.argmin(R[:, 1] / np.maximum.accumulate(R[:, 1]))), 0])
    P = csr_matrix(G)
    w = np.flatnonzero(d == neck + 1)
    walkers = g.choice(w, 400)
    home = np.zeros(400, bool)
    for _ in range(2000):
        lo, hi = P.indptr[walkers], P.indptr[walkers + 1]
        walkers = P.indices[lo + (g.random(400) * (hi - lo)).astype(int)]
        home |= d[walkers] < max(2, neck // 2)
    print(f"400 aimless walkers set down one step past that neck (at {neck} steps): {100 * home.mean():.0f} % ever get "
          f"back inside in 2,000 steps")

    fig = plt.figure(figsize=(11, 10))
    gs = fig.add_gridspec(3, 4, height_ratios=[1.35, 1, 1])
    ax = fig.add_subplot(gs[0, :])
    ax.fill_between(R[:, 0], -R[:, 1] / 2, R[:, 1] / 2, color=AQUA, alpha=0.5, lw=0)
    ax.axvline(neck, color=SOFT, lw=1, ls="--")
    ax.text(neck, ax.get_ylim()[1] * 0.92, " the neck", color=SOFT)
    ax.set(xlabel="steps from the person", ylabel="length of the ring", title="One person's way out: a bud, a thin neck, then the big world")
    ks = np.linspace(0, 39, 40)[v["ok"]].astype(int)
    picks = [ks[0], ks[len(ks) // 2], ks[-1], min(39, ks[-1] + 1)]
    strip([fig.add_subplot(gs[1, c_]) for c_ in range(4)], film, fine, picks, ["first", "later", "near the neck", "at the neck"])
    ax = fig.add_subplot(gs[2, :])
    for (name, _), col in zip(worlds, (ORANGE, BLUE, AQUA)):
        ax.hist(res[name]["neck"], bins=np.linspace(0, 1.0001, 26), histtype="step", lw=2.5, color=col, label=name)
    ax.set(xlabel="narrowest ring on the way out, as a share of the widest before it", ylabel="people",
           title="Flat worlds have no necks. Randomly glued ones mostly do.")
    ax.legend(loc="upper left")
    faint_grid(ax)
    finish(fig, __file__, "Glue squares at random and small worlds bud off on thin necks. The neck is the tunnel.", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
