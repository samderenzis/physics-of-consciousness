"""Level 1 - the Born rule, sampled, and QBism's rewriting of it as a coherence rule.
Status: [Established] (labels as in the README's label table).

Part 1 samples measurements of a qubit and shows frequencies approach
|<k|psi>|^2. Part 2 checks QBism's "urgleichung" numerically: with a
tetrahedral SIC measurement H for a qubit (d = 2), the probability of any
other measurement outcome D_j obeys
    P(D_j) = sum_i [ (d + 1) P(H_i) - 1/d ] P(D_j | H_i)
which QBists read as a consistency rule on an agent's beliefs, not a law of
the world. Both sides are computed and agree to machine precision.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, rng, quick_flag  # noqa: E402

SX = np.array([[0, 1], [1, 0]], complex)
SY = np.array([[0, -1j], [1j, 0]])
SZ = np.array([[1, 0], [0, -1]], complex)
I2 = np.eye(2)


def projector(n):
    return 0.5 * (I2 + n[0] * SX + n[1] * SY + n[2] * SZ)


def main(quick=False):
    gen = rng(6)
    theta = 1.1
    psi = np.array([np.cos(theta / 2), np.sin(theta / 2)])
    p0 = abs(psi[0])**2
    for n in [10, 100, 1000, 10000] + ([] if quick else [100000]):
        freq = (gen.random(n) < p0).mean()
        print(f"N = {n:6d}: frequency of 0 = {freq:.4f}  (Born rule {p0:.4f})")

    tet = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)
    H = [projector(n) / 2 for n in tet]                         # SIC POVM, sums to I
    v = gen.normal(size=3)
    rho = projector(0.8 * v / np.linalg.norm(v))                # a mixed state, Bloch length 0.8
    u = np.linalg.qr(gen.normal(size=(2, 2)) + 1j * gen.normal(size=(2, 2)))[0]
    D = [np.outer(u[:, j], u[:, j].conj()) for j in range(2)]   # arbitrary von Neumann measurement
    d = 2
    pH = np.array([np.trace(rho @ h).real for h in H])
    for j in range(2):
        direct = np.trace(rho @ D[j]).real
        cond = np.array([np.trace(2 * h @ D[j]).real for h in H])  # P(D_j | H_i): post-state = 2 H_i
        qbism = np.sum(((d + 1) * pH - 1 / d) * cond)
        print(f"P(D_{j}): Born rule {direct:.6f}   urgleichung {qbism:.6f}")


if __name__ == "__main__":
    main(quick=quick_flag())
