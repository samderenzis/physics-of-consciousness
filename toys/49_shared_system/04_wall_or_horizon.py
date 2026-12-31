"""Level 4 - wall or horizon: one seamless whole can hold many private insides with no walls.
Status: [Proposed here] (labels as in the README's label table).

The physics is standard: linked oscillators in their quietest joint state, a small
stand-in for an empty field (Bombelli 1986, Srednicki 1993). A viewer who can reach
only the patch A holds S(A) = sum[(v+1/2)ln(v+1/2) - (v-1/2)ln(v-1/2)] of ignorance,
v^2 the eigenvalues of X_A P_A. Checked here:
  1. the mirror: what the inside lacks about the outside equals what the outside
     lacks about the inside, S(A) = S(rest), and it fails once the whole is warm;
  2. nothing marks the edge of a patch from within, while a real wall does;
  3. the ignorance grows with the edge, not with the room inside, as a hole's does;
  4. patches overlap: A shares with B and B with C while A and C share almost none.
Reading patches as minds is speculation. That a horizon alone does all four is not.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig  # noqa: E402

MASS2 = 1e-3
BLUE, ORANGE, GREY = "#257de0", "#f47230", "#8a8984"


def chain(n, cut=()):
    """Spring matrix of a ring of n; links listed in `cut` are severed."""
    k = np.eye(n) * MASS2
    for i in range(n):
        if i in cut:
            continue
        j = (i + 1) % n
        k[i, i] += 1
        k[j, j] += 1
        k[i, j] -= 1
        k[j, i] -= 1
    return k


def sheet(n):
    a = chain(n) - MASS2 * np.eye(n)
    return np.kron(a, np.eye(n)) + np.kron(np.eye(n), a) + MASS2 * np.eye(n * n)


def covariances(k, temp=0.0):
    w2, u = np.linalg.eigh(k)
    w = np.sqrt(np.clip(w2, 1e-12, None))
    occ = 1.0 if temp == 0 else 1 / np.tanh(w / (2 * temp))
    return (u * (occ / (2 * w))) @ u.T, (u * (occ * w / 2)) @ u.T


def ignorance(x, p, idx):
    """Entropy in bits of the oscillators in idx."""
    v = np.sqrt(np.clip(np.linalg.eigvals(x[np.ix_(idx, idx)] @ p[np.ix_(idx, idx)]).real, 0.25, None))
    lo = np.where(v > 0.5 + 1e-12, v - 0.5, 1.0)
    return float(((v + 0.5) * np.log2(v + 0.5) - np.where(v > 0.5 + 1e-12, lo * np.log2(lo), 0)).sum())


def main(quick=False):
    n, side = (120, 20) if quick else (240, 36)
    a = np.arange(n // 3, 2 * n // 3)
    rest = np.setdiff1d(np.arange(n), a)
    x, p = covariances(chain(n))
    print(f"  quiet whole: the patch lacks {ignorance(x, p, a):.6f} bits, the rest lacks {ignorance(x, p, rest):.6f}")
    xt, pt = covariances(chain(n), temp=1.0)
    print(f"  warm whole:  the patch lacks {ignorance(xt, pt, a):.1f} bits, the rest lacks {ignorance(xt, pt, rest):.1f}")

    xw, _ = covariances(chain(n, cut=(a[0] - 1, a[-1])))
    jig, jig_w = np.diag(x), np.diag(xw)
    step = lambda c: np.array([c[i, i] + c[(i + 1) % n, (i + 1) % n] - 2 * c[i, (i + 1) % n] for i in range(n)])  # noqa: E731
    s, sw = step(x), step(xw)
    inside = a[:-1]
    print(f"  jitter between neighbours, edge pair over middle pair: no wall {s[inside[0]] / s[inside[len(inside) // 2]]:.4f}, wall {sw[inside[0]] / sw[inside[len(inside) // 2]]:.4f}")
    print(f"  jitter of one part, edge over middle: no wall {jig[a[0]] / jig[a[len(a) // 2]]:.4f}, wall {jig_w[a[0]] / jig_w[a[len(a) // 2]]:.4f}")

    x2, p2 = covariances(sheet(side))
    sizes = np.arange(2, side // 2 + 1, 2)
    ent = []
    for m in sizes:
        idx = np.array([r * side + c for r in range(m) for c in range(m)])
        ent.append(ignorance(x2, p2, idx))
    ent = np.array(ent)
    use = sizes >= 6
    slope = np.polyfit(np.log(sizes[use]), np.log(ent[use]), 1)[0]
    print(f"  on a sheet, ignorance grows as side^{slope:.2f} (1 is the edge, 2 the area inside); {ent[-1] / (4 * sizes[-1]):.3f} bits per unit of edge")

    b = n // 10
    patch = lambda k: np.arange(k, k + b)  # noqa: E731
    share = lambda u, v: ignorance(x, p, u) + ignorance(x, p, v) - ignorance(x, p, np.union1d(u, v))  # noqa: E731
    A, B, Cc = patch(10), patch(10 + b), patch(10 + 2 * b)
    ab, bc, ac = share(A, B), share(B, Cc), share(A, Cc)
    print(f"  three patches in a row share: A with B {ab:.2f} bits, B with C {bc:.2f}, A with C {ac:.2f}")

    fig, axs = plt.subplots(1, 2, figsize=(12.6, 4.9))
    ax = axs[0]
    pos = np.arange(a[0], a[-1])
    mid = s[inside[len(inside) // 2]]
    ax.plot(pos - a[0] + 1, sw[pos] / mid, "-", color=ORANGE, lw=2)
    ax.plot(pos - a[0] + 1, s[pos] / mid, "-", color=BLUE, lw=2)
    k = len(pos)
    ax.text(k * 0.12, 1 + (sw[pos[0]] / mid - 1) * 0.55, "with a wall at the edges", fontsize=10)
    ax.text(k * 0.5, 1 - (sw[pos[0]] / mid - 1) * 0.16, "edge set only by how far you can reach", fontsize=10, ha="center")
    ax.set_ylim(1 - (sw[pos[0]] / mid - 1) * 0.4, sw[pos[0]] / mid * 1.01)
    ax.set_xlabel("place inside the patch, from one edge to the other")
    ax.set_ylabel("local jitter, middle = 1")
    ax.set_title("From inside, only a wall can be found", fontsize=10.5, loc="left")
    ax = axs[1]
    ax.plot(4 * sizes, ent, "o-", color=BLUE, lw=2, ms=7)
    ax.plot(4 * sizes, ent[-1] * (sizes / sizes[-1]) ** 2, "--", color=GREY, lw=1.6)
    ax.text(4 * sizes[-1] * 0.60, ent[-1] * 0.70, "measured", fontsize=10, ha="right")
    ax.text(4 * sizes[-1] * 0.78, ent[-1] * 0.36, "if it went by the\nroom inside", fontsize=10, color="#5a5a56")
    ax.set_xlabel("length of the patch's edge")
    ax.set_ylabel("bits the patch lacks about the rest")
    ax.set_title("What it lacks goes by the length of its edge", fontsize=10.5, loc="left")
    for ax in axs:
        ax.grid(color="#efefec", lw=0.8)
        for sp in ("right", "top"):
            ax.spines[sp].set_visible(False)
    fig.suptitle("[Proposed here] One whole, many private patches, and no walls", fontsize=11.5, x=0.01, ha="left")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
