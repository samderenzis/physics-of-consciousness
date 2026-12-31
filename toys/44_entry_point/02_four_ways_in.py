"""Level 2 - four ways a constant property could meet a growing brain.
Status: [Proposed here] (labels as in the README's label table).

The property itself never changes. What changes is what the brain does with it.
  gathered    N units each hold one share; links join them. Mean links per unit c.
              The largest joined share S solves  S = 1 - exp(-c S), zero until c = 1.
  snaps       the same, but a joined piece holds its links better:
              S = 1 - exp(-c (1 + k S) S). Up at c = 1, back down later: a gap.
  tuned in    a receiver of gain g on a background of strength B with own noise n:
              share of its signal that is background  r^2 = g^2B^2 / (g^2B^2 + n^2),
              so two receivers of the same background share a correlation r^2.
  switched on an order x with  dx/dt = (u - x^2) x,  x = sqrt(u) above u = 0,
              and a settling time 1/|u| below it, 1/(2u) above.
  narrowed    a window of width w onto a wide source: detail let through falls
              as log2 of the width.
Sources of measured numbers: synapse and neuron counts as in section 35; the 2.85
between going under and coming back is section 5's (halothane, mice).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, savefig  # noqa: E402
from scipy.optimize import brentq  # noqa: E402
from scipy.sparse import coo_matrix  # noqa: E402
from scipy.sparse.csgraph import connected_components  # noqa: E402

BLUE, ORANGE, AQUA, YELLOW = "#257de0", "#f47230", "#00b894", "#f2a600"
GAP = 2.85                                          # dose to go under over dose to come back, section 5


def largest(n, c, gen):
    """Largest joined piece of n units with n c / 2 random links, and every unit's piece."""
    m = gen.poisson(n * c / 2)
    i, j = gen.integers(0, n, m), gen.integers(0, n, m)
    _, lab = connected_components(coo_matrix((np.ones(m), (i, j)), shape=(n, n)), directed=False)
    size = np.bincount(lab)
    return size.max() / n, lab, i, j


def share(c, k=0.0, start=1.0):
    s = start
    for _ in range(4000):
        s = 1 - np.exp(-c * (1 + k * s) * s)
    return s


def down_point(k):
    """Smallest c at which a joined piece can still hold itself together."""
    s = np.linspace(1e-6, 1 - 1e-9, 200001)
    return np.min(-np.log(1 - s) / (s * (1 + k * s)))


def hours(rho, rate=4.0):
    """Recording time to see a shared correlation rho, 80 % power, two-sided 0.005."""
    n = ((2.807 + 0.842) / np.arctanh(rho)) ** 2 + 3
    return n, n / rate / 3600


