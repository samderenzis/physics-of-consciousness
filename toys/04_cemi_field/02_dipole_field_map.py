"""Level 2 - the field of a neural assembly: superposed dipoles, aligned versus disordered.
Status: [Established] (labels as in the README's label table).

Each active patch of cortex is modelled as a current dipole p_i. The field at
r is E(r) = sum_i (1 / 4 pi eps0) [3 (p_i . u) u - p_i] / |r - r_i|^3, with u the
unit vector from the dipole to r. The toy maps |E| in a plane for an aligned
assembly and a disordered one and plots the 1/r^3 fall-off far away: aligned
dipoles reach much further, disordered ones cancel.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import EPS0, np, plt, rng, savefig, quick_flag  # noqa: E402


def field(points, pos, mom):
    E = np.zeros_like(points)
    for r0, p in zip(pos, mom):
        d = points - r0
        dist = np.linalg.norm(d, axis=-1, keepdims=True)
        u = d / dist
        E += (3 * (u @ p)[..., None] * u - p) / dist**3
    return E / (4 * np.pi * EPS0)


def main(quick=False):
    gen = rng(10)
    n = 40
    pos = np.c_[gen.normal(0, 2e-3, n), gen.normal(0, 2e-3, n), np.zeros(n)]
    aligned = np.tile([0, 1e-12, 0], (n, 1))                      # arbitrary dipole strength
    ang = gen.uniform(0, 2 * np.pi, n)
    disordered = 1e-12 * np.c_[np.cos(ang), np.sin(ang), np.zeros(n)]
    g = 80 if quick else 160
    xs = np.linspace(-0.02, 0.02, g)
    X, Y = np.meshgrid(xs, xs)
    pts = np.stack([X, Y, np.full_like(X, 1e-3)], axis=-1)
    fig, ax = plt.subplots(1, 3, figsize=(14, 4))
    for k, (label, mom) in enumerate([("aligned", aligned), ("disordered", disordered)]):
        mag = np.linalg.norm(field(pts, pos, mom), axis=-1)
        im = ax[k].imshow(np.log10(mag), extent=[-20, 20, -20, 20], origin="lower", cmap="magma")
        ax[k].set(title=f"log10 |E|, {label} assembly", xlabel="x (mm)", ylabel="y (mm)")
        fig.colorbar(im, ax=ax[k])
    rs = np.logspace(-2, 0, 40)
    far_by = {}
    for label, mom in [("aligned", aligned), ("disordered", disordered)]:
        far = [np.linalg.norm(field(np.array([[r, 0.0, 0.0]]), pos, mom)) for r in rs]
        far_by[label] = far
        ax[2].loglog(rs, far, label=label)
        print(f"{label:10s}: |E| at 1 cm = {far[0]:.3e}, at 1 m = {far[-1]:.3e} (ratio {far[0]/far[-1]:.1e})")
    ref = far_by["aligned"]                                   # anchor the guide line to the aligned case
    ax[2].loglog(rs, ref[0] * (rs / rs[0])**-3, "k:", label="1/r^3 (through aligned)")
    ax[2].set(xlabel="distance (m)", ylabel="|E| (V/m, arbitrary scale)", title="Far field")
    ax[2].legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
