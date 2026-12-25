"""Level 5 - a consciousness-weighted collapse model (after Chalmers & McQueen 2021).
Status: [Speculative] (labels as in the README's label table).

A two-state system stands in for a brain that can be in one of two conscious
states. It is driven between them at Rabi frequency Omega and also undergoes
continuous collapse (Lindblad dephasing) in the basis of conscious states at
rate gamma = lambda * (Delta Phi)^2, where Delta Phi is how different the two
states are in integrated information. The density matrix obeys
    d rho / dt = -i [H, rho] + gamma (sz rho sz - rho)
Small Delta Phi: normal oscillation, superpositions survive. Large Delta Phi:
Zeno freezing, the transition is suppressed. For gamma >> Omega the populations
obey a rate equation dp/dt = W (1 - 2p) with W = Omega^2 / (4 gamma) per
direction (coherences decay at 2 gamma), so the population difference decays
at 2W = Omega^2 / (2 gamma) and P = 0.25 is reached at t = 2 gamma ln2 / Omega^2.
The estimate is printed only where it applies (gamma >= 2 Omega).
The model's free parameter lambda is what an experiment would have to fix.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

SX = np.array([[0, 1], [1, 0]], complex)
SZ = np.array([[1, 0], [0, -1]], complex)


def evolve(gamma, omega=1.0, t_max=30.0, dt=0.01):
    H = 0.5 * omega * SX
    rho = np.array([[1, 0], [0, 0]], complex)
    def f(r):
        return -1j * (H @ r - r @ H) + gamma * (SZ @ r @ SZ - r)
    ts, p1, coh = [], [], []
    for k in range(int(t_max / dt)):
        k1 = f(rho); k2 = f(rho + dt / 2 * k1); k3 = f(rho + dt / 2 * k2); k4 = f(rho + dt * k3)
        rho = rho + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        ts.append((k + 1) * dt); p1.append(rho[1, 1].real); coh.append(abs(rho[0, 1]))
    return np.array(ts), np.array(p1), np.array(coh)


def main(quick=False):
    lam = 1.0
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    for dphi in [0.0, 0.5, 1.5, 4.0]:
        gamma = lam * dphi**2
        t, p1, coh = evolve(gamma, t_max=15 if quick else 30)
        reach = t[np.argmax(p1 >= 0.25)] if np.any(p1 >= 0.25) else np.inf
        omega = 1.0
        # t = ln2 / (2W), W = Omega^2 / (4 gamma); valid only when gamma >> Omega
        zeno = f"{2 * gamma * np.log(2) / omega**2:5.2f}" if gamma >= 2 * omega else "  n/a"
        print(f"Delta Phi = {dphi:3.1f}  gamma = {gamma:5.2f}: first reaches P = 0.25 at t = {reach:5.2f}"
              f" (Zeno estimate {zeno}); max coherence after t=5: {coh[t > 5].max():.3f}")
        ax[0].plot(t, p1, label=f"Delta Phi = {dphi}")
        ax[1].plot(t, coh, label=f"Delta Phi = {dphi}")
    print("Zeno estimate shown only for gamma >= 2 Omega; below that the rate-equation picture fails.")
    ax[0].set(xlabel="time (1/Omega)", ylabel="P(second conscious state)", title="Transitions")
    ax[1].set(xlabel="time (1/Omega)", ylabel="|rho_01| (superposition)", title="Superposition survival")
    ax[0].legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
