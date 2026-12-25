"""Level 5 - the quantum factorization problem (Tegmark 2015).
Status: [Speculative] (labels as in the README's label table).

Given only a Hamiltonian on a 4-dimensional Hilbert space, how do we know it
describes two subsystems? The toy builds H = H_A (x) I + I (x) H_B + eps V
(weak interaction) and measures, for any choice of tensor-product split,
    interaction share = ||H - (local part)|| / ||H - trace part||,
where the local part is the projection onto operators of the form
X (x) I + I (x) Y. Re-splitting the same H with random unitaries U makes the
interaction share large; only special splits make the parts nearly
independent. Tegmark's question is why the world (and observers) come
factorised this way; this toy shows the question is real.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402

PAULI = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]


def interaction_share(H):
    coeffs = np.array([[np.trace(np.kron(P, Q) @ H).real / 4 for Q in PAULI] for P in PAULI])
    local = np.sum(coeffs[1:, 0]**2) + np.sum(coeffs[0, 1:]**2)
    inter = np.sum(coeffs[1:, 1:]**2)
    return np.sqrt(inter / (local + inter))


def haar(gen, d=4):
    Z = (gen.normal(size=(d, d)) + 1j * gen.normal(size=(d, d))) / np.sqrt(2)
    Q, R = np.linalg.qr(Z)
    return Q * (np.diag(R) / np.abs(np.diag(R)))


def main(quick=False):
    gen = rng(45)
    HA = np.diag([0.0, 1.0])
    HB = np.diag([0.0, 1.7])
    V = np.kron(PAULI[1], PAULI[1])
    eps = 0.05
    H = np.kron(HA, np.eye(2)) + np.kron(np.eye(2), HB) + eps * V
    base = interaction_share(H)
    shares = []
    for _ in range(500 if quick else 5000):
        U = haar(gen)
        shares.append(interaction_share(U.conj().T @ H @ U))
    shares = np.array(shares)
    print(f"interaction share in the natural split: {base:.3f}")
    print(f"random re-splits: median {np.median(shares):.3f}, min {shares.min():.3f}, "
          f"fraction below 0.1: {np.mean(shares < 0.1):.4f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.hist(shares, bins=50)
    ax.axvline(base, color="r", label="natural split")
    ax.set(xlabel="interaction share", ylabel="count", title="Same Hamiltonian, different subsystem splits")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
