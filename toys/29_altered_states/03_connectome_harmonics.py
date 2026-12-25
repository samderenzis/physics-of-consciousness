"""Level 3 - connectome harmonics: activity as a mix of the network's own standing waves.
Status: [Contested] (labels as in the README's label table).

Atasoy, Donnelly and Pearson (2016) decompose cortical activity into the
eigenvectors of the connectome's graph Laplacian L = D - A ("connectome
harmonics"); low eigenvalues are smooth, large-scale patterns, high ones are
fine-grained. Atasoy et al. (2017) reported that under LSD energy shifts
toward the higher harmonics and the repertoire of active harmonics widens.
Here the connectome is a Watts-Strogatz small-world graph (100 nodes, 6
neighbours, rewiring 0.1). Activity snapshots are drawn with power in mode
k proportional to exp(-lambda_k / lambda_0); a larger lambda_0 stands for the
psychedelic state. The toy reports the share of energy above the median
eigenvalue and the entropy of the mode-power distribution.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402


def watts_strogatz(n, k, p, g):
    A = np.zeros((n, n), dtype=int)
    for i in range(n):
        for j in range(1, k // 2 + 1):
            A[i, (i + j) % n] = A[(i + j) % n, i] = 1
    for i in range(n):
        for j in range(1, k // 2 + 1):
            if g.random() < p:
                old = (i + j) % n
                choices = [m for m in range(n) if m != i and A[i, m] == 0]
                new = choices[g.integers(len(choices))]
                A[i, old] = A[old, i] = 0
                A[i, new] = A[new, i] = 1
    return A


def harmonics(A):
    L = np.diag(A.sum(1)) - A
    lam, V = np.linalg.eigh(L)
    return lam, V


def snapshot_stats(lam, V, lam0, n_snap, g):
    amp = np.exp(-lam / (2 * lam0))
    X = (V * amp) @ g.normal(size=(len(lam), n_snap))       # node activity, n_nodes x n_snap
    coef = V.T @ X                                            # back to harmonic space
    power = (coef**2).mean(1)
    power /= power.sum()
    upper = power[lam > np.median(lam)].sum()
    entropy = -(power * np.log2(power + 1e-300)).sum()
    return power, upper, entropy


def main(quick=False):
    g = rng(2903)
    A = watts_strogatz(100, 6, 0.1, g)
    lam, V = harmonics(A)
    print(f"graph: 100 nodes, {A.sum() // 2} edges; Laplacian eigenvalues from {abs(lam[0]):.2f} to {lam[-1]:.2f}; "
          f"smallest is zero (one connected component): {abs(lam[0]) < 1e-9}")
    n_snap = 500 if quick else 4000
    out = {}
    for name, lam0 in [("placebo", 1.5), ("psychedelic", 4.0)]:
        p, up, H = snapshot_stats(lam, V, lam0, n_snap, g)
        out[name] = p
        print(f"{name:11s} (lambda_0 {lam0}): energy above the median eigenvalue {up:.1%}, "
              f"mode-power entropy {H:.2f} bits (maximum {np.log2(100):.2f})")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    for name, p in out.items():
        ax.semilogy(lam, p, ".", label=name)
    ax.set(xlabel="harmonic eigenvalue (spatial frequency)", ylabel="share of power",
           title="A flatter harmonic spectrum under the psychedelic setting")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
