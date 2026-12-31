"""Level 2 - What going round leaves over, and why joined pieces make one viewpoint.
Status: [Proposed here] Loop remainders and giant joined pieces are textbook; reading them as one viewpoint is ours.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from _common import np, plt, savefig, quick_flag, rng, toy_title  # noqa: E402


BLUE, ORANGE, GREY = "#2a6f97", "#d1662b", "#8a8a8a"


def turn(r, size=1.0):
    """A random rotation of a three-number code, by an angle up to size*pi."""
    a = r.standard_normal(3)
    a = a / np.linalg.norm(a)
    th = size * np.pi * r.random()
    K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + np.sin(th) * K + (1 - np.cos(th)) * K @ K


def angle(M):
    return np.degrees(np.arccos(np.clip((np.trace(M) - 1) / 2, -1, 1)))


def one_viewpoint_share(c):
    """Share of places joined at all, S = 1 - exp(-cS), and joined by at least two routes."""
    S = 1.0
    for _ in range(4000):
        S = 1 - np.exp(-c * S)
    S = S if c > 1 else 0.0
    return S, 1 - np.exp(-c * S) * (1 + c * S)


def simulate(n, c, r):
    import scipy.sparse as sp
    from scipy.sparse.csgraph import connected_components, breadth_first_order
    m = r.poisson(n * c / 2)
    e = r.integers(0, n, (m, 2))
    e = e[e[:, 0] != e[:, 1]]
    e = np.unique(np.sort(e, 1), axis=0)
    G = sp.csr_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), (n, n))
    G = G + G.T
    _, lab = connected_components(G)
    big = np.bincount(lab).argmax()
    joined = (lab == big).mean()
    root = np.flatnonzero(lab == big)[0]
    order, pred = breadth_first_order(G, root, directed=False)
    # a tree link is a bridge unless some non-tree link spans it: random labels cancel round every loop
    w = np.zeros(n, np.uint64)
    tree = {(min(a, pred[a]), max(a, pred[a])) for a in order[1:]}
    for a, b in e:
        if lab[a] == big and (a, b) not in tree:
            x = r.integers(1, 2 ** 63, dtype=np.uint64)
            w[a] ^= x
            w[b] ^= x
    keep = []
    for a in order[:0:-1]:
        if w[a]:
            keep.append((a, pred[a]))
        w[pred[a]] ^= w[a]
    extra = [(a, b) for a, b in e if lab[a] == big and (a, b) not in tree]
    k = np.array(keep + extra) if keep + extra else np.zeros((0, 2), int)
    G2 = sp.csr_matrix((np.ones(len(k)), (k[:, 0], k[:, 1])), (n, n))
    _, l2 = connected_components(G2, directed=False)
    return joined, np.bincount(l2).max() / n if len(k) else 0.0


def main(quick=False):
    print(toy_title(__file__))
    r = rng(36)
    T = [turn(r) for _ in range(3)]                       # a to b, b to c, c to a
    left = angle(T[2] @ T[1] @ T[0])
    P = [turn(r) for _ in range(3)]                       # everyone secretly changes their private code
    T2 = [P[1] @ T[0] @ P[0].T, P[2] @ T[1] @ P[1].T, P[0] @ T[2] @ P[2].T]
    print(f"  one trip round three places leaves a turn of {left:.1f} degrees")
    print(f"  after every place changes its private code: {angle(T2[2] @ T2[1] @ T2[0]):.1f} degrees, while single links moved by up to "
          f"{max(angle(a @ b.T) for a, b in zip(T, T2)):.0f}")
    U = [np.eye(3), T[0].T, (T[1] @ T[0]).T]
    chain = [U[1] @ T[0] @ U[0].T, U[2] @ T[1] @ U[1].T]
    print(f"  cut one link and the right private codes undo everything: {max(angle(m) for m in chain):.1f} degrees left")
    print("  joining two groups that each hang together, by m links, adds m - 1 loops: "
          + ", ".join(f"{m} link{'s' if m > 1 else ''} {m - 1}" for m in (1, 2, 5)))
    cs = np.linspace(0, 4, 81)
    th = np.array([one_viewpoint_share(c) for c in cs])
    n = 2000 if quick else 20000
    pts = np.array([0.6, 1.0, 1.25, 1.5, 2.0, 3.0])
    sim = np.array([simulate(n, c, r) for c in pts])
    for c, s in zip(pts, sim):
        a = one_viewpoint_share(c)
        print(f"  {c:.2f} links per place: joined {s[0]:.3f} (rule {a[0]:.3f}), joined two ways {s[1]:.3f} (rule {a[1]:.3f})")

    fig, ax = plt.subplots(1, 3, figsize=(13, 4.4))
    xy = {"A": (0, 0), "B": (2, 0), "C": (1, 1.7)}
    M = np.eye(3)
    legs = [("A", "B", T[0]), ("B", "C", T[1]), ("C", "A", T[2])]
    start = np.array([1.0, 0, 0])
    for a, b, m in legs:
        p, q = np.array(xy[a]), np.array(xy[b])
        ax[0].annotate("", xy=p + 0.8 * (q - p), xytext=p + 0.2 * (q - p), arrowprops=dict(arrowstyle="-|>", color=GREY, lw=2))
        M = m @ M
    for k, p in xy.items():
        ax[0].add_patch(plt.Circle(p, 0.3, fc="white", ec=GREY, lw=1.5))
        ax[0].text(*p, k, ha="center", va="center", fontsize=13)
    for ang, c in ((90, GREY), (90 - left, ORANGE)):
        d = 0.75 * np.array([np.cos(np.radians(ang)), np.sin(np.radians(ang))])
        ax[0].annotate("", xy=np.array([-1.0, 0]) + d, xytext=(-1.0, 0), arrowprops=dict(arrowstyle="-|>", color=c, lw=3))
    ax[0].text(-1.1, 0.4, "sent", color=GREY, ha="right")
    ax[0].text(-1.0, -0.95, f"comes back turned {left:.0f}°", color=ORANGE, ha="center")
    ax[0].set(xlim=(-2.2, 2.6), ylim=(-1.2, 2.3), aspect="equal", title="Send a signal round, and it comes back changed")
    ax[0].axis("off")
    cols = {"A": (0, 0), "B": (1, 0), "C": (0.5, 0.85)}
    for dx, dy, cross in ((0, 1.6, [("B", "A")]), (0, 0, [("B", "A"), ("C", "C")])):
        g1 = {k: np.array(v) + (dx, dy) for k, v in cols.items()}
        g2 = {k: np.array(v) + (dx + 2.2, dy) for k, v in cols.items()}
        for g, c in ((g1, BLUE), (g2, BLUE if len(cross) > 1 else ORANGE)):
            for a, b in (("A", "B"), ("B", "C"), ("C", "A")):
                ax[1].plot(*zip(g[a], g[b]), color=c, lw=2)
            for p in g.values():
                ax[1].plot(*p, "o", color=c, ms=9)
        for a, b in cross:
            ax[1].plot(*zip(g1[a], g2[b]), color=BLUE if len(cross) > 1 else GREY, lw=2, ls="-" if len(cross) > 1 else ":")
        ax[1].text(3.4, dy + 0.35, "one link:\nstill two" if len(cross) == 1 else "two links:\none", va="center", fontsize=10)
    ax[1].set(title="A second link is what makes them one", xlim=(-0.2, 4.4), ylim=(-0.3, 2.7), aspect="equal")
    ax[1].axis("off")
    ax[2].plot(cs, 100 * th[:, 0], color=GREY, lw=2)
    ax[2].plot(cs, 100 * th[:, 1], color=BLUE, lw=2)
    ax[2].plot(pts, 100 * sim[:, 0], "o", color=GREY, ms=5)
    ax[2].plot(pts, 100 * sim[:, 1], "o", color=BLUE, ms=5)
    ax[2].text(1.05, 62, "joined\nat all", color=GREY, ha="center")
    ax[2].text(2.5, 52, "one viewpoint\n(joined two ways)", color=BLUE)
    ax[2].set(title="One viewpoint comes later than joining", xlabel="links per place", ylabel="share of all places (%)")
    ax[2].spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
