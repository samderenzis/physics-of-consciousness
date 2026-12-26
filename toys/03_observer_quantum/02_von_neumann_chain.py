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


def reduced(psi, n, keep):
    """Reduced density matrix on the qubits listed in keep."""
    t = psi.reshape([2] * n)
    traced = tuple(i for i in range(n) if i not in keep)
    r = np.tensordot(t, t.conj(), axes=(traced, traced))
    return r.reshape(2**len(keep), 2**len(keep))


def vn_bits(rho):
    """von Neumann entropy in bits."""
    w = np.linalg.eigvalsh(rho)
    w = w[w > 1e-12]
    s = -(w * np.log2(w)).sum()
    return float(s) if s > 0 else 0.0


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
        s_sys = vn_bits(reduced(state, n, (0,)))
        s_app = vn_bits(reduced(state, n, (1,)))
        s_pair = vn_bits(reduced(state, n, (0, 1)))
        print(f"{label:24s} system rho = [[{rho[0,0].real:.2f}, {abs(rho[0,1]):.2f}], "
              f"[{abs(rho[1,0]):.2f}, {rho[1,1].real:.2f}]]   S(system) = {s_sys:.2f} bits"
              f"   I(system;apparatus) = {s_sys + s_app - s_pair:.2f} bits")
    print("P(0) for the system is 0.70 at every stage; only the off-diagonal coherence moves outward.")
    print("S(system) goes from 0 to 0.88 bits when the apparatus entangles, and stays there.")
    print("I(system;apparatus) falls from 1.76 to 0.88 bits when the observer entangles: the")
    print("coherence has moved outward and only the classical correlation is left behind.")
    print("Until v1.8.2 this toy printed the whole chain's purity here. That is |<psi|psi>|^2,")
    print("which is 1 for any normalised state, so it read as a result and was an identity.")


if __name__ == "__main__":
    main(quick=quick_flag())
