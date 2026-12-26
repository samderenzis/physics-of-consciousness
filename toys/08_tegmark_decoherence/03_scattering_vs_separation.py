"""Level 3 - decoherence rate versus superposition size and temperature.
Status: [Established] (labels as in the README's label table).

For a particle scattered by a thermal environment, the decoherence rate for
two positions a distance dx apart grows as (dx / lambda_th)^2 for small dx
and saturates at the total scattering rate gamma for dx >> lambda_th, where
    lambda_th = hbar / sqrt(2 m k T)
is the thermal de Broglie wavelength of the environment particles (Joos &
Zeh 1985; Schlosshauer 2007). The toy plots tau = 1/rate for water
molecules at 4, 77 and 310 K and marks the ~1 nm to 25 nm separations relevant
to tubulin and microtubules.

The saturated rate is an input, not a result. gamma = 1e13 per second is an
order-of-magnitude figure for collisions in liquid water, so the 1e-13 s this
toy reports at 1 nm is 1/gamma by construction, and it agrees with Tegmark's
1e-13 s for a microtubule kink because that is the number that went in. It
checks the saturation picture, not that figure. The 4 K and 77 K curves are
not liquid-water temperatures either; they show only how the rate scales with
lambda_th.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, HBAR, KB, U  # noqa: E402


def rate(dx, T, gamma, m=18 * U):
    lam = HBAR / np.sqrt(2 * m * KB * T)
    return gamma * np.minimum((dx / lam)**2, 1.0), lam


def main(quick=False):
    dx = np.logspace(-13, -6, 300)
    gamma0 = 1e13                     # collisions per second in liquid water at 310 K (order of magnitude)
    fig, ax = plt.subplots(figsize=(6.5, 4))
    for T in [4.0, 77.0, 310.0]:
        gamma = gamma0 * np.sqrt(T / 310.0)
        r, lam = rate(dx, T, gamma)
        ax.loglog(dx, 1 / r, label=f"T = {T:.0f} K (lambda_th = {lam*1e12:.0f} pm)")
        print(f"T = {T:5.0f} K: lambda_th = {lam*1e12:6.1f} pm; tau at 1 nm = {1/rate(1e-9, T, gamma)[0]:.1e} s, "
              f"at 0.1 pm = {1/rate(1e-13, T, gamma)[0]:.1e} s")
    lam310 = HBAR / np.sqrt(2 * 18 * U * KB * 310.0)
    print(f"at 310 K a 1 nm separation is {1e-9 / lam310:.0f} times lambda_th, so the rate has")
    print(f"saturated and tau = 1 / gamma = {1 / gamma0:.0e} s exactly. gamma = {gamma0:.0e} per second")
    print("is an order-of-magnitude input, so agreement with Tegmark's 1e-13 s for a microtubule")
    print("kink is by construction: this checks the saturation picture, not that figure.")
    ax.axvspan(1e-9, 2.5e-8, color="orange", alpha=0.2, label="tubulin to microtubule scale")
    ax.set(xlabel="superposition separation dx (m)", ylabel="decoherence time (s)", title="Scattering decoherence")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