def main(quick=False):
    gen = rng(4101)
    n = 4000 if quick else 40000
    print("GATHERED: the total never changes, the largest joined share does")
    print("  links per unit   total held   largest share: simulated   formula")
    for c in (0.5, 0.9, 1.0, 1.1, 1.5, 2.0, 4.0):
        s, _, _, _ = largest(n, c, gen)
        print(f"  {c:14.1f} {1.0:12.2f} {s:26.3f} {share(c):9.3f}")
    per = 1e14 / 8.6e10
    print(f"  A brain has about {per:,.0f} links per neuron and one is enough, so wiring alone crosses at {1 / per:.2%} of the adult count.")
    print("  So by wiring this starts almost as soon as the outer brain has any links (first seen there at about 24 weeks),")
    print("  and what comes later is holding the piece together without gaps.")

    print("\nSNAPS TOGETHER: the same gathering, with joined pieces holding their links better")
    k_match = brentq(lambda k: 1 / down_point(k) - GAP, 0.6, 60)
    for k in (0.0, 1.0, 2.0, k_match):
        d = min(down_point(k), 1.0)
        up = share(1.0001, k, 1e-3)
        print(f"  help {k:5.2f}: joins at c = 1.00, reaching {up:.0%} at once; comes apart at c = {d:.2f}; gap {1 / d:.2f} times")
    print(f"  Plain gathering has no gap. The measured gap of {GAP} needs a help of {k_match:.1f}.")

    print("\nTUNED IN: two brains tuned to one background must share some of their signal")
    for r in (0.1, 0.03, 0.01):
        m, h = hours(r)
        print(f"  shared correlation {r:5.2f}: {m:9,.0f} independent samples, {h:6.1f} hours at 4 a second")
    print("  If the background never varies it carries no signal, the shared part is zero, and the brain receives nothing.")

    print("\nSWITCHED ON: settling after a nudge is slowest at the changeover")
    for u in (-0.5, -0.1, -0.01, 0.01, 0.1, 0.5):
        print(f"  u = {u:5.2f}: level {np.sqrt(max(u, 0)):.2f}, settling time {1 / abs(u) if u < 0 else 1 / (2 * u):6.1f}")

    print("\nNARROWED: detail let through falls as the window closes")
    for w in (1.0, 0.5, 0.1):
        print(f"  window {w:4.0%} of the source: {abs(np.log2(w)):.1f} bits less detail")
    print("  This is the only one of the four that says the start is the richest.")

    fig = plt.figure(figsize=(14.2, 8.6))
    gs = fig.add_gridspec(2, 12, height_ratios=[1.25, 1])
    m, pos = 130, None
    golden = np.pi * (3 - np.sqrt(5))
    idx = np.arange(m)
    pos = np.c_[np.sqrt(idx + 0.5) * np.cos(idx * golden), np.sqrt(idx + 0.5) * np.sin(idx * golden)]
    pick = rng(4107)
    d2 = ((pos[:, None] - pos[None]) ** 2).sum(-1)
    ii, jj = np.triu_indices(m, 1)
    near = d2[ii, jj] < 12
    ii, jj = ii[near], jj[near]
    order = pick.permutation(len(ii))
    for q, (c, word) in enumerate(((0.7, "scattered"), (1.7, "joining"), (3.6, "one piece"))):
        a = fig.add_subplot(gs[0, 4 * q:4 * q + 4])
        take = order[:int(m * c / 2)]
        i, j = ii[take], jj[take]
        _, lab = connected_components(coo_matrix((np.ones(len(i)), (i, j)), shape=(m, m)), directed=False)
        big = np.bincount(lab).argmax()
        for u, v in zip(i, j):
            a.plot(*pos[[u, v]].T, color=BLUE if lab[u] == big else "0.75", lw=1.6 if lab[u] == big else 1.0, zorder=1)
        on = lab == big
        a.scatter(*pos[~on].T, s=34, color="0.72", zorder=2)
        a.scatter(*pos[on].T, s=44, color=BLUE, zorder=3)
        a.set_title(f"{word}: {m} dots, largest piece {on.sum()}", fontsize=11)
        a.set_aspect("equal")
        a.axis("off")
        print(f"  picture, {word}: {m} dots in all, {on.sum()} in the largest piece")
    c = np.linspace(0.0, 3, 301)
    a = fig.add_subplot(gs[1, 0:3])
    a.plot(c, np.ones_like(c), color="0.6", lw=2)
    a.text(3, 1.04, "how much there is", ha="right", fontsize=9, color="0.3")
    a.plot(c, [share(x) for x in c], color=BLUE, lw=2.5)
    a.text(3, 0.62, "largest piece", ha="right", fontsize=9, color="0.3")
    a.set(title="Gathered", xlabel="links per unit", ylim=(0, 1.15))
    b = fig.add_subplot(gs[1, 3:6])
    up = [share(x, k_match, 1e-4) for x in c]
    dn = [share(x, k_match, 1.0) for x in c]
    b.plot(c, dn, color=ORANGE, lw=2.5, ls="--")
    b.plot(c, up, color=BLUE, lw=2.5)
    b.annotate("joins", (1.0, 0.5), (1.45, 0.42), fontsize=9, arrowprops=dict(arrowstyle="->", color="0.4"), color="0.3")
    b.text(0.40, 0.12, "comes\napart", fontsize=9, color="0.3")
    b.set(title="Gathered and snaps", xlabel="links per unit", ylim=(0, 1.15))
    d = fig.add_subplot(gs[1, 6:9])
    g = np.linspace(0, 4, 200)
    d.plot(g, g ** 2 / (1 + g ** 2), color=AQUA, lw=2.5)
    d.set(title="Tuned in", xlabel="how well tuned (gain over own noise)", ylabel="", ylim=(0, 1.15))
    d.text(3.9, 0.80, "shared by any\ntwo tuned brains", ha="right", va="top", fontsize=9, color="0.3")
    e = fig.add_subplot(gs[1, 9:12])
    w = np.linspace(1, 0.05, 200)
    e.plot(1 - w, 1 + np.log2(w) / 4.4, color=YELLOW, lw=2.5)
    e.set(title="Narrowed", xlabel="how far the window has closed", ylim=(0, 1.15))
    e.text(0.02, 0.62, "detail let\nthrough", fontsize=9, color="0.3")
    for q in (a, b, d, e):
        q.spines[["top", "right"]].set_visible(False)
        q.set_yticks([0, 0.5, 1])
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
