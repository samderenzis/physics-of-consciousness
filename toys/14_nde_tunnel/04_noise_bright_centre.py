"""Level 4 - Blackmore's noise account of the "light at the end of the tunnel".
Status: [Contested] (labels as in the README's label table).

Blackmore & Troscianko (1989) argued that if random neural noise in visual
cortex rises (as in hypoxia or disinhibition), the cortical magnification
of the fovea makes it look like a bright centre fading into a dark rim.
Cortical magnification M(r) ~ 1 / (r + r0) means a uniform density of active
spots on the cortex maps to a visual-field density ~ M(r)^2. The toy drops
random active spots on a cortical sheet, maps them to the visual field,
and measures the brightness profile and the radius of the "bright disc"
(half-maximum) as the noise level rises. As noise grows the disc expands,
which is reported as approaching or entering the light.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402

R0, RMAX = 1.0, 90.0   # degrees


def cortex_to_r(x):
    """Inverse of the cortical position x = ln(1 + r/R0) (normalised)."""
    return R0 * (np.exp(x * np.log(1 + RMAX / R0)) - 1)


def bright_radius(rate, gen, spots_per_unit=4000, saturation=1.0):
    n = gen.poisson(rate * spots_per_unit)
    x = gen.random(n)
    r = cortex_to_r(x)
    edges = np.linspace(0, RMAX, 91)
    counts, _ = np.histogram(r, bins=edges)
    area = np.pi * (edges[1:]**2 - edges[:-1]**2)
    dens = counts / area
    bright = 1 - np.exp(-dens / saturation)            # perceived brightness saturates
    centers = (edges[1:] + edges[:-1]) / 2
    half = centers[np.argmax(bright < 0.5 * bright[0])] if np.any(bright < 0.5 * bright[0]) else RMAX
    return centers, bright, half


def main(quick=False):
    gen = rng(104)
    rates = [0.5, 1, 2, 4, 8, 16]
    fig, ax = plt.subplots(figsize=(6.5, 4))
    for rate in rates:
        c, b, half = bright_radius(rate, gen, spots_per_unit=2000 if quick else 20000)
        print(f"noise level x{rate:4.1f}: bright disc reaches half brightness at {half:5.1f} deg")
        ax.plot(c, b, label=f"noise x{rate}")
    ax.set(xlabel="eccentricity (deg)", ylabel="perceived brightness", title="Noise + cortical magnification = bright centre")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
