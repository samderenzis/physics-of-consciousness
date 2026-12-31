"""Level 2 - motion through the throat: geodesics and the conserved spin L.
Status: [Proposed here] (labels as in the README's label table).

PROPOSED FRAMEWORK, postulate P4: the viewpoint moves along geodesics of the
throat metric. On any surface of revolution the Clairaut quantity
    L = R(rho)^2 d theta / d s
is conserved (s = path length). Since R >= b, a geodesic with |L| < b
passes through the throat, and one with |L| > b turns back before it.
Paths that pass with L close to b wind around many times near the throat:
the model's version of the reported spiral or rotating motion (the number
of turns grows like ln(1 / |b - L|)). The toy integrates geodesics with
RK4, uses L as a first integral, checks the unit-speed constraint stays
exact, and reports pass/turn and winding.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import left_over, np, plt, savefig, quick_flag  # noqa: E402

B = 1.0


def rhs(y, L):
    rho, th, prho = y
    R2 = rho**2 + B**2
    # unit-speed geodesic: rho' = prho, theta' = L / R^2, prho' = L^2 R R' / R^4 = L^2 rho / R2^2
    return np.array([prho, L / R2, L**2 * rho / R2**2])


def integrate(L, rho0=-6.0, ds=0.005, smax=40.0):
    R2 = rho0**2 + B**2
    prho = np.sqrt(max(0.0, 1 - L**2 / R2))        # unit speed
    y = np.array([rho0, 0.0, prho])
    out = [y]
    for _ in range(int(smax / ds)):
        k1 = rhs(y, L)
        k2 = rhs(y + ds / 2 * k1, L)
        k3 = rhs(y + ds / 2 * k2, L)
        k4 = rhs(y + ds * k3, L)
        y = y + ds / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(y)
    return np.array(out)


def main(quick=False):
    Ls = [0.0, 0.5, 0.9, 0.99, 0.9999, 1.0001, 1.01, 1.5]
    fig, ax = plt.subplots(figsize=(6, 6))
    for L in Ls:
        Y = integrate(L, ds=0.01 if quick else 0.005)
        rho, th, prho = Y.T
        passed = rho[-1] > 0
        print(f"L = {L:6.4f}: {'passes through' if passed else 'turns back'}; winding {th[-1]/(2*np.pi):.2f} turns; "
              f"speed drift: {left_over(prho[-1]**2 + L**2/(rho[-1]**2+B**2) - 1)}")
        ax.plot(rho, th, label=f"L = {L}")
    ax.axvline(0, color="k", lw=0.8)
    ax.set(xlabel="rho (throat at 0)", ylabel="theta (radians)", title="Geodesics: |L| < b pass, |L| > b turn back")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
