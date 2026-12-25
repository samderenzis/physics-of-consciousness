"""Level 1 - the combination problem, made concrete: adding micro-experiences.
Status: [Speculative] (labels as in the README's label table).

Model each micro-subject's experience as a unit vector in a d-dimensional
"quality space". The crudest combination rule is to add them. The toy shows
what addition gives and what it loses:
  * random micro-qualities sum to a vector of length ~ sqrt(N), aligned ones to N;
  * each micro-quality's overlap with the sum falls as 1/sqrt(N), so the
    individual experiences are not "in" the total in any recoverable way;
  * nothing in the sum says whether there is now one subject or N.
That last point is the combination problem (James 1890; Chalmers 2016).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def main(quick=False):
    gen = rng(31)
    d = 50
    Ns = np.unique(np.logspace(0, 3 if quick else 4, 12).astype(int))
    rand_len, align_len, overlap = [], [], []
    for N in Ns:
        v = gen.normal(size=(N, d))
        v /= np.linalg.norm(v, axis=1, keepdims=True)
        s = v.sum(0)
        rand_len.append(np.linalg.norm(s))
        align_len.append(N)
        overlap.append(np.mean(v @ (s / np.linalg.norm(s))))
    for N, a, b, c in zip(Ns, rand_len, align_len, overlap):
        print(f"N={N:6d}: |sum| random {a:8.1f} (sqrt N = {np.sqrt(N):7.1f}), aligned {b:6d}, "
              f"mean overlap of a part with the whole {c:.3f}")
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    ax[0].loglog(Ns, rand_len, "o-", label="random qualities")
    ax[0].loglog(Ns, align_len, "s-", label="aligned qualities")
    ax[0].set(xlabel="number of micro-subjects N", ylabel="|sum|", title="Magnitude of the summed 'experience'")
    ax[0].legend()
    ax[1].loglog(Ns, overlap, "o-", label="part-whole overlap")
    ax[1].loglog(Ns, 1 / np.sqrt(Ns), "k--", label="1/sqrt(N)")
    ax[1].set(xlabel="N", title="Parts vanish into the sum")
    ax[1].legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
