"""Level 3 - a property no local picture can hold, found through statistics: spin and Bell.
Status: [Established] (labels as in the README's label table).

Some properties show up only in the pattern of results across measurements,
never in one result. Spin is the classic case: each measurement gives +1 or
-1, and nothing classical stands behind the value before it is measured.
Bell's theorem makes this testable. For two particles measured at settings
a, a' and b, b', the CHSH combination
    S = E(a,b) + E(a,b') + E(a',b) - E(a',b')
is at most 2 for any model in which each particle carries its own local
properties (hidden or not), and reaches 2 sqrt(2) for entangled spins.

The toy checks the local bound by exhausting all 16 deterministic local
strategies and by random mixtures of them, computes S for the singlet state
at the optimal angles, and simulates a finite run to show how many pairs
separate 2.83 from 2.
"""
import os
import sys
from itertools import product

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402


def chsh_deterministic():
    best = -np.inf
    values = []
    for A0, A1, B0, B1 in product((-1, 1), repeat=4):
        S = A0 * B0 + A0 * B1 + A1 * B0 - A1 * B1
        values.append(S)
        best = max(best, S)
    return best, values


def singlet_E(a, b):
    return -np.cos(a - b)


def chsh_quantum():
    a, a2, b, b2 = 0.0, np.pi / 2, np.pi / 4, -np.pi / 4
    return -(singlet_E(a, b) + singlet_E(a, b2) + singlet_E(a2, b) - singlet_E(a2, b2))


def simulate_run(n, g):
    a_set = (0.0, np.pi / 2)
    b_set = (np.pi / 4, -np.pi / 4)
    sums = np.zeros((2, 2))
    counts = np.zeros((2, 2))
    i = g.integers(0, 2, n)
    j = g.integers(0, 2, n)
    for ii in (0, 1):
        for jj in (0, 1):
            m = (i == ii) & (j == jj)
            k = m.sum()
            E = singlet_E(a_set[ii], b_set[jj])
            p_same = (1 + E) / 2
            same = g.random(k) < p_same
            sums[ii, jj] = (2 * same.sum() - k)
            counts[ii, jj] = k
    E = sums / counts
    S = -(E[0, 0] + E[0, 1] + E[1, 0] - E[1, 1])
    return S


def main(quick=False):
    best, vals = chsh_deterministic()
    g = rng(2403)
    mix = [np.dot(w, vals) for w in g.dirichlet(np.ones(16), 2000)]
    print(f"Local strategies: best deterministic S = {best}; best of 2000 random mixtures S = {max(mix):.3f}")
    Sq = chsh_quantum()
    print(f"Entangled spins at the best angles: S = {Sq:.4f} (2 sqrt 2 = {2 * np.sqrt(2):.4f})")
    reps = 100 if quick else 400
    for n in (100, 1000, 10000):
        runs = np.array([simulate_run(n, g) for _ in range(reps)])
        print(f"  {n:6d} pairs: S = {runs.mean():.3f} +/- {runs.std():.3f}; runs above 2: {np.mean(runs > 2) * 100:.0f} %")

    fig, ax = plt.subplots(figsize=(6, 3.6))
    ax.hist(vals, bins=np.arange(-4.5, 5, 1), alpha=0.6, label="16 local strategies")
    runs = np.array([simulate_run(1000, g) for _ in range(reps)])
    ax.hist(runs, bins=20, alpha=0.7, label="entangled, 1000 pairs per run")
    ax.axvline(2, color="k", ls="--")
    ax.set(xlabel="CHSH S", ylabel="count", title="A property visible only in the statistics")
    ax.legend(fontsize=7)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
