"""Level 3 - one renormalisation procedure, run on a neural population and on the cosmic web.
Status: [Established] (labels as in the README's label table).

ESTABLISHED METHOD (real-space coarse-graining of neural activity,
Meshulam, Gauthier, Brody, Tank & Bialek 2019, Phys. Rev. Lett. 123,
178103, arXiv:1812.11904). Repeatedly pair each variable with the one it
is most correlated with and add the pair; after l rounds each new
variable is a sum of K = 2^l originals. For z-scored inputs
    Var(sum of K) ~ K^alpha_tilde,
with alpha_tilde = 1 for independent variables and 2 for perfectly
correlated ones. Meshulam et al. found a non-trivial value (1.4 +/- 0.06
for 1485 cells, arXiv:1812.11904) in mouse hippocampus, a sign of scale invariance.

This is the precise sense in which "the same thing appears in different
physics": a universality class. Systems with different microscopic
physics share exponents when they flow to the same fixed point. The toy
runs the identical procedure on
  * a neural population whose covariance spectrum falls as 1/n (the
    power law reported in mouse visual cortex, Stringer et al. 2019);
  * counts in cells of a Zel'dovich cosmic web, one sample per random
    universe;
  * independent noise (control),
and reports alpha_tilde for each. Equal exponents would be a reason to
look for a shared fixed point; unequal ones say the likeness is not one.
"""
import importlib.util
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, rng  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "web01", os.path.join(os.path.dirname(os.path.abspath(__file__)), "01_cosmic_web_vs_neural_graph.py"))
web01 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(web01)


def coarse_grain(X, levels):
    """X: variables x samples. Returns list of (K, mean variance of K-sums)."""
    Z = (X - X.mean(1, keepdims=True)) / X.std(1, keepdims=True)
    cur = Z.copy()
    out = [(1, cur.var(1).mean())]
    for lvl in range(1, levels + 1):
        C = np.corrcoef(cur)
        np.fill_diagonal(C, -np.inf)
        free = np.ones(len(cur), bool)
        order = np.dstack(np.unravel_index(np.argsort(-C, axis=None), C.shape))[0]
        new = []
        for i, j in order:
            if i < j and free[i] and free[j]:
                new.append(cur[i] + cur[j])
                free[i] = free[j] = False
                if not free.any():
                    break
        cur = np.array(new)
        out.append((2 ** lvl, cur.var(1).mean()))
    return out


def neural_population(g, N, T):
    lam = 1.0 / np.arange(1, N + 1)                       # covariance eigenvalues ~ 1/n
    Q, _ = np.linalg.qr(g.normal(size=(N, N)))
    Z = g.normal(size=(N, T)) * np.sqrt(lam)[:, None]
    return Q @ Z + 0.3 * g.normal(size=(N, T))


def cosmic_cells(g, cells, T, n=64, slope=-2.0):
    X = np.empty((cells * cells, T))
    for t in range(T):
        pts = web01.zeldovich(g, n=n, slope=slope, D=1.6)
        H, _, _ = np.histogram2d(pts[:, 0], pts[:, 1], bins=cells, range=[[0, 1], [0, 1]])
        X[:, t] = H.ravel()
    return X


def fit(rows, kmax=32):
    K = np.array([r[0] for r in rows])
    V = np.array([r[1] for r in rows])
    sel = (K >= 2) & (K <= kmax)
    return np.polyfit(np.log(K[sel]), np.log(V[sel]), 1)[0]


def main(quick=False):
    g = rng(1931)
    N, T = 256, (1500 if quick else 4000)
    data = {"neural population (1/n spectrum)": neural_population(g, N, T),
            "cosmic web, counts in 16x16 cells": cosmic_cells(g, 16, 600 if quick else 1500),
            "independent noise (control)": g.normal(size=(N, T))}
    levels = 6
    res = {}
    print(f"{'system':36s} " + " ".join(f"K={2 ** l:<3d}" for l in range(levels + 1)) + "  alpha_tilde")
    for name, X in data.items():
        rows = coarse_grain(X, levels)
        a = fit(rows)
        res[name] = (rows, a)
        print(f"{name:36s} " + " ".join(f"{v:5.1f}" for _, v in rows) + f"  {a:9.2f}")
    print("references: 1.00 for independent variables, 2.00 for perfectly correlated ones")
    print("how much the cosmic exponent depends on the assumed initial spectrum P(k) ~ k^n:")
    for sl in (-1.0, -2.0, -3.0):
        a = fit(coarse_grain(cosmic_cells(g, 16, 300 if quick else 800, slope=sl), levels))
        print(f"  n = {sl:+.0f}: alpha_tilde = {a:.2f}")
    print("a match between two exponents is only evidence of a shared fixed point if neither was tuned")
    fig, ax = plt.subplots(figsize=(6, 4.5))
    for name, (rows, a) in res.items():
        ax.loglog([r[0] for r in rows], [r[1] for r in rows], "o-", label=f"{name}: {a:.2f}")
    K = np.array([1, 64])
    ax.loglog(K, K, "k:", lw=1, label="slope 1")
    ax.loglog(K, K ** 2.0, "k--", lw=1, label="slope 2")
    ax.set(xlabel="cluster size K", ylabel="variance of K-sum", title="Same coarse-graining at two scales")
    ax.legend(fontsize=7)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
