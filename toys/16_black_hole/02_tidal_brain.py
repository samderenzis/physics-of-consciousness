"""Level 2 - tidal stretching of a body and brain, and the time left to think.
Status: [Established] (labels as in the README's label table).

ESTABLISHED (geodesic deviation in Schwarzschild, radial free fall):
  * radial stretch gradient    k(r) = 2 G M / r^3        (s^-2)
  * sideways squeeze gradient  G M / r^3
    so two points a distance L apart along the fall separate at k L.
  * for a fall from rest far away, the proper time left before the
    singularity once the gradient has reached k is
                               tau_left = (2/3) / sqrt(k)
    and this does NOT depend on the black hole's mass.
  * a column of tissue of length L and density rho, free at both ends,
    carries at its middle the stress needed to hold back half of itself:
                               sigma = rho k L^2 / 8
    (the integral of rho k x from 0 to L/2 over the cross-section).

THRESHOLDS FROM THE INJURY LITERATURE (settled in the fourth review; was open check 6):
  * Bain & Meaney (2000) stretched the optic nerve of the guinea pig in vivo and
    fitted Lagrangian strain thresholds for white-matter injury:
        electrophysiological impairment  0.13 conservative, 0.18 optimal, 0.28 liberal
        morphological damage             0.14 conservative, 0.21 optimal, 0.34 liberal
    This toy uses 0.13 (first measured loss of nerve function), 0.18 (optimal
    impairment) and 0.34 (liberal morphological damage).
  * Budday et al. (2017) measured human brain tissue in shear, compression and
    tension and fitted a shear modulus of 0.4 to 1.4 kPa. For an incompressible
    solid E = 3 G_shear, so E = 1.2 to 4.2 kPa; this toy reports the whole band
    and uses the midpoint for the single-number entries.
  * strain follows from the stress above: eps = sigma / E, so the gradient that
    reaches a given strain is   k = 8 E eps / (rho L^2).
  Neither paper measures a brain in free fall, and the column is a model of a
  brain, not a brain; see the limits line for this toy.

DERIVED HERE (the one threshold with no literature value):
  * "felt": a 1 g difference across a 1.8 m body. The toy converts it to the
    pull at the waist in newtons and compares it with the body's own weight, so
    the reader can judge the sensation instead of taking a number on trust.

The toy finds, for each black hole, where each threshold is crossed (inside or
outside the horizon), the minimum mass for an unharmed crossing, and the
universal time left between each threshold and the singularity, compared with
the ~0.3 s that conscious access takes (section 5).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import C, G, np, plt, savefig  # noqa: E402

M_SUN = 1.98847e30
G0 = 9.80665

# Tissue and body figures.
RHO = 1040.0            # kg/m^3, brain tissue
L_BRAIN = 0.15          # m, front to back
L_BODY = 1.8            # m, head to foot
A_WAIST = 0.07          # m^2, trunk cross-section
M_BODY = 70.0           # kg

# Budday et al. (2017): shear modulus 0.4 to 1.4 kPa; E = 3 G_shear.
E_LOW, E_HIGH = 3 * 400.0, 3 * 1400.0
E_MID = 0.5 * (E_LOW + E_HIGH)

# Bain & Meaney (2000): Lagrangian strain thresholds.
STRAINS = {"first impairment (eps 0.13)": 0.13,
           "optimal impairment (eps 0.18)": 0.18,
           "morphological damage (eps 0.34)": 0.34}


def k_for_strain(eps, E=E_MID, rho=RHO, L=L_BRAIN):
    """Tidal gradient at which a free tissue column of length L reaches strain eps."""
    return 8 * E * eps / (rho * L**2)


def strain_at(k, E=E_MID, rho=RHO, L=L_BRAIN):
    """Inverse of k_for_strain: the strain a column reaches at gradient k."""
    return rho * k * L**2 / (8 * E)


def tau_left(k):
    """Proper time from gradient k to the singularity, any mass (2/3)/sqrt(k)."""
    return 2 / 3 / np.sqrt(k)


def waist_pull(k=G0 / L_BODY, rho=RHO, L=L_BODY, area=A_WAIST):
    """Tension at the middle of a falling body, in newtons, at gradient k."""
    return rho * area * k * L**2 / 8


def main(quick=False):
    # The two conversions must invert each other.
    assert abs(strain_at(k_for_strain(0.18)) - 0.18) < 1e-12

    k_felt = G0 / L_BODY
    pull = waist_pull()
    print("DERIVED HERE - the 'felt' threshold")
    print(f"  1 g across a {L_BODY:.1f} m body is k = {k_felt:.2f} s^-2.")
    print(f"  The pull at the waist is {pull:.0f} N, {pull / (M_BODY * G0) * 100:.0f} % of a "
          f"{M_BODY:.0f} kg body's weight on Earth,")
    print("  so this stage is a hard tug, not a subtle one. No injury paper is cited for it.")
    print(f"  Time left to the singularity from here: {tau_left(k_felt) * 1e3:.0f} ms.")
    print()

    print("FROM THE INJURY LITERATURE - brain tissue thresholds")
    print(f"  E = 3 x shear modulus = {E_LOW / 1e3:.1f} to {E_HIGH / 1e3:.1f} kPa "
          f"(Budday et al. 2017), midpoint {E_MID / 1e3:.2f} kPa")
    print(f"  {'threshold':32s} {'k (s^-2)':>18s} {'stress (Pa)':>12s} {'time left':>11s}")
    for name, eps in STRAINS.items():
        k_lo, k_mid, k_hi = (k_for_strain(eps, E) for E in (E_LOW, E_MID, E_HIGH))
        sigma = RHO * k_mid * L_BRAIN**2 / 8
        print(f"  {name:32s} {k_mid:7.0f} ({k_lo:3.0f} to {k_hi:4.0f}) {sigma:12.0f} "
              f"{tau_left(k_mid) * 1e3:8.1f} ms")
    k_first = k_for_strain(STRAINS["first impairment (eps 0.13)"])
    k_last = k_for_strain(STRAINS["morphological damage (eps 0.34)"])
    finale = (tau_left(k_first) - tau_left(k_last)) * 1e3
    print(f"  The whole tidal finale, first impairment to morphological damage, lasts "
          f"{finale:.0f} ms,")
    print(f"  against the ~300 ms that conscious access takes (section 5): a factor of "
          f"{300 / finale:.0f} too short.")
    print("  Earlier drafts put the finale at 290 ms, from an unsourced 1 g threshold;")
    print("  the sourced thresholds make it shorter, which only strengthens the point.")
    print()

    # Minimum mass for a crossing at each threshold: k(r_s) = c^6 / (4 G^2 M^2).
    print("Smallest hole whose horizon is still below each threshold")
    for name, k in [("felt (derived here)", k_felt)] + [
            (n, k_for_strain(e)) for n, e in STRAINS.items()]:
        m_min = C**3 / (2 * G * np.sqrt(k)) / M_SUN
        print(f"  {name:32s} M > {m_min:9.3g} Msun")
    print()

    holes = {"10 Msun": 10, "Sgr A*": 4.3e6, "M87*": 6.5e9}
    for hname, m in holes.items():
        M = m * M_SUN
        rs = 2 * G * M / C**2
        parts = []
        for name, k in [("felt", k_felt)] + [(n.split(" (")[0], k_for_strain(e))
                                            for n, e in STRAINS.items()]:
            r = (2 * G * M / k) ** (1 / 3)
            parts.append(f"{name} at {r / rs:.3g} r_s ({'outside' if r > rs else 'inside'})")
        print(f"{hname:8s} k(horizon) = {2 * G * M / rs**3:9.3g} s^-2")
        print("         " + "; ".join(parts))
    print()
    print("A 10 Msun hole tears the brain apart about 85 r_s outside its horizon. Crossing")
    print("with the brain working needs an intermediate-mass hole of a few thousand Msun,")
    print("and crossing without feeling the tides at all needs some 4 x 10^4 Msun.")

    ms = np.logspace(0, 11, 200)
    M = ms * M_SUN
    rs = 2 * G * M / C**2
    lines = [("felt (derived here)", k_felt)] + [(n, k_for_strain(e)) for n, e in STRAINS.items()]
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    ax[0].loglog(ms, 2 * G * M / rs**3, label="gradient at the horizon")
    for name, k in lines:
        ax[0].axhline(k, ls=":", lw=0.9, label=name)
    ax[0].fill_between(ms, k_for_strain(0.13, E_LOW), k_for_strain(0.34, E_HIGH),
                       color="0.8", alpha=0.4, label="injury band (modulus range)")
    ax[0].set(xlabel="black hole mass (Msun)", ylabel="k (s^-2)",
              title="Tidal gradient at the horizon")
    ax[0].legend(fontsize=7)
    tau_in = 2 / 3 * rs / C
    for name, k in lines:
        ax[1].loglog(ms, np.clip(tau_in - tau_left(k), 1e-6, None),
                     label=f"intact past {name.split(' (')[0]}")
    ax[1].loglog(ms, tau_in, "k", lw=0.8, label="horizon to singularity")
    ax[1].set(xlabel="black hole mass (Msun)", ylabel="proper time inside (s)",
              title="Time inside before each threshold", ylim=(1e-5, None))
    ax[1].legend(fontsize=7)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
