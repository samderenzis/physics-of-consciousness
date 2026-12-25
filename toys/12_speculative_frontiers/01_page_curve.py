"""Level 1 - the Page curve: where a black hole's information goes.
Status: [Established] (labels as in the README's label table).

Model the black hole plus its radiation as a random pure state of N qubits.
After k qubits have been emitted, the entanglement entropy of the radiation
is, for a Haar-random state, close to min(k, N - k) bits (Page 1993). It
rises, peaks at the "Page time" k = N/2, then falls to zero, as unitarity
requires. The toy computes the exact entropy for random states with N = 10
qubits and compares it with Hawking's monotonic rise. Recent gravity
calculations ("islands", 2019-2020) reproduce the Page curve, the strongest
sign yet that spacetime geometry and quantum information are tied together.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def ent_entropy(psi, k, N):
    M = psi.reshape(2**k, 2**(N - k))
    s = np.linalg.svd(M, compute_uv=False)**2
    s = s[s > 1e-15]
    return -np.sum(s * np.log2(s))


def main(quick=False):
    gen = rng(81)
    N = 8 if quick else 10
    reps = 3 if quick else 10
    ks = np.arange(N + 1)
    S = np.zeros(len(ks))
    for _ in range(reps):
        psi = gen.normal(size=2**N) + 1j * gen.normal(size=2**N)
        psi /= np.linalg.norm(psi)
        S += [ent_entropy(psi, k, N) for k in ks]
    S /= reps
    for k, s in zip(ks, S):
        print(f"emitted {k:2d} of {N}: S(radiation) = {s:.2f} bits (min(k, N-k) = {min(k, N - k)})")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(ks, S, "o-", label="random pure state (Page curve)")
    ax.plot(ks, ks, "k--", label="Hawking: keeps rising")
    ax.set(xlabel="qubits radiated", ylabel="entropy of radiation (bits)", title="Page curve")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
