"""Level 1 - why stripes in visual cortex are seen as tunnels.
Status: [Established] (labels as in the README's label table).

The map from the visual field to primary visual cortex (V1) is close to
complex-log: w = ln z, i.e. cortical x = ln(eccentricity), cortical y =
polar angle (Schwartz 1977). Inverting it, a pattern of stripes on the
cortex appears in the visual field as:
  * stripes along y (constant x)   -> concentric rings  (a tunnel),
  * stripes along x (constant y)   -> radial rays (a funnel / "light rays"),
  * oblique stripes                -> spirals.
These are Kluver's form constants, the geometry Ermentrout & Cowan (1979) and
Bressloff et al. (2001) used to explain drug and flicker hallucinations,
and the standard neural account of the NDE tunnel.

The top row draws a few wide stripes, so that the idea can be seen. The bottom row
draws the width that Bressloff et al. (2002, page 476) give, 2.4 to 3.2 mm of brain
surface. That is one estimate, and the paper names no study for it. Until version
1.16.0 every picture here used the wide stripes, about 18 mm, as if they were the
model's own.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402
import _brain_map as bm  # noqa: E402


def visual_field_image(kx, ky, n=400, rmin=0.02):
    """Render a cortical plane wave cos(kx x + ky y) in the visual field.

    ky must be a whole number so the pattern joins up around the polar angle.
    """
    xs = np.linspace(-1, 1, n)
    X, Y = np.meshgrid(xs, xs)
    r = np.hypot(X, Y)
    phi = np.arctan2(Y, X)
    cx, cy = np.log(np.maximum(r, rmin)), phi                 # cortical coordinates
    img = np.cos(kx * cx + ky * cy)
    img[r > 1] = np.nan
    return img


def at_the_published_width(n):
    """The same three patterns with stripes of the published width, on the measured map, out to 90 degrees."""
    xs = np.linspace(-90, 90, n)
    X, Y = np.meshgrid(xs, xs)
    e, f = np.hypot(X, Y), np.arctan2(Y, X)
    slant = round(bm.K * 4 / np.hypot(6, 4))                  # the slant of the wide spiral, 6 to 4
    for across, around in ((bm.K, 0), (0.0, bm.RAYS), (np.sqrt(bm.K ** 2 - slant ** 2), slant)):
        yield np.where(e <= 90, bm.stripes(e, f, 180 / n, across, around), np.nan)


def main(quick=False):
    n = 200 if quick else 400
    cases = [((6.0, 0), "cortical stripes along y -> rings (tunnel)"),
             ((0.0, 8), "stripes along x -> rays"),
             ((6.0, 4), "oblique stripes -> spirals")]
    fig, axes = plt.subplots(2, 3, figsize=(13, 9.4), gridspec_kw={"hspace": 0.18})
    for a_, ((kx, ky), title) in zip(axes[0], cases):
        img = visual_field_image(kx, ky, n=n)
        a_.imshow(img, cmap="gray", extent=[-1, 1, -1, 1])
        a_.set(title=title, xticks=[], yticks=[])
        rr = np.linspace(0.03, 1, 2000)
        radial = np.cos(kx * np.log(rr) + ky * 0.3)
        ang = np.linspace(-np.pi, np.pi, 4000)
        circular = np.cos(kx * np.log(0.5) + ky * ang)
        nr = np.sum(np.diff(np.sign(radial)) != 0)
        nc = np.sum(np.diff(np.sign(circular)) != 0)
        print(f"{title}: sign changes along a radius {nr}, around a circle {nc}")
    print("rings bunch toward the centre: spacing is uniform in ln r, so it shrinks as r -> 0")
    wide = 2 * np.pi * bm.A / 6
    length = bm.millimetres(0.5, 90)
    print(f"from 0.5 to 90 degrees is {length:.1f} mm of brain surface")
    for name, width in (("the wide stripes above", wide), ("published, narrowest", bm.STRIPE_LEAST),
                        ("used here", bm.STRIPE_MM), ("published, widest", bm.STRIPE_MOST)):
        print(f"  {name:24s}{width:6.2f} mm: each ring {bm.ring_ratio(width):.2f} times the last, "
              f"{length / width:4.1f} rings, or {2 * np.pi * bm.A / width:4.1f} rays")
    for a_, img, title in zip(axes[1], at_the_published_width(400 if quick else 1000), ("rings", "rays", "spirals")):
        a_.imshow(img, cmap="gray", extent=[-1, 1, -1, 1])
        a_.set(title=f"{title}, with stripes {bm.STRIPE_MM} mm wide", xticks=[], yticks=[])
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
