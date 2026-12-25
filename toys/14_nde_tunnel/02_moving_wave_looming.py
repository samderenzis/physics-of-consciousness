"""Level 2 - a travelling cortical wave is seen as rushing down a tunnel.
Status: [Contested] (labels as in the README's label table).

A wave front moving across V1 at constant speed v in the x = ln r direction
reaches eccentricity r(t) = r0 exp(v t / lambda) in the visual field
(lambda = cortical length per e-fold of eccentricity). Rings born at the
centre therefore expand ever faster, the optic flow of moving forward
through a tube. The toy computes ring radii, apparent speed and the time a
ring takes to cross the field, for cortical speeds typical of spreading
activity (0.1-0.5 m/s for travelling waves; spreading depolarisation is
much slower, mm per minute), with lambda ~ 15 mm.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def main(quick=False):
    lam = 0.015                     # m of cortex per e-fold of eccentricity (illustrative)
    r0, r_edge = 0.5, 90.0          # degrees: foveal start, edge of field
    fig, ax = plt.subplots(figsize=(6.5, 4))
    for v in [0.1, 0.3, 0.5]:
        T = lam / v * np.log(r_edge / r0)
        t = np.linspace(0, T, 300)
        r = r0 * np.exp(v * t / lam)
        speed = np.gradient(r, t)
        print(f"cortical speed {v:.1f} m/s: ring crosses 0.5 -> 90 deg in {T*1000:.0f} ms; "
              f"apparent speed rises from {speed[0]:.0f} to {speed[-1]:.0f} deg/s")
        ax.plot(t * 1000, r, label=f"v = {v} m/s")
    v_sd = 3e-3 / 60
    print(f"spreading depolarisation (~3 mm/min): crossing takes {lam / v_sd * np.log(r_edge / r0) / 60:.0f} min")
    ax.set(xlabel="time (ms)", ylabel="ring eccentricity (deg)", title="Constant cortical speed = accelerating tunnel")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
