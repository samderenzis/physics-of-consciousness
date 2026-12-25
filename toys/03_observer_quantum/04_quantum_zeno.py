"""Level 4 - the quantum Zeno effect: watching often enough freezes change.
Status: [Established] (labels as in the README's label table).

A qubit driven at Rabi frequency Omega would flip fully in T = pi / Omega.
Measuring it N times during T gives survival P = cos^2(Omega T / 2N)^N,
which tends to 1 as N grows. This is the main obstacle Chalmers & McQueen
(2021) identify for "consciousness collapses the wave function": a mind
that collapsed its own state continually would never change.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def main(quick=False):
    gen = rng(8)
    omega, T = 1.0, np.pi
    ns = np.unique(np.logspace(0, 3, 30).astype(int))
    theory = np.cos(omega * T / (2 * ns))**(2 * ns)
    trials = 300 if quick else 2000
    mc = []
    for n in ns:
        p_step = np.cos(omega * T / (2 * n))**2
        mc.append((gen.random((trials, n)) < p_step).all(axis=1).mean())
    for n, t in list(zip(ns, theory))[::6]:
        print(f"N = {n:5d} measurements: survival {t:.4f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.semilogx(ns, theory, "k-", label="cos^2(Omega T/2N)^N")
    ax.semilogx(ns, mc, "o", ms=4, label="Monte Carlo")
    ax.set(xlabel="measurements during one Rabi flip", ylabel="P(still in |0>)", title="Quantum Zeno effect")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
