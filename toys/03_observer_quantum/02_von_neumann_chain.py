"""Level 2 - von Neumann's chain: system -> apparatus -> observer, and the movable cut.
Status: [Established] (labels as in the README's label table).

A qubit in a|0> + b|1> is copied (CNOT) into an apparatus qubit and then
into an "observer" qubit. After each link the reduced state of the system
loses its coherence in exactly the same way, so the statistics do not tell
you where the collapse (the "Heisenberg cut") happens. This neutrality is why
von Neumann could place the cut at the observer's consciousness, as Wigner
later did, without contradicting any experiment, and why the idea cannot be
tested by measuring the system alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, quick_flag  # noqa: E402


def cnot(n, control, target):
    dim = 2**n
    U = np.zeros((dim, dim))
    for s in range(dim):
        t = s ^ (1 << (n - 1 - target)) if (s >> (n - 1 - control)) & 1 else s
        U[t, s] = 1
    return U


def reduced_first(psi, n):
    m = psi.reshape(2, 2**(n - 1))
    return m @ m.conj().T


def main(quick=False):
    a, b = np.sqrt(0.7), np.sqrt(0.3)
    psi = np.kron(np.kron([a, b], [1, 0]), [1, 0]).astype(complex)  # system, apparatus, observer
    n = 3
    stages = [("before any measurement", psi)]
    psi = cnot(n, 0, 1) @ psi
    stages.append(("apparatus entangled", psi))
    psi = cnot(n, 1, 2) @ psi
    stages.append(("observer entangled", psi))
    for label, state in stages:
        rho = reduced_first(state, n)
        purity_total = abs(np.vdot(state, state))**2
        print(f"{label:24s} system rho = [[{rho[0,0].real:.2f}, {abs(rho[0,1]):.2f}], "
              f"[{abs(rho[1,0]):.2f}, {rho[1,1].real:.2f}]]   whole chain still pure: {purity_total:.2f}")
    print("P(0) for the system is 0.70 at every stage; only the off-diagonal coherence moves outward.")


if __name__ == "__main__":
    main(quick=quick_flag())
