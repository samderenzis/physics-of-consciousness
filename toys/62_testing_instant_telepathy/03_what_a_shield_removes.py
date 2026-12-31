"""Level 3 - what a shield removes, band by band.
Status: [Established] (labels as in the README's label table).

This toy prices the shielding arm. Both of the shields used in
this literature are conductors, so the loss through a layer of thickness t
is exp(-t/delta) in amplitude, or 8.686 t/delta decibels. Inverting that,
a layer first reaches A decibels at f = 1 / (pi mu0 sigma delta^2) with
delta = 8.686 t / A, which makes the comparison between two shields a matter
of sigma t^2 alone. For a half-millimetre copper sheet (resistivity from the
International Annealed Copper Standard) against a hundred metres of seawater
(conductivity from PSS-78) the ratio of the two cutoffs is 2960 at every
target: the water reaches 20 dB at 31 Hz where the sheet needs 93 kHz. A
Faraday cage of that kind therefore removes radio and nothing a brain emits,
while the water removes the gamma band. The conduction form used here holds
while sigma >> omega epsilon, which for seawater means below about 1 GHz and
for copper well into the infrared, so the optical row is indicative only.
Mu-metal is not modelled: it shunts flux rather than absorbing it, so its
shielding factor comes from its permeability and geometry, not from a skin
depth, and it has to be measured rather than derived here.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402
from _carriers import BANDS, MU0, skin_depth  # noqa: E402

SIGMA_SEA = 4.2914        # S/m, standard seawater, PSS-78 (salinity 35, 15 C, 1 atm)
RHO_CU_IACS = 1.7241e-8   # ohm m at 20 C, International Annealed Copper Standard
T_SHEET = 0.5e-3          # m, a half-millimetre copper sheet
D_SEA = 100.0             # m, depth of a submersible
NEPER_DB = 20.0 / np.log(10.0)   # 8.6859, nepers to decibels


def attenuation_dB(f, thickness, sigma):
    """Amplitude loss through a conducting layer, in decibels."""
    return NEPER_DB * thickness / skin_depth(f, sigma)


def cutoff_frequency(target_dB, thickness, sigma):
    """The frequency at which that layer first reaches target_dB."""
    delta = NEPER_DB * thickness / target_dB
    return 1.0 / (np.pi * MU0 * sigma * delta ** 2)


def shield_block():
    print()
    print("what a shield actually removes, band by band")
    print("  (amplitude loss in dB; a conducting layer, so skin effect governs)")
    sigma_cu = 1.0 / RHO_CU_IACS
    print("  %-14s %10s %12s %12s" % ("band", "f (Hz)", "0.5 mm Cu", "100 m sea"))
    for name, f in BANDS.items():
        print("  %-14s %10.3g %10.1f dB %9.1f dB"
              % (name, f, attenuation_dB(f, T_SHEET, sigma_cu),
                 attenuation_dB(f, D_SEA, SIGMA_SEA)))
    print()
    for target in (3.0, 20.0, 60.0):
        f_cu = cutoff_frequency(target, T_SHEET, sigma_cu)
        f_sea = cutoff_frequency(target, D_SEA, SIGMA_SEA)
        print("  to reach %4.0f dB the copper sheet needs f > %9.3g Hz, "
              "the water f > %7.3g Hz (ratio %6.0f)"
              % (target, f_cu, f_sea, f_cu / f_sea))
    print()
    print("  so the water is the better test by a wide margin, and it is the only")
    print("  one of the two that reaches the brain's own rhythms at all.")
    print("  (the conduction form holds while sigma >> omega epsilon: below about")
    print("   1 GHz in water, so the last row is indicative only.)")

    # the copper sheet must be useless where the brain radiates
    assert attenuation_dB(10.0, T_SHEET, sigma_cu) < 1.0, \
        "a thin copper sheet cannot touch a 10 Hz field"
    # the water must bite into the gamma band
    assert attenuation_dB(40.0, D_SEA, SIGMA_SEA) > 20.0, \
        "a hundred metres of water should remove 40 Hz"
    # and the ordering of the two cutoffs must not depend on the target chosen
    ratios = [cutoff_frequency(x, T_SHEET, 1.0 / RHO_CU_IACS)
              / cutoff_frequency(x, D_SEA, SIGMA_SEA) for x in (3.0, 20.0, 60.0)]
    assert max(ratios) - min(ratios) < 1e-6 * max(ratios), \
        "the ratio of the two cutoffs is set by the layers alone, not by the target"
    print("  (the ratio is the same at every target: %.0f)" % ratios[0])
    return ratios[0]


def main(quick=False):
    ratio = shield_block()
    sigma_cu = 1.0 / RHO_CU_IACS
    f = np.logspace(0, 7, 60 if quick else 200)
    print(f"\n[figure] the water reaches any given loss at a frequency {ratio:.0f} times lower than the copper sheet does")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.loglog(f, attenuation_dB(f, T_SHEET, sigma_cu), label="0.5 mm copper sheet")
    ax.loglog(f, attenuation_dB(f, D_SEA, SIGMA_SEA), label="100 m of seawater")
    ax.axhline(20.0, color="k", lw=0.6, ls="--")
    ax.axvspan(1.0, 100.0, color="grey", alpha=0.2, label="the brain's own rhythms")
    ax.set(xlabel="frequency (Hz)", ylabel="loss (dB)", title="A screened room stops radio, not a brain rhythm")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
