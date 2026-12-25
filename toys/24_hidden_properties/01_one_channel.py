"""Level 1 - known through one channel: what dark matter's gravity does and doesn't tell us.
Status: [Established] (labels as in the README's label table).

Dark matter is detected only through gravity. A galaxy's rotation speed
v(r) = sqrt(G M(<r) / r) fixes the mass enclosed within each radius, and
nothing else. The toy makes a disc galaxy whose visible stars and gas give a
falling curve, adds a hidden cored halo that keeps the curve nearly flat,
and then fits that curve with two different hidden halos (a cored
isothermal sphere and an NFW profile, Navarro, Frenk & White 1996). Both match it closely, so the
one channel fixes the hidden mass M(<r) but not how the hidden matter is
spread, whether it collides with itself, what it is made of, or whether it
has any other property. Those take other channels: collisions of clusters,
direct detection, small-scale structure.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, G  # noqa: E402

KPC = 3.086e19
MSUN = 1.989e30


def visible_mass(r, m_disc=6e10 * MSUN, rd=3 * KPC):
    x = r / rd
    return m_disc * (1 - (1 + x) * np.exp(-x))


def iso_mass(r, rho0, rc):
    return 4 * np.pi * rho0 * rc**2 * (r - rc * np.arctan(r / rc))


def nfw_mass(r, rho_s, rs):
    x = r / rs
    return 4 * np.pi * rho_s * rs**3 * (np.log(1 + x) - x / (1 + x))


def speed(m, r):
    return np.sqrt(G * m / r) / 1e3


def fit(model, r, v_target, grid_a, grid_b):
    best = (np.inf, None)
    for a in grid_a:
        for b in grid_b:
            v = speed(visible_mass(r) + model(r, a, b), r)
            err = np.sqrt(np.mean((v / v_target - 1) ** 2))
            if err < best[0]:
                best = (err, (a, b))
    return best


def main(quick=False):
    r = np.linspace(1, 40, 40) * KPC
    # the "true" galaxy: visible disc plus a cored halo (unknown to the observer)
    rho_true, rc_true = 1.2e-21, 4 * KPC
    v_obs = speed(visible_mass(r) + iso_mass(r, rho_true, rc_true), r)
    v_vis = speed(visible_mass(r), r)
    m_hidden = (v_obs * 1e3) ** 2 * r / G - visible_mass(r)
    n = 30 if quick else 70
    rho_grid = np.logspace(-23, -19, n)
    len_grid = np.linspace(0.5, 80, n) * KPC
    e_iso, (rho0, rc) = fit(iso_mass, r, v_obs, rho_grid, len_grid)
    e_nfw, (rhos, rs) = fit(nfw_mass, r, v_obs, rho_grid, len_grid)
    print(f"Visible matter alone gives {v_vis[-1]:.0f} km/s at 40 kpc; observed {v_obs[-1]:.0f} km/s")
    print(f"Hidden mass needed inside 40 kpc: {m_hidden[-1] / MSUN:.2e} solar masses "
          f"({m_hidden[-1] / visible_mass(r[-1]):.1f} times the visible)")
    print(f"Cored isothermal halo fits with rms error {100 * e_iso:.1f} % (core {rc / KPC:.1f} kpc)")
    print(f"NFW halo, a different shape, fits with rms error {100 * e_nfw:.1f} % (scale {rs / KPC:.1f} kpc)")
    rho_iso_1 = rho0 / (1 + (1 * KPC / rc) ** 2)
    x = 1 * KPC / rs
    rho_nfw_1 = rhos / (x * (1 + x) ** 2)
    print(f"Yet their hidden density at 1 kpc differs by a factor {max(rho_iso_1, rho_nfw_1) / min(rho_iso_1, rho_nfw_1):.1f}")

    fig, ax = plt.subplots(figsize=(6, 4))
    rk = r / KPC
    ax.plot(rk, v_obs, "k", lw=2, label="observed (one channel)")
    ax.plot(rk, v_vis, "--", label="visible matter only")
    ax.plot(rk, speed(visible_mass(r) + iso_mass(r, rho0, rc), r), label="visible + cored halo")
    ax.plot(rk, speed(visible_mass(r) + nfw_mass(r, rhos, rs), r), ":", label="visible + NFW halo")
    ax.set(xlabel="radius (kpc)", ylabel="rotation speed (km/s)", title="One channel, many hidden halos")
    ax.legend(fontsize=7)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
