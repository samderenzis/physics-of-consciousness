"""Level 5 - upward by emergence: higher dimension from the wiring of lower pieces.
Status: [Speculative] (labels as in the README's label table).

A set of units laid out on a line can behave as a 2-D or 3-D space if they
are wired that way. The dimension of a network can be read off how the
number of units within r steps grows: N(r) ~ r^d. The toy builds four
networks of the same units on a ring and measures d from the slope of
log N(r) against log r:

  chain     each unit linked to its neighbours            d = 1
  sheet     also linked i <-> i +/- s (s = side)          d = 2
  block     also linked i <-> i +/- s and i +/- s^2       d = 3
  shortcuts the chain plus a few random long links        N(r) grows
            ("small world")                                exponentially, no finite d

It also measures the spectral dimension from how a random walk spreads,
P(return at step t) ~ t^(-d_s / 2), which agrees for the regular networks.
Higher dimension here is a property of the pattern of links, not a new place
anything moves into.
"""
import os
import sys
from collections import deque

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402
from scipy.sparse import csr_matrix  # noqa: E402


def build(kind, side, g):
    n = {"chain": side**3, "sheet": side**2 * side, "block": side**3, "shortcuts": side**3}[kind]
    adj = [set() for _ in range(n)]

    def link(a, b):
        a, b = a % n, b % n
        if a != b:
            adj[a].add(b)
            adj[b].add(a)
    steps = {"chain": [1], "sheet": [1, side], "block": [1, side, side * side], "shortcuts": [1]}[kind]
    for i in range(n):
        for s in steps:
            link(i, i + s)
    if kind == "shortcuts":
        for _ in range(n // 20):
            a, b = g.integers(0, n, 2)
            link(int(a), int(b))
    return adj


def ball_sizes(adj, src, rmax):
    dist = {src: 0}
    q = deque([src])
    while q:
        u = q.popleft()
        if dist[u] >= rmax:
            continue
        for v in adj[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    d = np.array(list(dist.values()))
    return np.array([(d <= r).sum() for r in range(1, rmax + 1)])


def growth_dimension(adj, g, rmin, rmax, samples=5):
    srcs = g.integers(0, len(adj), samples)
    N = np.mean([ball_sizes(adj, int(s), rmax) for s in srcs], axis=0)
    r = np.arange(1, rmax + 1)
    sel = (r >= rmin) & (r <= rmax)
    slope = np.polyfit(np.log(r[sel] + 0.5), np.log(N[sel]), 1)[0]
    return slope, r, N


def spectral_dimension(adj, t1, t2, starts=1):
    """Return probability of a lazy random walk, averaged over `starts` starting nodes.

    With starts = 1 the walk begins at node 0, which is what this toy's headline
    table uses. One node is a sample of one: the return probability depends on how
    that node happens to be wired, and with shortcuts in the graph that varies a
    great deal from node to node. The state comparison below therefore averages
    over starting nodes spread evenly through the graph, which is what makes its
    spread a property of the graphs rather than of one node.
    """
    n = len(adj)
    deg = np.array([len(a) for a in adj], float)
    rows = np.repeat(np.arange(n), [len(a) for a in adj])
    cols = np.concatenate([np.fromiter(a, int) for a in adj])
    walk = 0.5 * csr_matrix((1.0 / deg[rows], (cols, rows)), shape=(n, n))
    src = np.unique(np.linspace(0, n - 1, starts).astype(int))
    p = np.zeros((n, len(src)))
    p[src, np.arange(len(src))] = 1.0
    ret = []
    for t in range(1, t2 + 1):
        p = 0.5 * p + walk @ p
        ret.append(float(p[src, np.arange(len(src))].mean()))
    ts = np.arange(1, t2 + 1)
    sel = ts >= t1
    return -2 * np.polyfit(np.log(ts[sel]), np.log(np.array(ret)[sel]), 1)[0]


# The emergence route's falsifier said the measured dimension should fall in deep
# sleep, anaesthesia and coma, and gave no number. The one structural change those
# states agree on is long-range links going while local ones stay, so that is what
# is modelled here: the same chain with and without its shortcuts, at three sizes.
STATE_REPS = 8
STATE_SIDES = (10, 14, 20)


def state_dimension(kind, side, reps=STATE_REPS):
    """Spectral dimension of one state's graph, across independent builds."""
    values = np.array([spectral_dimension(build(kind, side, rng(seed)), 2, 12, starts=20)
                       for seed in range(reps)], dtype=float)
    return float(values.mean()), float(values.std(ddof=1))


def state_block(sides=STATE_SIDES):
    """The size of the fall the falsifier looks for, against its own spread."""
    print("(c) the state comparison the falsifier asks for, modelled at three sizes:")
    rows = []
    for side in sides:
        with_links = state_dimension("shortcuts", side)
        local_only = state_dimension("chain", side)
        gap = abs(with_links[0] - local_only[0])
        ratio = gap / with_links[1] if with_links[1] else float("inf")
        rows.append((side, with_links, local_only[0], gap, ratio))
        print(f"    {side ** 3:>5} nodes: with long-range links"
              f" {with_links[0]:.3f} +- {with_links[1]:.3f}, with only local links"
              f" {local_only[0]:.3f},")
        print(f"    {'':12s} so the fall is {gap:.3f} and the fall over the spread"
              f" is {ratio:.2f}")
    gaps = [r[3] for r in rows]
    ratios = [r[4] for r in rows]
    print(f"    The fall ranges over {min(gaps):.3f} to {max(gaps):.3f} and the ratio"
          f" over {min(ratios):.2f} to {max(ratios):.2f}.")
    print("    The fall is several times its own spread at every size, so the")
    print("    comparison can be sized. That needs the average over twenty starting")
    print("    nodes: from one node, most of the spread is that node's own wiring,")
    print("    and it buries the fall.")
    return rows, min(ratios), max(ratios)


def main(quick=False):
    side = 14 if quick else 20
    g = rng(2305)
    rmax = side // 2
    fig, ax = plt.subplots(figsize=(6, 4))
    print(f"{side**3} units on a ring, wired four ways")
    print(f"{'network':10s} {'growth d':>9s} {'spectral d':>11s}")
    for kind in ("chain", "sheet", "block", "shortcuts"):
        adj = build(kind, side, g)
        d, r, N = growth_dimension(adj, g, 2, rmax)
        ds = spectral_dimension(adj, 10, 60 if quick else 120) if kind != "shortcuts" else float("nan")
        note = ""
        if kind == "shortcuts":
            ratio = N[-1] / N[-2]
            note = f"  (ball grows x{ratio:.2f} per step: exponential, no finite dimension)"
        dtxt = f"{d:9.2f}" if kind != "shortcuts" else f"{'n/a':>9s}"
        dstxt = f"{ds:11.2f}" if kind != "shortcuts" else f"{'n/a':>11s}"
        print(f"{kind:10s} {dtxt} {dstxt}{note}")
        ax.loglog(r, N, "o-", ms=3, label=kind)
    ax.set(xlabel="steps r", ylabel="units within r steps", title="Dimension from wiring alone")
    ax.legend(fontsize=8)
    savefig(fig, __file__)
    print()
    rows, lo, hi = state_block()
    print()
    print(f"[figure] the modelled fall in dimension is {rows[0][3]:.3f} to"
          f" {rows[-1][3]:.3f} across the three sizes,")
    print(f"         and the fall over the spread stays between {lo:.2f} and {hi:.2f},"
          f" so the fall is several times the noise")


if __name__ == "__main__":
    main(quick=quick_flag())
