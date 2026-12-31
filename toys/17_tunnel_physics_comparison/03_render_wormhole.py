"""Level 3 - render the view toward the throat of a traversable wormhole.
Status: [Established] (labels as in the README's label table).

ESTABLISHED GEOMETRY (massless Ellis-Bronnikov wormhole, throat radius 1):
    ds^2 = -dt^2 + d rho^2 + (rho^2 + 1) dOmega^2,   R(rho) = sqrt(rho^2 + 1)
A ray leaving the observer at angle alpha from the direction of the throat
has L = R(rho0) sin(alpha). If L < 1 it passes the throat into the other
universe; if L > 1 it turns back at R = L. Either way the sky direction it
ends on is the total angle it sweeps,
    Delta phi = integral L d rho / ( R sqrt(R^2 - L^2) ).
The other universe is drawn brighter than ours, so the window shows as a
light at the end of the tube; our own sky is drawn dim. Near the window's
edge, rays wind round the throat and stack thin ring images (the lensing
rings of a throat). This is the geometry behind section 15's framework.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig  # noqa: E402
import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "r02", os.path.join(os.path.dirname(os.path.abspath(__file__)), "02_render_speed_and_hovering.py"))
r02 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(r02)


def sweep(L, lo, hi=None, n=2500):
    """integral from rho=lo to hi (inf if None) of L / (R sqrt(R^2 - L^2)) d rho, via rho = lo + s^2."""
    if hi is None:
        q = np.linspace(0, np.pi / 2 * 0.9995, n)
        s, ds = np.tan(q), 1 / np.cos(q) ** 2
    else:
        s = np.linspace(0, np.sqrt(max(hi - lo, 0)), n)
        ds = np.ones_like(s)
    rho = lo + s**2
    R2 = rho**2 + 1
    g = L / np.sqrt(R2 * np.clip(R2 - L**2, 1e-300, None)) * 2 * s * ds
    g[0] = 0 if lo**2 + 1 - L**2 > 1e-9 else g[1]
    return np.trapezoid(g, q if hi is None else s)          # ds is already in g when the range has no end


def table(rho0, n=600):
    R0 = np.sqrt(rho0**2 + 1)
    alpha = np.linspace(0, np.pi, n)
    out, side = np.empty(n), np.empty(n, bool)
    for i, a in enumerate(alpha):
        L = R0 * np.sin(a)
        if a > np.pi / 2:                                  # heading away from the throat
            out[i], side[i] = sweep(L, rho0), False
        elif L < 1:                                        # through the throat
            out[i], side[i] = sweep(L, 0.0) + sweep(L, 0.0, rho0), True
        else:                                              # turns back at R = L
            rt = np.sqrt(L**2 - 1)
            out[i], side[i] = sweep(L, rt, rho0) + sweep(L, rt), False
    return alpha, out, side


def wormhole_view(rho0, n):
    th, psi, ok = r02.fisheye(n)
    alpha, dphi, side = table(rho0)
    Th = np.interp(th, alpha, dphi)
    other = np.interp(th, alpha, side.astype(float)) > 0.5
    img = np.where(other, 4.0 * r02.sky(Th, psi, seed=7) + 2.0, 0.25 * r02.sky(Th, psi, seed=1))
    return np.where(ok, img, np.nan), alpha, dphi, side


def main(quick=False):
    n = 161 if quick else 321
    rhos = (6.0, 2.0, 0.5, 0.0)
    fig, ax = plt.subplots(1, 4, figsize=(13, 3.6))
    for j, rho0 in enumerate(rhos):
        img, alpha, dphi, side = wormhole_view(rho0, n)
        edge = np.degrees(alpha[side].max())
        near = (~side) & (alpha < np.radians(edge + 3)) & (alpha < np.pi / 2)
        turns = dphi[near].max() / (2 * np.pi) if near.any() else 0
        print(f"rho0 = {rho0:3.1f}: window radius {edge:5.1f} deg (formula asin(1/R) = "
              f"{np.degrees(np.arcsin(1 / np.sqrt(rho0**2 + 1))):5.1f})"
              + (f"; rays just outside wind {turns:.1f} times at this grid (unbounded at the edge)" if turns else ""))
        ax[j].imshow(np.log10(img + 1e-2), cmap="inferno", vmin=-1.5, vmax=1.5)
        ax[j].set_title(f"{rho0} throat radii from the throat")
        ax[j].axis("off")
    print("the window to the other side GROWS as the throat is approached, to a full hemisphere at the throat;")
    print("its looming rate is capped at v/b (section 15), and there is no horizon: the trip can be reversed.")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
