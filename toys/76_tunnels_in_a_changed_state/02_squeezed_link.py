"""Level 2 - The squeezed link: a tie that spreads everywhere until the stuff round it changes state.
Status: [Proposed here] The squeezing is a classical model of how quarks are held together; the tunnel reading is this study's play.

The sliver and the whole are joined by lines of influence. In ordinary stuff those lines
spread out through all the room there is. In stuff that dislikes them they are squeezed
into a tube, which is the picture of why quarks cannot be pulled apart ('t Hooft 2003:
energy per volume = c|D| for weak lines, D^2/2 for dense ones). The toy finds the
cheapest arrangement of the lines and nothing else. c is how much the stuff dislikes them.
Light then runs down whatever tube there is. Its walls send back part of the light each time.
Put in: how much of the light the wall sends back (0.4), and the straight line from the
sliver to the whole. Dull version: c = 0, ordinary stuff.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.sparse import coo_matrix, diags, vstack  # noqa: E402
from scipy.sparse.linalg import factorized  # noqa: E402
from _common import np, plt, quick_flag, rng  # noqa: E402
from _view import say, sky, strip, verdict  # noqa: E402
from _weird import finish  # noqa: E402

FLUX, HIGH, WIDE = 4 * np.pi, 30.0, 12.0


def cheapest(c, h, rounds=2500, rho=1.0):
    """Cheapest spread of the lines for dislike c. Returns r, z and the density of lines in every cell.

    psi(r, z) is the number of lines through a disc of radius r, so psi alone fixes the lines.
    The cost is not smooth at zero, so it is solved by splitting (ADMM): one fixed linear solve
    and one exact shrink per round.
    """
    nr, nz = int(WIDE / h) + 1, int((HIGH + 6) / h) + 1
    r, z = np.arange(nr) * h, np.arange(nz) * h - 6
    rc, zc = r[:-1] + h / 2, z[:-1] + h / 2
    idx = np.arange(nr * nz).reshape(nr, nz)
    fixed = np.zeros((nr, nz), bool)
    val = np.zeros((nr, nz))
    fixed[0] = fixed[-1] = fixed[:, 0] = True        # the axis, the side and the floor of the box
    val[0] = np.where(z < 0, FLUX, 0.0)              # the sliver sits at z = 0 and gives out the lines
    val[-1] = val[:, 0] = FLUX
    m = (nr - 1) * (nz - 1)
    k = np.arange(m)
    a, b, d, e = (idx[:-1, :-1].ravel(), idx[1:, :-1].ravel(), idx[:-1, 1:].ravel(), idx[1:, 1:].ravel())
    q = 1 / (2 * h * 2 * np.pi * np.repeat(rc, nz - 1))
    Gr = coo_matrix((np.r_[-q, q, -q, q], (np.r_[k, k, k, k], np.r_[a, b, d, e])), shape=(m, nr * nz))
    Gz = coo_matrix((np.r_[-q, -q, q, q], (np.r_[k, k, k, k], np.r_[a, b, d, e])), shape=(m, nr * nz))
    G = vstack([Gr, Gz]).tocsr()
    W = diags(np.tile(np.repeat(rc, nz - 1), 2))
    f, base = ~fixed.ravel(), val.ravel()
    Gf, fromwall = G[:, f], G[:, ~f] @ base[~f]
    solve = factorized((Gf.T @ W @ Gf + 1e-10 * diags(np.ones(f.sum()))).tocsc())
    D, dual = np.zeros(2 * m), np.zeros(2 * m)
    for _ in range(rounds):
        u = solve(Gf.T @ (W @ (D - dual - fromwall)))
        g = Gf @ u + fromwall
        v = g + dual
        size = np.hypot(v[:m], v[m:])
        weak = np.clip(size - c / rho, 0, None)      # weak lines: cost c|D|
        new = np.where(weak <= c, weak, rho * size / (1 + rho))
        D = v * np.tile(new / np.maximum(size, 1e-30), 2)
        dual = v - D
    return rc, zc, np.hypot(D[:m], D[m:]).reshape(nr - 1, nz - 1)


def tube(r, z, D, share=0.9):
    """Radius that holds nine tenths of the lines at each height."""
    out = []
    for k in range(len(z)):
        lines = np.cumsum(D[:, k] * r)
        out.append(float(np.interp(share * lines[-1], lines, r)))
    return np.array(out)


def pipe_view(depth, radius, back, S):
    """Look up a straight pipe of this radius with the open end this far ahead. Each wall touch keeps `back` of the light."""
    hits = np.floor((depth * np.tan(np.radians(np.minimum(S["theta"], 89.9))) + radius) / (2 * radius))
    return np.maximum(back ** hits, 0.0) * S["ok"]


def walk(radius, long_, back, S, frames=40):
    return np.array([pipe_view(d, radius, back, S) for d in np.linspace(long_, 0.3 * radius, frames)])


def main(quick=False):
    S = sky()
    h = 0.5 if quick else 0.25
    cs = [0.0, 0.05, 0.2, 0.5, 1.0, 2.0]
    sol = {c: cheapest(c, h, rounds=1500 if quick else 2500) for c in cs}
    print("dislike c | radius of the bundle halfway | simple sum, square root of lines / (pi c)")
    rad = {}
    for c in cs:
        r, z, D = sol[c]
        t = tube(r, z, D)
        rad[c] = float(np.median(t[(z > 10) & (z < 20)])) / np.sqrt(0.9)
        print(f"  {c:4.2f} | {rad[c]:5.2f} | {'fills the box' if c == 0 else f'{np.sqrt(FLUX / (np.pi * c)):.2f}'}")
    print("  (the box itself is 12 wide and 30 long)")
    show = 1.0
    film = walk(rad[show], HIGH, 0.4, S)
    v = verdict(film, S)
    print(say(f"squeezed, c = {show}", v))
    print(say("dull: ordinary stuff, no tube, open room", verdict(np.array([np.ones_like(film[0]) * S["ok"]] * 40), S)))
    print("does the wall matter? share of light sent back at each touch")
    for b in (0.0, 0.2, 0.4, 0.6, 0.8, 0.95):
        q = verdict(walk(rad[show], HIGH, b, S), S)
        print(f"  {b:4.2f}: {'tunnel, light grows' if q['tunnel'] and q['grows'] else 'tunnel' if q['tunnel'] else 'no tunnel, ' + q['why']}")
    edges = np.degrees(np.arctan((2 * np.arange(5) + 1) * rad[show] / HIGH))
    print("rings at the start: " + ", ".join(f"{e:.1f}" for e in edges) + " degrees. Gaps "
          + ", ".join(f"{e:.1f}" for e in np.diff(edges)) + ": widest next to the light and closing up toward the sides")
    g, m = rng(602), 60 if quick else 300
    hit = grow = 0
    for _ in range(m):
        c = 10 ** g.uniform(-2, 1)
        q = verdict(walk(min(WIDE, np.sqrt(FLUX / (np.pi * c))), g.uniform(5, 60), g.uniform(0, 1), sky(3.0)), sky(3.0))
        hit, grow = hit + q["tunnel"], grow + q["grows"]
    print(f"dislike, length and walls by dice: {hit} of {m} make a tunnel, {grow} grow")

    fig = plt.figure(figsize=(11, 10.2))
    gs = fig.add_gridspec(2, 4, height_ratios=[1.7, 1])
    for k, c in enumerate((0.0, 0.05, 0.2, 1.0)):
        ax = fig.add_subplot(gs[0, k])
        r, z, D = sol[c]
        E = np.r_[D[::-1], D].T
        ax.imshow(np.sqrt(np.clip(E / 1.2, 0, 1)), extent=(-WIDE, WIDE, z[0], z[-1]), origin="lower", cmap="magma", aspect="auto")
        ax.set_title("ordinary stuff" if c == 0 else f"dislike {c:g}")
        ax.set_xticks([])
        ax.set_yticks([0, HIGH], ["sliver", "whole"]) if k == 0 else ax.set_yticks([])
        ax.spines[:].set_visible(False)
    ok = np.flatnonzero(v["ok"])
    strip([fig.add_subplot(gs[1, c]) for c in range(4)], film, S, [ok[0], ok[len(ok) // 2], ok[-3], 38],
          ["setting off", "halfway", "closer", "at the mouth"])
    finish(fig, __file__, "The same lines, in stuff that likes them less and less. They squeeze themselves into a tube.", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
