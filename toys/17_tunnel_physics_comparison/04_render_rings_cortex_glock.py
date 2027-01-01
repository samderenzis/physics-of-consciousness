"""Level 4 - render photon rings, the cortical tunnel and tunnel vision.
Status: [Established] (labels as in the README's label table).

Three more candidates, rendered so they can be set beside toys 02 and 03.
  * Photon ring (ESTABLISHED): a black hole (r_s = 1) seen from far away,
    inside a thin glowing gas with emissivity proportional to 1/r^2. With
    u = 1/r the brightness along a ray of impact parameter b is
        I(b) = 2 * integral_0^{u_t} du / sqrt(1 - b^2 u^2 (1 - u))   (b > b_c)
    and the same integral once, to the horizon, for b < b_c. Rays near
    b_c = 3 sqrt(3)/2 circle the hole and pile up: a bright ring round a
    darker centre. Successive sub-rings shrink by e^-pi = 0.043 each.
  * Cortical tunnel (CONTESTED MODEL, Ermentrout & Cowan 1979; Bressloff et
    al. 2001; Blackmore & Troscianko 1989): stripes of activity across V1,
    constant along the angle axis, map through w = ln z to rings evenly
    spaced in ln r. The stripes are 2.67 mm wide on the measured map, the middle
    of one published estimate (toys/_brain_map.py); until version 1.16.0 they
    were 18 mm, set by hand. Noise that is uniform on the cortex is magnified near
    the fovea, so the centre is brightest; a front of excitation moving out
    across the cortex at constant speed makes the light grow exponentially.
  * Tunnel vision (ESTABLISHED physiology, e.g. G-induced loss of
    consciousness): as blood flow falls, peripheral vision fails first and
    the visible field narrows to a central island before blackout.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig  # noqa: E402
import _brain_map as bm  # noqa: E402
import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "r02", os.path.join(os.path.dirname(os.path.abspath(__file__)), "02_render_speed_and_hovering.py"))
r02 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(r02)
BC = r02.BC


def turning_u(b):
    """Smallest positive root of b^2 u^2 (1 - u) = 1 (closest approach), for b > b_c."""
    roots = np.roots([-b**2, b**2, 0, -1])
    roots = roots[(abs(roots.imag) < 1e-9) & (roots.real > 0)].real
    return roots.min()


def ray_integral(b, n=4000, weight="emission"):
    """Emission (du) or swept angle (b du) along the ray, observer far away."""
    if b <= BC:
        u = np.linspace(0, 1, n)
        g = 1 / np.sqrt(np.clip(1 - b**2 * u**2 * (1 - u), 1e-12, None))
        val = np.trapezoid(g, u)
    else:
        ut = turning_u(b)
        s = np.linspace(0, 1, n)
        u = ut * (1 - s**2)
        g = 2 * s * ut / np.sqrt(np.clip(1 - b**2 * u**2 * (1 - u), 1e-300, None))
        g[0] = g[1]
        val = 2 * np.trapezoid(g, s)
    return val * (b if weight == "angle" else 1)


def photon_ring_image(n):
    x, y = np.meshgrid(np.linspace(-6, 6, n), np.linspace(-6, 6, n))
    bb = np.hypot(x, y)
    grid = np.linspace(0.01, 8.5, 500)
    grid = np.sort(np.concatenate([grid, BC + np.logspace(-8, -1, 60), BC - np.logspace(-8, -1, 60)]))
    prof = np.array([ray_integral(b) for b in grid])
    return np.interp(bb, grid, prof), grid, prof


def cortical_frame(n, front, seed=0):
    x, y = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n))
    r = np.hypot(x, y) + 1e-6
    w = np.log(r / 1.0)                       # cortical distance from the edge of the field
    stripes = 0.5 * (1 + bm.stripes(90 * r, 0.0, 180 / n))
    active = 1 / (1 + np.exp((w - front) / 0.08))
    g = rng(seed)
    wide = max(1, n // 320)                   # how many dots a speck is across, so that it still shows in a fine picture
    few = -(-n // wide)
    grain = np.kron(g.random((few, few)), np.ones((wide, wide)))[:n, :n]
    noise = grain < 0.002 / r**2              # uniform cortical noise, magnified near the fovea
    img = active * (0.4 + 0.6 * stripes) + 0.15 * stripes + noise
    return np.where(r <= 1, img, np.nan)


def tunnel_vision_frame(n, visible_deg):
    th, psi, ok = r02.fisheye(n)
    fade = 1 / (1 + np.exp((np.degrees(th) - visible_deg) / 3.0))
    return np.where(ok, r02.sky(th, psi) * fade, np.nan)


def main(quick=False):
    n, fine = (161, 321) if quick else (321, 963)           # the brain's rings are finer than the rest
    img, grid, prof = photon_ring_image(n)
    peak_b = grid[np.argmax(prof)]
    print(f"photon ring: brightest at b = {peak_b:.4f} (b_c = {BC:.4f}); centre {prof[0]:.2f} vs ring {prof.max():.2f}")
    targets = []
    for m in (2, 3, 4):
        bs = BC + np.logspace(-9, -0.3, 400)
        dphi = np.array([ray_integral(b, weight="angle") for b in bs])
        targets.append(bs[np.argmin(abs(dphi - m * np.pi))] - BC)
    print("sub-ring offsets b - b_c at swept angle 2pi, 3pi, 4pi: " + ", ".join(f"{t:.2e}" for t in targets)
          + f"; ratios {targets[1] / targets[0]:.3f}, {targets[2] / targets[1]:.3f} (theory e^-pi = {np.exp(-np.pi):.3f})")
    fronts = (-2.0, -1.0, -0.3)
    print("cortical tunnel: front at w = " + ", ".join(f"{f}" for f in fronts)
          + " gives a bright centre of radius " + ", ".join(f"{np.exp(f):.2f}" for f in fronts)
          + " of the field: equal cortical steps, exponentially growing light")
    print("cortical rings are evenly spaced on the map, each "
          f"{bm.ring_ratio():.2f} times the last at the stripe width used ({bm.ring_ratio(bm.STRIPE_LEAST):.2f} to "
          f"{bm.ring_ratio(bm.STRIPE_MOST):.2f} over the published range)")
    print("tunnel vision: the visible island shrinks (60, 30, 10 deg) as blood flow falls: light SHRINKS")

    fig, ax = plt.subplots(3, 3, figsize=(10, 10))
    ax[0, 0].imshow(np.log10(img), cmap="inferno")
    ax[0, 0].set_title("photon ring (seen from far)")
    ax[0, 1].semilogx(grid - BC + 1e-12, prof, ".", ms=2)
    ax[0, 1].set(xlabel="b - b_c (outside)", title="brightness piles up at b_c")
    ax[0, 2].axis("off")
    for j, f in enumerate(fronts):
        ax[1, j].imshow(cortical_frame(fine, f), cmap="inferno")
        ax[1, j].set_title(f"cortical tunnel, front {f}")
    for j, v in enumerate((60, 30, 10)):
        ax[2, j].imshow(tunnel_vision_frame(n, v), cmap="inferno")
        ax[2, j].set_title(f"tunnel vision, {v} deg left")
    for a in ax.flat:
        if a is not ax[0, 1]:
            a.axis("off")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
