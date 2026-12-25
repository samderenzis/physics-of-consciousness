"""Level 3 - one timeless record, many located views: a hologram's patches.
Status: [Established] (labels as in the README's label table).

ESTABLISHED WAVE OPTICS, used for mechanism M2 of section 18 (Bohm's
"implicate order" image; the mapping to viewing is PROPOSED HERE).
A 2D scene of point sources at (x_j, z_j) is recorded as the field on a
line (the "plate") at z = 0:
    u(x) = sum_j a_j exp(i k r_j) / sqrt(r_j),   r_j = |(x, 0) - (x_j, z_j)|.
Every patch of the plate holds the whole scene, but reconstructing from a
patch of width w centred at x0 gives the scene AS SEEN FROM x0:
  * near and far objects shift against each other (parallax) as x0 moves;
  * angular resolution is about lambda / w, so a smaller patch gives a
    blurrier view of everything, not a sharp view of part.
The toy back-propagates the patch's field to angles (a Fourier transform
of the windowed field), finds each object's apparent direction from two
patch positions, and measures resolution against patch width.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig  # noqa: E402

LAM = 1.0
K = 2 * np.pi / LAM
SCENE = [(-200.0, 3000.0, 1.0), (150.0, 3000.0, 1.0), (0.0, 1000.0, 1.0)]   # (x, z, amplitude): two far, one near
X0S = (-300.0, 300.0)


def plate(x):
    u = np.zeros_like(x, complex)
    for xj, zj, a in SCENE:
        r = np.hypot(x - xj, zj)
        u += a * np.exp(1j * K * r) / np.sqrt(r)
    return u


def view(x, u, x0, w, nang=4096):
    """Angular spectrum (apparent brightness vs direction) seen through a patch at x0 of width w."""
    win = np.exp(-0.5 * ((x - x0) / (w / 2.355)) ** 2)
    ang = np.linspace(-0.35, 0.35, nang)                  # radians from the plate normal
    phase = np.exp(+1j * K * np.outer(np.sin(ang), x - x0))
    spec = np.abs(phase @ (u * win)) ** 2
    return ang, spec / spec.max()


def peaks(ang, spec, n=3):
    idx = [i for i in range(1, len(spec) - 1) if spec[i] > spec[i - 1] and spec[i] > spec[i + 1] and spec[i] > 0.05]
    idx = sorted(idx, key=lambda i: -spec[i])[:n]
    return np.sort(ang[idx])


def main(quick=False):
    x = np.linspace(-450, 450, 5000 if quick else 12000)
    u = plate(x)
    W = 20.0
    for x0 in X0S:
        true = ", ".join(f"{d:+.2f}" for d in sorted(np.degrees(np.arctan2(xj - x0, zj)) for xj, zj, _ in SCENE))
        ang, sp = view(x, u, x0, W)
        got = ", ".join(f"{np.degrees(a):+.2f}" for a in peaks(ang, sp))
        print(f"patch at x0 = {x0:+.0f} (width {W:.0f} lambda): apparent directions {got} deg; geometry says {true}")
    rel = [np.degrees(np.arctan2(0 - x0, 1000)) - np.degrees(np.arctan2(-200 - x0, 3000)) for x0 in X0S]
    print(f"parallax: the near object sits {rel[0]:+.2f} deg from the left far object at one patch, {rel[1]:+.2f} at the other")
    print("blur of a distant point against patch width (half-power, deg; a Gaussian patch gives 0.62 lambda/w):")
    ws = (5.0, 10.0, 20.0, 40.0, 80.0)
    res = []
    flat = np.exp(1j * K * np.sin(np.radians(3.0)) * x)          # a point at infinity, 3 deg off axis
    for w in ws:
        a2, s2 = view(x, flat, 0.0, w, nang=8192)
        res.append(np.degrees(np.ptp(a2[s2 > 0.5])))
        print(f"  w = {w:4.0f} lambda: {res[-1]:6.3f} deg  (0.62 lambda/w = {np.degrees(0.624 / w):6.3f})")
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    for x0 in X0S:
        ang, sp = view(x, u, x0, W)
        ax[0].plot(np.degrees(ang), sp, label=f"patch at x0 = {x0:+.0f}")
    ax[0].set(xlim=(-20, 20), xlabel="apparent direction (deg)", ylabel="brightness",
              title="One record, two patches, two viewpoints")
    ax[0].legend()
    ax[1].loglog(ws, res, "o-", label="measured")
    ax[1].loglog(ws, np.degrees(0.624 / np.array(ws)), "k:", label="0.62 lambda / w")
    ax[1].set(xlabel="patch width (wavelengths)", ylabel="blur (deg)", title="Smaller patch: the whole scene, blurrier")
    ax[1].legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
