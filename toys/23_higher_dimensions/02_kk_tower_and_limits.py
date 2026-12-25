"""Level 2 - extra dimensions in real physics: how big they could be and what can cross.
Status: [Established] (labels as in the README's label table).

In braneworld models (Arkani-Hamed, Dimopoulos and Dvali 1998, "ADD") the
particles and forces of the Standard Model are stuck to our 3-D brane and
only gravity spreads into n extra dimensions of size R. The weakness of
gravity is then set by M_Pl^2 ~ M_*^(n+2) R^n (order of magnitude, reduced
Planck mass, numerical factors dropped), where M_* is the true scale of
gravity. The toy prints R for M_* = 1 TeV and n = 1 to 6, the mass of the
first Kaluza-Klein (KK) graviton hbar/(R c), and the short-range correction
to Newton's law V = -G M m / r (1 + alpha e^(-r/R)) with alpha = 8n/3 for a
torus. It compares R with a short-range gravity bound of about 40 micrometres
at alpha of order one (torsion-balance tests, Eot-Wash group) and finds the
smallest M_* each n allows by that test alone.

It also compares hbar c / R with the thermal energy at body temperature:
KK gravitons lighter than k_B T can be emitted by warm matter, which is why
supernova cooling bounds the same models. Whatever the size, the only thing
that crosses is gravity, with gravity's coupling.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, HBAR, C, KB, QE, G, MP  # noqa: E402

HBARC_GEV_M = 1.97327e-16      # GeV m
M_PL_RED = 2.435e18            # GeV, reduced Planck mass
LAMBDA_LIMIT = 40e-6           # m, approximate short-range gravity bound at alpha ~ 1
T_BODY = 310.0


def add_radius(n, m_star_gev=1e3):
    """Size of n extra dimensions (m) for fundamental scale M_* (GeV)."""
    r_inv_gev = (M_PL_RED**2 / m_star_gev ** (n + 2)) ** (1.0 / n)
    return r_inv_gev * HBARC_GEV_M


def min_m_star(n, r_max=LAMBDA_LIMIT):
    """Smallest M_* (GeV) with R below r_max."""
    r_gev = r_max / HBARC_GEV_M
    return (M_PL_RED**2 / r_gev**n) ** (1.0 / (n + 2))


def kk_mass_ev(R):
    return HBARC_GEV_M / R * 1e9


def main(quick=False):
    kT_ev = KB * T_BODY / QE
    r_thermal = HBARC_GEV_M * 1e9 / kT_ev
    print(f"{'n':>2s} {'R (M*=1 TeV)':>14s} {'first KK mass (eV)':>19s} {'alpha':>6s} "
          f"{'excluded by 40 um test?':>24s} {'min M* from that test':>22s}")
    Rs = []
    for n in range(1, 7):
        R = add_radius(n)
        Rs.append(R)
        alpha = 8 * n / 3
        excluded = R > LAMBDA_LIMIT
        print(f"{n:2d} {R:14.3g} {kk_mass_ev(R):19.3g} {alpha:6.2f} {str(excluded):>24s} "
              f"{min_m_star(n) / 1e3:19.3g} TeV")
    print(f"\nk_B T at 310 K = {kT_ev * 1e3:.1f} meV; KK modes are thermally reachable if R > {r_thermal * 1e6:.1f} um")
    print("Gravity's coupling against electromagnetism for two protons: "
          f"G m_p^2 / (e^2 / 4 pi eps0) = {G * MP**2 / (QE**2 / (4 * np.pi * 8.8541878128e-12)):.2e}")
    r = np.logspace(-6, -3, 4)
    print("Extra pull at distance r for n = 2 with R = 40 um (alpha = 16/3):",
          ", ".join(f"r={x * 1e6:.0f} um: {8 * 2 / 3 * np.exp(-x / LAMBDA_LIMIT):.2e}" for x in r))

    fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
    ns = np.arange(1, 7)
    ax[0].semilogy(ns, Rs, "o-", label="R for M* = 1 TeV")
    ax[0].axhline(LAMBDA_LIMIT, color="tab:red", ls="--", label="short-range gravity bound")
    ax[0].axhline(r_thermal, color="tab:green", ls=":", label="hbar c / k_B T at 310 K")
    ax[0].set(xlabel="number of extra dimensions n", ylabel="size (m)", title="How big could they be?")
    ax[0].legend(fontsize=7)
    rr = np.logspace(-7, -2, 300)
    for n in (1, 2, 3):
        ax[1].loglog(rr, 1 + 8 * n / 3 * np.exp(-rr / LAMBDA_LIMIT), label=f"n={n}")
    ax[1].set(xlabel="distance r (m)", ylabel="gravity / Newton", title="Gravity alone feels the bulk")
    ax[1].legend(fontsize=7)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
