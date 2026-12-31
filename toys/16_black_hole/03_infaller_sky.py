"""Level 3 - what the falling mind sees: a tunnel only if it hovers.
Status: [Established] (labels as in the README's label table).

ESTABLISHED (ray tracing in Schwarzschild, units r_s = c = 1, GM = 1/2):
Light from the distant sky reaching radius r < 1.5 must have impact
parameter b < b_c = 3 sqrt(3) / 2. Its direction depends on how you move.
  * Hovering (static) observer, r > 1:
        sin(theta) = b sqrt(1 - 1/r) / r,  theta measured from straight up.
    Near the horizon the whole outside sky shrinks into a small, strongly
    blueshifted disc overhead: a bright light at the end of a dark tunnel.
  * Free-falling observer (from rest far away), any r > 0, including inside:
        x = sqrt( (1/r) (1 - (1 - 1/r) b^2 / r^2) )
        E = (1 + b^2 / r^3) / (1 + x)          (energy seen, 1 = unshifted)
        sin(theta) = (b / r) / E,   cos(theta) = -(E - 1) sqrt(r) / E
    The sky edge sits below the horizontal at the horizon (no tunnel); near
    the singularity every image except the one straight overhead is
    squeezed into a band around the horizontal (a ring, not a tunnel).
The toy prints the sky's angular edge and the blueshift for both observers
and checks that cos^2 + sin^2 = 1 for the free-fall formulas.

DERIVED HERE (what the tunnel costs a body):
  * Holding station at r = x r_s needs proper acceleration
        a = c^4 / (4 G M x^2 sqrt(1 - 1/x)),
    so the smallest hole for which that stays within a given tolerance is
    M = c^4 / (4 G a x^2 sqrt(1 - 1/x)).
  * The proper height above any horizon at which the vacuum reads
    temperature T is rho = hbar c / (2 pi kB T), with pull a = c^2 / rho.
    The mass cancels: near-horizon physics is Rindler.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, C, G, HBAR, KB, QE  # noqa: E402

BC = 1.5 * np.sqrt(3)
M_SUN = 1.98847e30
G_EARTH = 9.80665
G_STAPP = 46.0            # g, the most a person is recorded as taking (NASA history, part IV)
T_BODY = 310.0            # K
T_BOND = QE / KB          # K, one electronvolt


def freefall(r, b):
    f = 1 - 1 / r
    x = np.sqrt(np.clip((1 / r) * (1 - f * b**2 / r**2), 0, None))
    E = (1 + b**2 / r**3) / (1 + x)
    s, c = (b / r) / E, -(E - 1) * np.sqrt(r) / E
    return np.degrees(np.arctan2(s, c)), E, s**2 + c**2


def hover_accel(x, M):
    """Proper acceleration needed to hold station at r = x r_s, in m/s^2."""
    return C ** 4 / (4.0 * G * M * x ** 2 * np.sqrt(1.0 - 1.0 / x))


def mass_for_limit(x, g_limit):
    """Smallest hole, in solar masses, for which hovering at x r_s stays within g_limit."""
    return C ** 4 / (4.0 * G * g_limit * G_EARTH * x ** 2 * np.sqrt(1.0 - 1.0 / x)) / M_SUN


def unruh_height(T):
    """Proper height above any horizon at which the vacuum reads temperature T, and its pull."""
    rho = HBAR * C / (2.0 * np.pi * KB * T)
    return rho, C ** 2 / rho / G_EARTH, rho / C


def price_block():
    """What it costs a body to be where the tunnel is."""
    print("\nThe price of hovering (proper acceleration to hold station)")
    for x, deg in ((1.5, 90.0), (1.1, 45.4), (1.01, 14.8), (1.0001, 1.5)):
        a10 = hover_accel(x, 10 * M_SUN) / G_EARTH
        print(f"  r = {x:<8} sky {deg:5.1f} deg   10 Msun needs {a10:10.3g} g"
              f"   within {G_STAPP:.0f} g only if M >= {mass_for_limit(x, G_STAPP):10.4g} Msun")
    need = mass_for_limit(1.01, G_STAPP)
    print(f"  A 14.8 deg disc overhead, the view that looks like the reported tunnel, needs")
    print(f"  {need:.3g} Msun before a body could be held there. M87*, whose mass is measured")
    print(f"  and not inferred from line widths, is 6.5e9 Msun: short by a factor of {need / 6.5e9:.0f}.")
    print(f"  The largest masses claimed for any hole are of order 1e11 Msun, still short by")
    print(f"  about {need / 1e11:.0f}. So no hole known is big enough for a person to hover where the")
    print("  tunnel appears, and the shortfall is in mass, not in engineering.")

    print("\nHow close a body can get before the vacuum itself is hot (mass cancels)")
    print("  rho = hbar c / (2 pi kB T) and a = c^2 / rho, the same above every horizon,")
    print("  because near-horizon physics is Rindler and the mass has dropped out.")
    for label, T in (("body heat, 310 K", T_BODY), ("one electronvolt", T_BOND)):
        rho, ag, dt = unruh_height(T)
        print(f"  {label:20s} rho {rho:10.4g} m   pull {ag:10.3g} g   crossed, if dropped from rest there, in {dt:9.3g} s")
    print("  A neuron's cell body is 10 to 25 um, so the layer where the vacuum is as warm as")
    print("  the body is a tenth of one cell thick, and the layer that breaks a bond is 31 nm,")
    print("  about a synaptic cleft. Dropped from rest at its top, a body crosses the first in")
    print("  3.9 fs; one falling from far away crosses it far faster still. Whether the")
    print("  horizon is smooth or a firewall therefore cannot change an experience: a synaptic")
    print(f"  delay of 1 ms is {1.0e-3 / unruh_height(T_BODY)[2]:.2g} crossings of the body-heat layer and")
    print(f"  {1.0e-3 / unruh_height(T_BOND)[2]:.2g} of the bond-breaking one. The difference is real, and it is")
    print("  in the information, not in anything anyone could feel.")


def main(quick=False):
    print("hovering observer (sky = disc of half-angle theta_edge around straight up):")
    for r in (1.5, 1.1, 1.01, 1.0001):
        th = np.degrees(np.arcsin(min(1.0, BC * np.sqrt(1 - 1 / r) / r)))
        print(f"  r = {r:<7} sky edge {th:6.2f} deg   blueshift of overhead light x{1 / np.sqrt(1 - 1 / r):.1f}")
    print("free-falling observer:")
    worst = 0.0
    for r in (1.5, 1.0, 0.5, 0.1, 0.01, 0.001):
        th_e, E_e, n1 = freefall(r, BC)
        th_h, E_h, n2 = freefall(r, BC / 2)
        worst = max(worst, abs(n1 - 1), abs(n2 - 1))
        print(f"  r = {r:<6} sky edge at {th_e:6.1f} deg (shift x{E_e:7.3g}); image with b = b_c/2 at {th_h:6.1f} deg")
    # Roundoff again, machine-dependent; see the note in toy 18.2.
    assert worst < 1e-12, f"sin^2 + cos^2 should be 1; the worst was {worst:.1e}"
    print("  check: max |sin^2 + cos^2 - 1| < 1e-12")
    print("hovering near the horizon gives a tunnel with a bright light overhead; falling freely does not.")

    price_block()

    n = 60 if quick else 300
    fig, ax = plt.subplots(1, 3, figsize=(16, 4))
    rs = np.linspace(1.0005, 1.5, n)
    ax[0].plot(rs, np.degrees(np.arcsin(np.clip(BC * np.sqrt(1 - 1 / rs) / rs, 0, 1))), label="hovering")
    rf = np.logspace(-3, np.log10(1.5), n)
    ax[0].plot(rf, freefall(rf, BC)[0], label="free fall")
    ax[0].axvline(1, color="k", ls=":", lw=0.8)
    ax[0].set(xscale="log", xlabel="r / r_s", ylabel="sky edge from zenith (deg)",
              title="How much of the view is outside sky")
    ax[0].legend()
    for r in (1.0, 0.1, 0.01):
        b = np.linspace(0, BC, n)
        ax[1].plot(b / BC, freefall(r, b)[0], label=f"free fall, r = {r}")
    ax[1].axhline(90, color="k", ls=":", lw=0.8)
    ax[1].set(xlabel="impact parameter b / b_c", ylabel="apparent angle from zenith (deg)",
              title="Sky images collapse into a band near r = 0")
    ax[1].legend()
    xs = np.linspace(1.002, 2.0, n)
    for m, lab in ((10.0, "10 Msun"), (4.3e6, "Sgr A*"), (6.6e10, "TON 618")):
        ax[2].plot(xs, hover_accel(xs, m * M_SUN) / G_EARTH, label=lab)
    ax[2].axhline(G_STAPP, color="k", ls=":", lw=0.9, label=f"{G_STAPP:.0f} g, the human record")
    ax[2].axvline(1.01, color="0.6", ls="--", lw=0.8, label="tunnel: 14.8 deg disc")
    ax[2].set(yscale="log", xlabel="r / r_s", ylabel="acceleration to hover (g)",
              title="What it costs to stay where the tunnel is")
    ax[2].legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
