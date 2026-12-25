"""Level 4 - opening the throat as brain coupling fails, and subjective time.
Status: [Proposed here] (labels as in the README's label table).

PROPOSED FRAMEWORK, postulates P2, P3 and P6:
  * the brain couples experience to its local region with strength kappa;
  * below a critical kappa_c the throat opens, with radius
        b(kappa) = b0 sqrt( max(0, 1 - kappa / kappa_c) )
    (the generic form near a continuous transition);
  * subjective time runs at rate 1 / N(rho) relative to clock time, with
        N(rho) = R^2 / (R^2 + l^2),  R^2 = rho^2 + b^2,
    so time stretches near the throat (reports of "timelessness").
kappa(t) is taken from the oxygen curve of toy 14/05 (kappa = oxygen
fraction), so the onset is tied to physiology. The toy prints onset time,
throat size and clock versus subjective duration of the passage. The
parameters b0, kappa_c and l are free and must be fitted; the shapes are
the prediction.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def main(quick=False):
    b0, kappa_c, ell, v = 1.0, 0.6, 1.0, 0.5
    dt = 0.01 if quick else 0.002
    t = np.arange(0, 40, dt)
    kappa = np.exp(-t / 7.0)
    b = b0 * np.sqrt(np.clip(1 - kappa / kappa_c, 0, None))
    onset = t[np.argmax(b > 0)]
    print(f"throat opens when kappa < {kappa_c}: at t = {onset:.1f} s after arrest; b reaches "
          f"{b[np.argmin(abs(t - 10))]:.2f} by 10 s and {b[-1]:.2f} by 40 s")
    rho = np.where(t >= onset, -5 + v * (t - onset), -5)
    R2 = rho**2 + b**2
    N = np.where(t >= onset, R2 / (R2 + ell**2), 1.0)
    subj = np.cumsum(dt / N)
    passage = (t >= onset) & (rho <= 5)
    clock = passage.sum() * dt
    subjective = np.sum(dt / N[passage])
    print(f"passage from rho = -5 to +5: clock time {clock:.1f} s, subjective time {subjective:.1f} s "
          f"(x{subjective/clock:.1f})")
    print(f"peak time stretch at the throat: x{1 / N[passage].min():.1f}")
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    ax[0].plot(t, kappa, label="coupling kappa")
    ax[0].plot(t, b, label="throat radius b")
    ax[0].axhline(kappa_c, color="k", ls=":", lw=0.8)
    ax[0].set(xlabel="time after arrest (s)", title="Throat opens below kappa_c")
    ax[0].legend()
    ax[1].plot(t, subj, label="subjective time")
    ax[1].plot(t, t, "k:", label="clock time")
    ax[1].set(xlabel="clock time (s)", ylabel="subjective time (s)", title="Time stretches near the throat")
    ax[1].legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
