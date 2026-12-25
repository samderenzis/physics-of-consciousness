"""Level 2 - render the view at high speed and just above a black hole.
Status: [Established] (labels as in the README's label table).

ESTABLISHED OPTICS, rendered as fisheye images centred on the direction of
travel (aberration) or straight up (hovering), out to 180 degrees:
  * Aberration (ship at speed beta): a source at angle theta from the
    direction of motion appears at theta' with
        cos(theta) = (cos(theta') - beta) / (1 - beta cos(theta'))
    and its brightness rises as D^4, D = 1 / (gamma (1 - beta cos theta')).
    The sky crowds into a bright disc ahead and darkens elsewhere; the
    rainbow "starbow" ring often drawn in fiction does not form.
  * Hovering at radius r (units r_s = 1): a pixel at angle theta from the
    zenith receives a photon with impact parameter b = r sin(theta)/sqrt(1-1/r),
    which came from sky angle
        Theta = integral_0^{1/r} b du / sqrt(1 - b^2 u^2 (1 - u))
    and is blueshifted by 1/sqrt(1-1/r) (brightness to the 4th power).
    Pixels with b > b_c = 3 sqrt(3)/2 show the black hole: dark.
The same patterned sky is used throughout, so the panels can be compared.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig  # noqa: E402

BC = 1.5 * np.sqrt(3)


def sky(theta, psi, seed=1):
    """Patterned celestial sphere: soft checkerboard plus stars; theta, psi in radians."""
    th = np.mod(theta, 2 * np.pi)
    th = np.where(th > np.pi, 2 * np.pi - th, th)
    chk = ((np.floor(th / (np.pi / 9)) + np.floor(np.mod(psi, 2 * np.pi) / (np.pi / 9))) % 2)
    base = 0.25 + 0.15 * chk
    g = rng(seed)
    st = g.uniform(-1, 1, (300, 3))
    st /= np.linalg.norm(st, axis=1, keepdims=True)
    v = np.stack([np.sin(th) * np.cos(psi), np.sin(th) * np.sin(psi), np.cos(th)], -1)
    dots = v @ st.T
    return base + 2.0 * (dots.max(-1) > 0.9995)


def fisheye(n):
    x, y = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n))
    rr = np.hypot(x, y)
    return np.clip(rr, 0, 1) * np.pi, np.arctan2(y, x), rr <= 1


def aberration_view(beta, n):
    thp, psi, ok = fisheye(n)
    g = 1 / np.sqrt(1 - beta**2)
    c = (np.cos(thp) - beta) / (1 - beta * np.cos(thp))
    D = 1 / (g * (1 - beta * np.cos(thp)))
    img = sky(np.arccos(np.clip(c, -1, 1)), psi) * D**4
    return np.where(ok, img, np.nan)


def deflection_table(r, nb=400, nu=3000):
    b = np.linspace(0, BC * 0.9999, nb)
    u = np.linspace(0, 1 / r, nu)
    integ = b[:, None] / np.sqrt(np.clip(1 - b[:, None] ** 2 * u**2 * (1 - u), 1e-12, None))
    return b, np.trapezoid(integ, u, axis=1)


def hover_view(r, n):
    th, psi, ok = fisheye(n)
    f = 1 - 1 / r
    b = r * np.sin(th) / np.sqrt(f)
    inside = (b < BC) & (th < np.pi / 2 + 1e-9)
    bt, dphi = deflection_table(r)
    Theta = np.interp(np.where(inside, b, 0), bt, dphi)
    img = np.where(inside, sky(Theta, psi) * f**-2, 0.0)
    return np.where(ok, img, np.nan)


def main(quick=False):
    n = 161 if quick else 361
    fig, ax = plt.subplots(2, 3, figsize=(11, 7.5))
    for j, beta in enumerate((0.0, 0.9, 0.99)):
        im = aberration_view(beta, n)
        g = 1 / np.sqrt(1 - beta**2)
        half = np.degrees(np.arccos(np.clip((1 - 2 ** 0.25 * (1 - beta)) / beta, -1, 1))) if beta else 180.0
        print(f"ship at beta = {beta:4.2f}: forward light boosted x{(g * (1 + beta)) ** 4:.3g}; brightness above "
              f"half the peak within {half:5.1f} deg of straight ahead")
        ax[0, j].imshow(np.log10(im + 1e-3), cmap="inferno")
        ax[0, j].set_title(f"aberration, beta = {beta}")
    for j, r in enumerate((1.5, 1.1, 1.01)):
        im = hover_view(r, n)
        dark = np.mean(im[~np.isnan(im)] == 0)
        print(f"hovering at r = {r:4.2f} r_s: sky disc {np.degrees(np.arcsin(min(1, BC * np.sqrt(1 - 1 / r) / r))):5.1f} deg, "
              f"{100 * dark:4.1f}% of the fisheye is the black hole, light boosted x{(1 - 1 / r) ** -2:.3g}")
        ax[1, j].imshow(np.log10(im + 1e-3), cmap="inferno")
        ax[1, j].set_title(f"hovering at r = {r} r_s (looking up)")
    for a in ax.flat:
        a.axis("off")
    print("both give a dark field with a bright central disc; in both the disc SHRINKS as the effect")
    print("strengthens (more speed, deeper hover), the reverse of a light that grows as you approach.")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
