"""Level 2 - entanglement entropy as geometry: a lattice check of S = (c/3) ln L.
Status: [Established] (labels as in the README's label table).

For a 1D critical chain (free fermions hopping on a ring, central charge
c = 1), the entanglement entropy of a block of L sites grows as
    S(L) = (c / 3) ln[(Nsites / pi) sin(pi L / Nsites)] + const
(Calabrese & Cardy 2004). In AdS/CFT the same formula is the length of a
geodesic in the bulk (Ryu & Takayanagi 2006): entropy = area / 4G. The toy
computes S(L) exactly from the correlation matrix and fits c, recovering
c ~ 1. This "entanglement builds geometry" idea is the core of the it-from-
qubit programme.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def block_entropy(Ns, L):
    k = 2 * np.pi * np.arange(Ns) / Ns
    occ = np.cos(k) > 0                     # half filling: fill the Fermi sea of -2cos(k)
    ks = k[occ]
    idx = np.arange(L)
    Cm = np.exp(1j * np.subtract.outer(idx, idx)[..., None] * ks).sum(-1) / Ns
    nu = np.clip(np.linalg.eigvalsh(Cm).real, 1e-12, 1 - 1e-12)
    return -np.sum(nu * np.log(nu) + (1 - nu) * np.log(1 - nu))


def main(quick=False):
    Ns = 102 if quick else 202
    Ls = np.arange(2, Ns // 2, 2 if quick else 1)
    S = np.array([block_entropy(Ns, L) for L in Ls])
    xvar = np.log(Ns / np.pi * np.sin(np.pi * Ls / Ns))
    slope, const = np.polyfit(xvar, S, 1)
    print(f"fitted slope c/3 = {slope:.4f} -> central charge c = {3 * slope:.3f} (exact: 1)")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(xvar, S, ".", label="lattice")
    ax.plot(xvar, slope * xvar + const, "r", label=f"fit c = {3*slope:.2f}")
    ax.set(xlabel="ln[(N/pi) sin(pi L/N)]  (geodesic length in AdS units)", ylabel="S (nats)",
           title="Entanglement entropy tracks geometry")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
