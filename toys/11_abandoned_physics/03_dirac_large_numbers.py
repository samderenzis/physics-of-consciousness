"""Level 3 - Dirac's large-numbers hypothesis and the lunar-laser test.
Status: [Established] (labels as in the README's label table).

Dirac (1937) noticed that the ratio of electric to gravitational force
between a proton and electron (~2e39) is of the same order of magnitude
(within a factor of about 20) as the age of the universe in atomic time units, and proposed that this is no coincidence, so G must
fall as 1/t: G_dot / G = -1 / t0 ~ -7e-11 per year. Lunar laser ranging
gives G_dot / G = (4 +/- 9) e-13 per year (Williams, Turyshev & Boggs 2004),
about 100 times smaller than Dirac needs. Eddington's similar numerology met
the same end. The toy computes the ratios and the prediction versus bound.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, G, QE, EPS0, ME, MP, C  # noqa: E402


def main(quick=False):
    force_ratio = QE**2 / (4 * np.pi * EPS0 * G * MP * ME)
    t0 = 13.8e9 * 3.156e7
    t_atomic = QE**2 / (4 * np.pi * EPS0 * ME * C**3)       # classical electron radius / c
    age_ratio = t0 / t_atomic
    gdot_dirac = -1 / 13.8e9
    gdot_llr, gdot_err = 4e-13, 9e-13
    print(f"electric/gravitational force ratio (p, e): {force_ratio:.2e}")
    print(f"age of universe / (r_e / c):              {age_ratio:.2e}")
    print(f"Dirac's prediction G_dot/G = {gdot_dirac:.1e} per year")
    print(f"lunar laser ranging:        ({gdot_llr:.0e} +/- {gdot_err:.0e}) per year -> "
          f"Dirac excluded at {abs(gdot_dirac - gdot_llr) / gdot_err:.0f} sigma")
    fig, ax = plt.subplots(figsize=(6.5, 3.5))
    ax.errorbar([gdot_llr], [0], xerr=[gdot_err], fmt="o", label="lunar laser ranging")
    ax.plot([gdot_dirac], [0], "rx", ms=10, label="Dirac LNH")
    ax.set(xlabel="G_dot / G (per year)", yticks=[], title="Large-numbers hypothesis versus data")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
