"""Level 5 - two percepts compete for one field; a tuned external pulse flips the winner.
Status: [Contested] (labels as in the README's label table).

Two assemblies (40 Hz and 46 Hz) each hold a coherence level a_i in [0, 1].
Because there is one brain field, each assembly's coherence is supported by
itself and suppressed by the other's share of the field (winner-take-all):
    tau da_i/dt = -a_i + S( I_i + w a_i - v a_j + u_i(t) ),   S = logistic
An external field pulse acts on assembly B only to the extent that it is
resonant with B's frequency and in phase with B's oscillation:
    u_B = P exp(-(f_p - f_B)^2 / 2 s^2) cos(phase)
The heat map shows which percept holds the field after a pulse, across pulse
frequency and phase. CEMI predicts this frequency- and phase-selectivity;
a purely synaptic account predicts no dependence on the field's phase.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def logistic(x):
    return 1 / (1 + np.exp(-x))


def run(f_p, phase, P=15.0, t_max=1.0, dt=1e-3, tau=0.02, w=6.0, v=8.0, s=2.0, fB=46.0):
    """Vectorised over arrays f_p, phase (same shape). Returns trace (steps, ..., 2)."""
    f_p, phase = np.broadcast_arrays(np.asarray(f_p, float), np.asarray(phase, float))
    a = np.zeros(f_p.shape + (2,))
    a[..., 0], a[..., 1] = 0.9, 0.1           # A (40 Hz) starts dominant
    gain = P * np.exp(-(f_p - fB)**2 / (2 * s**2)) * np.cos(phase)
    trace = []
    for k in range(int(t_max / dt)):
        t = k * dt
        u = np.zeros_like(a)
        if 0.3 <= t < 0.4:
            u[..., 1] = gain
        inp = -2.0 + w * a - v * a[..., ::-1] + u
        a = a + dt / tau * (-a + logistic(inp))
        trace.append(a.copy())
    return np.array(trace)


def main(quick=False):
    n = 25 if quick else 50
    freqs = np.linspace(36, 56, n)
    phases = np.linspace(-np.pi, np.pi, n)
    F, PH = np.meshgrid(freqs, phases)
    final = run(F, PH)[-1]
    winner = final[..., 1] - final[..., 0]
    tr0 = run(46.0, np.pi)                   # anti-phase pulse: no flip
    tr1 = run(46.0, 0.0)                     # in-phase, resonant pulse: flip
    print(f"resonant in-phase pulse : final coherence A = {tr1[-1,0]:.2f}, B = {tr1[-1,1]:.2f}")
    print(f"resonant anti-phase     : final coherence A = {tr0[-1,0]:.2f}, B = {tr0[-1,1]:.2f}")
    print(f"off-resonant (38 Hz)    : final B = {run(38.0, 0.0)[-1,1]:.2f}")
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    t = np.arange(len(tr1)) * 1e-3
    ax[0].plot(t, tr1[:, 0], label="A (40 Hz), in-phase pulse")
    ax[0].plot(t, tr1[:, 1], label="B (46 Hz), in-phase pulse")
    ax[0].plot(t, tr0[:, 1], "--", label="B, anti-phase pulse")
    ax[0].axvspan(0.3, 0.4, color="gray", alpha=0.2)
    ax[0].set(xlabel="time (s)", ylabel="assembly coherence", title="Which percept holds the field")
    ax[0].legend(fontsize=8)
    im = ax[1].imshow(winner, origin="lower", aspect="auto", cmap="coolwarm",
                      extent=[freqs[0], freqs[-1], -180, 180])
    ax[1].set(xlabel="pulse frequency (Hz)", ylabel="pulse phase (deg)", title="Final winner (red = B)")
    fig.colorbar(im, ax=ax[1], label="B - A coherence")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
