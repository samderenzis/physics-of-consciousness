"""Level 4 - form constants appear when cortical gain crosses a threshold.
Status: [Established] (labels as in the README's label table).

Ermentrout and Cowan (1979) and Bressloff et al. (2001) explain the
geometric patterns of drug and flicker hallucinations (tunnels, spirals,
lattices) as Turing patterns in visual cortex: when excitability crosses a
threshold, a stripe pattern of a preferred wavelength grows, with RMS
amplitude near onset A = sqrt(2 mu / 3) for a reduced gain
mu = (gain - g_c) / g_c (a stripe a cos(kx) in the Swift-Hohenberg
normalisation has peak amplitude a = sqrt(4 mu / 3), so its RMS amplitude
A = a / sqrt(2) obeys dA/dt = mu A - (3/2) A^3). The log-polar map (section 14) turns cortical stripes into rings or spirals in
the visual field. Rings from stripes are evenly spaced in ln r: each ring's
radius is a fixed multiple of the next one in. That even spacing is section
15's test T4, and tunnels from psychedelics or flicker, with no threat to
life, are its test T2. A ring set measured in such reports can test both.
"""
import os
import sys
import importlib.util

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

_here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location(
    "logpolar", os.path.join(_here, "14_nde_tunnel", "01_log_polar_map.py"))
_lp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_lp)
visual_field_image = _lp.visual_field_image


def normal_form(mu, steps=100000, dt=0.01, a0=1e-3):
    """Integrate dA/dt = mu A - (3/2) A^3 (RMS amplitude) to steady state."""
    a = a0
    for _ in range(steps):
        a += dt * (mu * a - 1.5 * a**3)
    return a


def ring_radii(kx, n=801):
    img = visual_field_image(kx, 0, n=n, rmin=0.005)
    mid = n // 2
    prof = img[mid, mid:]
    rs = np.linspace(0, 1, prof.size)
    peaks = [i for i in range(1, prof.size - 1)
             if np.isfinite(prof[i]) and prof[i] > prof[i - 1] and prof[i] >= prof[i + 1] and prof[i] > 0.9]
    return rs[peaks]


def main(quick=False):
    for gain in [0.9, 1.0, 1.05, 1.1, 1.3]:
        mu = (gain - 1.0) / 1.0
        a = normal_form(mu)
        theory = np.sqrt(2 * mu / 3) if mu > 0 else 0.0
        slow = (f"; growth time 1/mu = {1 / mu:.0f} time units" if mu > 0 else
                "; at threshold a seed decays only as 1/sqrt(t)" if mu == 0 else "")
        print(f"gain {gain:.2f} x threshold: RMS pattern amplitude {a:.3f} (normal form predicts {theory:.3f}){slow}")
    kx = 12.0
    radii = ring_radii(kx)
    ratios = radii[1:] / radii[:-1]
    print(f"rings from cortical stripes with kx = {kx:g}: radii {', '.join(f'{x:.3f}' for x in radii)}")
    print(f"ratio of successive radii {ratios.mean():.3f} +/- {ratios.std():.3f} "
          f"(expected exp(2 pi / kx) = {np.exp(2 * np.pi / kx):.3f}); even spacing in ln r is section 15's T4")
    fig, ax = plt.subplots(1, 2, figsize=(9, 4))
    gains = np.linspace(0.8, 1.4, 61)
    ax[0].plot(gains, [np.sqrt(2 * max(g_ - 1, 0) / 3) for g_ in gains])
    ax[0].set(xlabel="gain / threshold", ylabel="RMS pattern amplitude", title="Onset of a cortical pattern")
    ax[1].imshow(visual_field_image(kx, 0), cmap="gray", origin="lower", extent=[-1, 1, -1, 1])
    ax[1].set_title("Stripes seen through the log-polar map: a tunnel")
    ax[1].set_xticks([]); ax[1].set_yticks([])
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
