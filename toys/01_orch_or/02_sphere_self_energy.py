"""Level 2 - E_G for a displaced uniform sphere, and why the tubulin count is model-dependent.
Status: [Speculative] (labels as in the README's label table).

E_G is computed exactly for a uniform sphere of mass m and radius R superposed
with itself displaced by d (lambda = d/R):
    lambda <= 2 : E_G = (G m^2 / R) (lambda^2/2 - 3 lambda^3/16 + lambda^5/160)
    lambda >= 2 : E_G = (G m^2 / R) (6/5 - 1/lambda)
Then it asks how many tubulins must be superposed for tau = 25 ms under two
mass models: (a) the protein as one smooth sphere, (b) the mass concentrated
in nuclei, each nucleus displaced by its own diameter. The answers differ by
a factor of about 280 (2.4 orders of magnitude), which is one reason Orch OR's
numbers are debated.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import G, HBAR, U, np, plt, savefig, quick_flag  # noqa: E402


def e_g_sphere(m, r, d):
    lam = np.asarray(d, dtype=float) / r
    inside = lam**2 / 2 - 3 * lam**3 / 16 + lam**5 / 160
    outside = 6 / 5 - 1 / np.maximum(lam, 1e-300)
    return G * m**2 / r * np.where(lam <= 2, inside, outside)


def main(quick=False):
    m_tub, r_tub = 110e3 * U, 4e-9                 # tubulin dimer ~110 kDa, ~4 nm
    target = HBAR / 0.025                           # E_G for a 25 ms moment
    print(f"Target E_G for tau = 25 ms: {target:.3e} J")

    e_smooth = e_g_sphere(m_tub, r_tub, 2 * r_tub)  # whole protein moved by its diameter
    n_smooth = target / e_smooth

    m_c, r_c = 12 * U, 2.7e-15                      # carbon-like nucleus
    atoms = 110e3 / 7.0                             # ~7 u per atom on average in protein
    e_nuc = atoms * e_g_sphere(m_c, r_c, 2 * r_c)   # each nucleus moved by its own diameter
    n_nuc = target / e_nuc
    print(f"(a) smooth-protein model : E_G/tubulin = {e_smooth:.2e} J -> {n_smooth:.2e} tubulins")
    print(f"(b) nuclear-mass model    : E_G/tubulin = {e_nuc:.2e} J -> {n_nuc:.2e} tubulins")
    print(f"Ratio between models: {n_smooth / n_nuc:.1e}")
    print("Assumes E_G adds linearly over independent tubulins (an Orch OR modelling choice).")

    lam = np.linspace(0, 4, 400)
    fig, ax = plt.subplots(1, 3, figsize=(14.4, 4))
    ax[0].plot(lam, e_g_sphere(1.0, 1.0, lam) / G, color="tab:blue")
    ax[0].axvline(2, ls=":", color="gray")
    ax[0].set(xlabel="displacement d / R", ylabel="E_G / (G m^2 / R)", title="Self-energy of a displaced sphere")
    objs = {"C60 molecule": (720 * U, 0.5e-9), "tubulin": (m_tub, r_tub),
            "virus 100 nm": (1e-19, 50e-9), "dust 1 um": (2000 * 4/3*np.pi*(0.5e-6)**3, 0.5e-6),
            "grain 10 um": (2000 * 4/3*np.pi*(5e-6)**3, 5e-6)}
    names = list(objs)
    taus = [HBAR / e_g_sphere(m, r, 2 * r) for m, r in objs.values()]
    ax[1].barh(names, np.log10(taus), color="tab:orange")
    ax[1].axvline(np.log10(0.025), color="k", ls="--", label="25 ms")
    ax[1].set(xlabel="log10 tau (s), d = 2R", title="Penrose collapse time by object")
    ax[1].legend()

    models = ["(a) protein as\none smooth sphere", "(b) mass in nuclei,\neach moved by its own diameter"]
    counts = [n_smooth, n_nuc]
    ax[2].barh(models, np.log10(counts), color=["tab:blue", "tab:green"])
    for y, n in enumerate(counts):
        ax[2].text(np.log10(n) / 2, y, f"{n:.1e}", ha="center", va="center",
                   color="white", fontsize=9)
    ax[2].annotate(f"a factor of {n_smooth / n_nuc:.0f} between the two",
                   xy=(0.5, 0.5), xycoords="axes fraction", ha="center", fontsize=8)
    ax[2].set(xlabel="log10 tubulins that must be superposed for tau = 25 ms",
              title="The count depends on the mass model")
    ax[2].tick_params(axis="y", labelsize=7)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
