"""Level 4 - how a true null can look like an effect: optional stopping and the file drawer.
Status: [Established] (labels as in the README's label table).

Simulate many labs running four-choice studies where the true hit rate is
exactly 25 %. Each lab checks its p-value every 10 trials and stops as soon
as p < 0.05 or at 100 trials (optional stopping). Only significant studies
are published (file drawer); a fraction q of non-significant ones also get
out. The toy reports the real false-positive rate per study and the pooled
hit rate a meta-analyst would see in the published record. This is why
preregistration (Transparent Psi; registered reports) matters.
"""
import os
import sys
from math import erf

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def p_one_sided(k, n, p0=0.25):
    z = (k - n * p0) / np.sqrt(n * p0 * (1 - p0))
    return 0.5 * (1 - erf(z / np.sqrt(2)))


def lab(gen, peek=True, nmax=100):
    hits = gen.random(nmax) < 0.25
    checkpoints = range(10, nmax + 1, 10) if peek else [nmax]
    for n in checkpoints:
        k = hits[:n].sum()
        if p_one_sided(k, n) < 0.05:
            return k, n, True
    return hits.sum(), nmax, False


def main(quick=False):
    gen = rng(94)
    labs = 2000 if quick else 20000
    for peek in (False, True):
        res = [lab(gen, peek) for _ in range(labs)]
        sig = np.array([r[2] for r in res])
        print(f"{'optional stopping' if peek else 'fixed n = 100':18s}: false-positive rate {sig.mean()*100:.1f}% (nominal 5%)")
    qs = [0.0, 0.1, 0.3, 1.0]
    pooled = []
    for q in qs:
        pub = [r for r in res if r[2] or gen.random() < q]
        k = sum(r[0] for r in pub)
        n = sum(r[1] for r in pub)
        pooled.append(k / n)
        print(f"publish {q*100:3.0f}% of null results: {len(pub):5d} studies published, pooled hit rate {k/n*100:.1f}%")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(np.array(qs) * 100, np.array(pooled) * 100, "o-")
    ax.axhline(25, color="k", ls=":", label="true rate")
    ax.set(xlabel="% of non-significant studies published", ylabel="pooled hit rate (%)",
           title="Publication bias inflates a null")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
