"""Level 5 - Kastrup's dissociation as graph partitioning.
Status: [Speculative] (labels as in the README's label table).

In analytic idealism (Kastrup 2018) individual minds are dissociated
"alters" of one universal consciousness, as in dissociative identity
disorder. Model the universal mind as one network of mental processes with
K communities. Associations inside a community have weight 1; between
communities they are scaled by b. Dissociation means b -> 0. The number of
separate minds is read from the graph Laplacian: each near-zero eigenvalue
marks a nearly disconnected component. The toy sweeps b and counts
components (eigenvalues below 5 % of the median), showing one mind
splitting into K as associations between communities fade. This models the
metaphor; it does not test idealism.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def graph(K, m, b, gen, p_in=0.4, p_out=0.4):
    n = K * m
    labels = np.repeat(np.arange(K), m)
    same = labels[:, None] == labels[None, :]
    prob = np.where(same, p_in, p_out)
    A = (gen.random((n, n)) < prob).astype(float)
    A = np.triu(A, 1)
    A = A + A.T
    return A * np.where(same, 1.0, b)


def n_minds(A):
    L = np.diag(A.sum(1)) - A
    ev = np.sort(np.linalg.eigvalsh(L))
    return int(np.sum(ev < 0.05 * np.median(ev))), ev


def main(quick=False):
    gen = rng(55)
    K, m = 4, 15 if quick else 25
    bs = np.logspace(-4, 0, 9 if quick else 17)
    counts = []
    for b in bs:
        c, ev = n_minds(graph(K, m, b, gen))
        counts.append(c)
        print(f"between-community strength b = {b:.1e}: {c} separate mind(s); smallest eigenvalues "
              + ", ".join(f"{abs(v) if abs(v) < 5e-4 else v:.3f}" for v in ev[:5]))
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.semilogx(bs, counts, "o-")
    ax.invert_xaxis()
    ax.set(xlabel="association between communities b (dissociation increases to the right)",
           ylabel="number of separate minds", yticks=range(K + 1), title="One mind dissociating into alters")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
