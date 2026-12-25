"""Level 4 - micro-subjects that align: collective order is not yet a subject.
Status: [Speculative] (labels as in the README's label table).

Treat each site of a 2D Ising lattice as a micro-subject with a binary
"proto-quality" (spin up or down), coupled to its neighbours with strength
K = J / kT. Metropolis sampling shows that above the critical coupling
K_c = ln(1 + sqrt 2) / 2 = 0.4407 (Onsager) the micro-qualities align into a
macroscopic order parameter |m|, and fluctuations (susceptibility) peak at
K_c. This is the physicist's picture of aggregation. The toy also computes
Phi for a 4-spin Glauber version of the same system. Across all
couplings it rises smoothly and shows nothing special at K_c: aggregation of
like qualities produces a collective variable, which is not the same thing as
an integrated subject, so panpsychists need more than summation.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402
from _phi import phi  # noqa: E402


def metropolis(K, L, sweeps, gen):
    # ordered start above K_c avoids long-lived stripe states
    s = gen.choice([-1, 1], size=(L, L)) if K < 0.4407 else np.ones((L, L), int)
    ii, jj = np.indices((L, L))
    masks = [(ii + jj) % 2 == 0, (ii + jj) % 2 == 1]
    ms = []
    for t in range(sweeps):
        for m in masks:
            nb = np.roll(s, 1, 0) + np.roll(s, -1, 0) + np.roll(s, 1, 1) + np.roll(s, -1, 1)
            dE = 2 * K * s * nb
            flip = (gen.random((L, L)) < np.exp(-dE)) & m
            s = np.where(flip, -s, s)
        if t > sweeps // 3:
            ms.append(abs(s.mean()))
    ms = np.array(ms)
    return ms.mean(), L * L * ms.var()


def glauber_gates(K):
    """4 spins on a ring; each turns on with the Glauber probability given its neighbours."""
    def g(i):
        return lambda b: 1 / (1 + np.exp(-2 * K * ((2 * b[(i - 1) % 4] - 1) + (2 * b[(i + 1) % 4] - 1))))
    return [g(i) for i in range(4)]


def main(quick=False):
    gen = rng(34)
    L = 24 if quick else 40
    sweeps = 300 if quick else 1200
    Ks = np.linspace(0.2, 0.7, 8 if quick else 16)
    mags, chis, phis = [], [], []
    for K in Ks:
        m, chi = metropolis(K, L, sweeps, gen)
        mags.append(m)
        chis.append(chi)
        phis.append(phi(glauber_gates(K), eps=0.0 + 1e-6)[0])
        print(f"K = {K:.3f}: |m| = {m:.3f}, susceptibility = {chi:7.2f}, Phi(4-spin ring) = {phis[-1]:.3f}")
    print(f"susceptibility peaks at K = {Ks[int(np.argmax(chis))]:.3f} (Onsager K_c = 0.4407)")
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    ax[0].plot(Ks, mags, "o-", label="|m| (order)")
    ax[0].plot(Ks, np.array(chis) / max(chis), "s--", label="susceptibility (scaled)")
    ax[0].axvline(0.4407, color="k", lw=0.8)
    ax[0].set(xlabel="coupling K = J/kT", title="Micro-qualities align at K_c")
    ax[0].legend()
    ax[1].plot(Ks, phis, "o-")
    ax[1].set(xlabel="coupling K", ylabel="Phi (bits)", title="Integration of a 4-spin ring: smooth, no transition")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
