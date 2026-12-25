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
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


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


def main(quick=False):
    n = 200 if quick else 400
    cases = [((6.0, 0), "cortical stripes along y -> rings (tunnel)"),
             ((0.0, 8), "stripes along x -> rays"),
             ((6.0, 4), "oblique stripes -> spirals")]
    fig, ax = plt.subplots(1, 3, figsize=(13, 4.3))
    for a_, ((kx, ky), title) in zip(ax, cases):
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
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
