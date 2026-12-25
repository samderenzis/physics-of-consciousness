"""Level 3 - the radical-pair compass: a quantum effect in a warm animal.
Status: [Established] (labels as in the README's label table).

Two electron spins (a radical pair, e.g. in cryptochrome) start in a singlet.
Electron 1 also feels an anisotropic hyperfine coupling to one spin-1/2
nucleus; both feel the Earth's field B = 50 uT at angle theta. The pair
recombines (singlet channel) at rate k = 1e6 /s. The singlet yield is
    Phi_S = (1/M) sum_mn |<m|P_S|n>|^2 k^2 / (k^2 + (w_m - w_n)^2),
over Hamiltonian eigenstates (Timmel et al. 1998; Hore & Mouritsen 2016),
with M = 2 nuclear states. Because the hyperfine coupling is anisotropic,
the yield depends on field direction: a chemical compass. The toy prints
the yield versus angle and its anisotropy. This is quantum biology that is
well supported in birds; it says nothing directly about consciousness.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

GAMMA = 1.76e11           # electron gyromagnetic ratio, rad/s/T
SX = np.array([[0, 1], [1, 0]]) / 2
SY = np.array([[0, -1j], [1j, 0]]) / 2
SZ = np.array([[1, 0], [0, -1]]) / 2
I2 = np.eye(2)


def op(a, pos):
    mats = [I2, I2, I2]
    mats[pos] = a
    return np.kron(np.kron(mats[0], mats[1]), mats[2])


def singlet_yield(theta, B=50e-6, A=(0.0, 0.0, 1.0e-3), k=1e6):
    S1 = [op(s, 0) for s in (SX, SY, SZ)]
    S2 = [op(s, 1) for s in (SX, SY, SZ)]
    I = [op(s, 2) for s in (SX, SY, SZ)]
    b = np.array([np.sin(theta), 0, np.cos(theta)])
    H = GAMMA * B * sum(b[i] * (S1[i] + S2[i]) for i in range(3))
    H = H + GAMMA * sum(A[i] * S1[i] @ I[i] for i in range(3))
    PS = 0.25 * np.eye(8) - sum(S1[i] @ S2[i] for i in range(3))
    w, V = np.linalg.eigh(H)
    P = V.conj().T @ PS @ V
    dw = np.subtract.outer(w, w)
    return float(np.real(np.sum(np.abs(P)**2 * k**2 / (k**2 + dw**2))) / 2)


def main(quick=False):
    th = np.linspace(0, np.pi, 19 if quick else 91)
    y = np.array([singlet_yield(t) for t in th])
    for t, v in list(zip(th, y))[:: max(1, len(th) // 6)]:
        print(f"field angle {np.degrees(t):5.1f} deg: singlet yield {v:.4f}")
    print(f"anisotropy (max - min) = {y.max() - y.min():.4f}; yield without field = {singlet_yield(0, B=0):.4f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(np.degrees(th), y)
    ax.set(xlabel="angle between Earth's field and hyperfine axis (deg)", ylabel="singlet yield",
           title="Radical-pair compass (50 uT)")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
