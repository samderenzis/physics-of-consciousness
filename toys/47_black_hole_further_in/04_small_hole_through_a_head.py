"""Level 4 - the other way round: a small black hole passes through a mind.
Status: [Proposed here] (labels as in the README's label table).

The only meeting of a brain and a black hole that somebody could survive and
describe. A hole left over from the early universe would be no wider than
an atom and cross a head in a microsecond. Scherrer (2025, arXiv:2502.09734)
priced the injury: a shock wave as strong as a small bullet above 1.4e17 g,
    E = 4 pi (G M / v)^2 rho L ln( c_s / sqrt(4 pi G rho_a) ... ),
used here with a plain logarithm Lambda = ln(L / b_min). Added here:
  * the width of the damaged thread: tissue at distance b is jerked inward at
    2 G M / (b v) for as long as sound takes to answer, so the strain is about
    2 G M / (b v c_s); section 16's impairment strain is 0.13;
  * the Hawking radiation dose, P = hbar c^6 / (15360 pi G^2 M^2), at a point a
    distance b from the track: D = P (mu/rho) / (4 v b);
  * so a window of masses that is survivable, and what would be noticed in it;
  * how often it would happen if all dark matter were such holes.
Order-of-magnitude throughout: the bare Hawking formula counts photons only.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import C, G, HBAR, KB, QE, np, plt, quick_flag, savefig  # noqa: E402

V, RHO, SOUND, L_HEAD = 2e5, 1040.0, 1500.0, 0.15    # m/s, kg/m^3, m/s, m
STRAIN = 0.13                                        # first impairment, section 16
MU = 0.003                                           # m^2/kg, energy absorption of MeV gammas in water, order of magnitude
NEURONS = 86e9 / 1.35e-3                             # neurons per m^3 of brain
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"


def thread_radius(M):
    return 2 * G * M / (V * SOUND * STRAIN)


def shock_energy(M, L=0.6):
    """Energy left in a body along a 0.6 m path (Scherrer's process, plain logarithm)."""
    b_min = 2 * G * M / (V * SOUND)
    return 4 * np.pi * (G * M / V) ** 2 * RHO * L * np.log(L / b_min)


def hawking(M):
    T = HBAR * C ** 3 / (8 * np.pi * G * M * KB)
    P = HBAR * C ** 6 / (15360 * np.pi * G ** 2 * M ** 2)
    return T, P


def dose(M, b=0.05):
    return hawking(M)[1] * MU / (4 * V * b)


def main(quick=False):
    masses = [1e12, 3e12, 1e13, 3e13, 1.4e14, 1e15]
    print(f"{'mass (g)':>9s} {'size (m)':>9s} {'thread radius':>14s} {'neurons hit':>12s} {'shock (J)':>10s} {'glow (MeV)':>10s} {'dose (Gy)':>10s}")
    for M in masses:
        r = thread_radius(M)
        T, _ = hawking(M)
        n = np.pi * r ** 2 * L_HEAD * NEURONS
        print(f"{M * 1e3:9.1e} {2 * G * M / C ** 2:9.1e} {r * 1e6:11.3g} um {n:12.3g} {shock_energy(M):10.3g}"
              f" {KB * T / QE / 1e6:10.3g} {dose(M):10.2g}")
    lo = np.sqrt(HBAR * C ** 6 / (15360 * np.pi * G ** 2) * MU / (4 * V * 0.05) / 1.0)
    print(f"  dose falls below 1 gray above {lo * 1e3:.1e} g; bullet-like shock starts at 1.4e17 g (Scherrer 2025)")
    print(f"  so the survivable window runs from about {lo * 1e3:.0e} to 1e17 g, a factor of {1.4e14 / lo:.0f}")
    cell = 5e-6 * V * SOUND * STRAIN / (2 * G)
    print(f"  the damaged thread is thinner than one cell body below {cell * 1e3:.1e} g")
    print(f"  crossing time {L_HEAD / V * 1e6:.2f} us, {0.3 / (L_HEAD / V):.0e} times shorter than one conscious moment:")
    print("  the passage itself cannot be experienced, only its after-effects: a flash, a lost thread of cells, a jolt")
    rho_dm = 0.4 * 1.783e-27 * 1e6                      # 0.4 GeV/cm^3 in kg/m^3
    for M in (lo, 1.4e14):
        per_year = rho_dm / M * V * 0.02 * 3.156e7
        print(f"  rate if all dark matter were holes of {M * 1e3:.1e} g: {per_year:.1e} per head per year,"
              f" {per_year * 8.2e9 * 1.38e10:.1e} heads in the age of the universe at today's population")
    for M in (lo, 1.4e14):
        sigma = 16 * np.pi * (G * M / (C * V)) ** 2      # capture of slow matter by a hole moving at V
        atoms = sigma * L_HEAD * RHO / 18.015e-3 * 6.022e23 * 3
        print(f"  a {M * 1e3:.1e} g hole swallows {atoms:.1e} atoms on the way, against about 1e14 in one cell:")
    print("  so it cuts a mind without ever holding a piece of one")

    fig, ax = plt.subplots(1, 2, figsize=(12.6, 4.6))
    Ms = np.logspace(11.7, 15.5, 200)
    a = ax[0]
    a.axvspan(lo * 1e3, 1.4e17, color="0.92", lw=0)
    a.loglog(Ms * 1e3, dose(Ms), color=ORANGE, lw=2, label="radiation dose 5 cm away (gray)")
    a.loglog(Ms * 1e3, shock_energy(Ms) / shock_energy(1.4e14), color=BLUE, lw=2, label="shock, as a share of a small bullet's")
    a.axhline(1, color="k", lw=1, ls="--")
    a.text(np.sqrt(lo * 1e3 * 1.4e17), 60, "probably survivable", ha="center", fontsize=9)
    a.set(xlabel="mass of the hole (grams)", ylabel="harm (1 = serious)", title="Too light burns, too heavy tears", ylim=(1e-5, 1e3))
    a.legend(fontsize=8, frameon=False, loc="lower center")
    b = ax[1]
    b.axvspan(lo * 1e3, 1.4e17, color="0.92", lw=0)
    b.loglog(Ms * 1e3, thread_radius(Ms) * 1e6, color=BLUE, lw=2)
    for y, lab in ((5, "one cell body"), (250, "one cortical column")):
        b.axhline(y, color="k", lw=0.8, ls=":")
        b.text(3.2e18, y * 1.15, lab, fontsize=8, ha="right")
    b.set(xlabel="mass of the hole (grams)", ylabel="radius of the damaged thread (micrometres)",
          title="What it cuts: a thread through a few cells or many")
    for q in ax:
        q.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
