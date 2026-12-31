"""Level 5 - what the published bounds leave each way of getting round the problem.
Status: [Speculative] (labels as in the README's label table).

Three routes are priced against measurements already made. The first is a shortcut through
an extra dimension. Lee et al. (2020) took torsion-balance data between 52 um and
3.0 mm and report that the largest extra dimension must have a toroidal
radius below 30 um and that any gravitational-strength Yukawa interaction
must have a range below 38.6 um. A bulk whose only length is of that order
can shorten a path on the brane by at most that length, so across the Earth
it saves 2.4e-12 of the distance, about 1e-13 s against a light time of
42.5 ms. For the shortcut to do the work asked of it the dimension would
have to be 4.2e11 times larger than the bound, which is wider than the Earth
it was meant to cross. A flat compact bulk gives no shortcut at all, since
the brane path is already the straight line; a warped bulk can, but its one
length is the AdS curvature radius, which the same experiment bounds the
same way.

The second block asks each framework for a rate instead of a field, because a rate is
what the published bounds limit. The third prices the one published change to quantum
theory that would allow a signal at all, matter out of quantum equilibrium, by the
departure that each claimed effect would need.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, HBAR, H, QE, C  # noqa: E402
from _carriers import (CORTEX_FIELD, HBAR_EVS, L_EARTH, PLANCK_EVS, P_BRAIN,  # noqa: E402
                       compton_range, field_from_density)

R_EXTRA_MAX = 30.0e-6     # m, largest toroidal extra dimension, Lee et al. 2020
LAMBDA_MAX = 38.6e-6      # m, longest gravitational-strength Yukawa range, same paper
F_GAMMA_BULK = 40.0       # Hz, the fastest brain rhythm worth asking the bulk for
DE_NONLINEAR = 2.4e-20            # eV, bound on any non-linear contribution to the
                                  # 9Be+ nuclear spin energy (Bollinger et al. 1991)
GANZFELD_K = 4                    # options in the standard forced choice (section 13)
GANZFELD_H = 0.32                 # hit rate the meta-analyses report (section 13)
SESSION_S = 1800.0                # s, one trial per half-hour session (section 13)
THOUGHT_RATE = 10.0               # bits/s, what a person can report (section 13)
TMS_FIELD = 100.0                 # mV/mm, a magnetic stimulation pulse (toy 13.2); the
                                  # channel ceiling is computed from it below rather than
                                  # copied, because a rounded copy drifts from its source
BAND_CORTEX = 100.0               # Hz, the band the 1 mV/mm threshold is quoted in
YEAR_S = 3.15576e7

# Pricing the one route that a published modification of physics actually permits.
# Valentini's signal-locality result: a deterministic hidden-variables theory that matches
# quantum statistics in equilibrium predicts instantaneous signals at the statistical level
# out of equilibrium, with the signal running from 0 to 100 per cent of outcomes as the
# distribution departs from the Born rule. So the route is not a guess, and that makes it
# priceable: a claimed effect size fixes the departure the matter has to carry.
CLAIMED = {
    "ganzfeld, newest meta-analysis": (0.068, 0.25),
    "ganzfeld, as the positive reviews state it": (0.070, 0.25),
    "forced-choice precognition, Bem's meta-analysis": (0.0307, 0.50),
    "the largest preregistered test": (0.0007, 0.50),
}


def kk_first_mode(radius):
    """Rest energy (eV) of the lowest travelling mode of a bulk compact at `radius`.

    A field on a circle of radius R has momentum quantised as n hbar / R along it,
    which a four-dimensional observer reads as a tower of masses n hbar c / R. The
    n = 0 mode is the ordinary four-dimensional field; the first one that moves in
    the bulk is n = 1, and anything driven below its frequency is evanescent.
    """
    return HBAR_EVS * C / radius


def bulk_saving(scale, length=L_EARTH):
    """Most a bulk whose only scale is `scale` could shorten a brane path."""
    return scale / length


def bulk_block():
    print()
    print("what the torsion-balance bound leaves of a bulk shortcut")
    t_light = L_EARTH / C
    print("  light across the Earth:                    %8.2f ms" % (t_light * 1e3))
    print("  largest extra dimension still allowed:     %8.1f um" % (R_EXTRA_MAX * 1e6))
    print("  longest gravitational Yukawa still allowed:%8.1f um" % (LAMBDA_MAX * 1e6))
    print("  most such a bulk could shorten the path:   %8.3g of it (%.2g s)"
          % (bulk_saving(R_EXTRA_MAX), R_EXTRA_MAX / C))
    need = L_EARTH / R_EXTRA_MAX
    print("  to shorten it outright the dimension would have to be %.2g times larger," % need)
    print("  which is %.3g m, or wider than the Earth it was meant to cross." % L_EARTH)
    print("  separation at which such a bulk could matter: about %.0f um" % (R_EXTRA_MAX * 1e6))
    # The section states what that bound means as an energy and derived it in the prose.
    # A length bound is a mass bound: the first travelling mode of a dimension of size R
    # sits at hbar c / R, so the bound puts the lightest bulk messenger here.
    first_mode = HBAR * C / R_EXTRA_MAX
    print("  lightest mode such a dimension could carry: %8.3f meV (%.3e Hz)"
          % (first_mode / QE * 1e3, first_mode / H))
    print("  which is the bound read as a mass rather than a length, and it sits")
    print("  far above any rhythm a brain runs, so nothing in a head can excite it.")
    assert abs(first_mode / QE * 1e3 - 6.578) < 0.01, \
        "the section states this mode as 6.578 meV"

    # the saving must be utterly negligible on the scale that matters
    assert bulk_saving(R_EXTRA_MAX) < 1e-10, \
        "a 30 micron bulk cannot shorten an Earth-sized path"
    # and the required size must exceed the bound by at least ten orders of magnitude
    assert need > 1e11, "the required dimension must dwarf the measured bound"
    # a gravitational-strength fifth force is shorter-ranged than a human hair
    assert LAMBDA_MAX < 1e-4, "no gravitational-strength force reaches a millimetre"
    print("  (a flat compact bulk gives no shortcut at all: the brane path is already")
    print("   the straight line, so a shortcut needs warping, and the warped case has")
    print("   the same single length in it, bounded by the same experiment.)")

    # The same bound, read as a mass rather than a length. A dimension compact at
    # radius R gives every bulk field a tower of modes at n hbar c / R, so the
    # lowest mode that travels in the bulk at all has that rest energy. Below it
    # nothing propagates: the mode is evanescent and falls as exp(-z / R), the
    # reduced Compton wavelength of the first mode being R itself.
    gap_eV = kk_first_mode(R_EXTRA_MAX)
    gap_Hz = gap_eV / PLANCK_EVS
    print()
    print("  the same bound read as a mass gap, not a length")
    print("    first bulk mode at radius %.0f um:  %.4g eV  (%.3e Hz)"
          % (R_EXTRA_MAX * 1e6, gap_eV, gap_Hz))
    print("    its reduced Compton wavelength:   %.3e m, which is the radius itself"
          % compton_range(gap_eV))
    print("    a %.0f Hz brain rhythm sits %.3e below that gap, so it excites no"
          % (F_GAMMA_BULK, gap_Hz / F_GAMMA_BULK))
    print("    travelling bulk mode and decays as exp(-z/R) instead:")
    for lbl, z in (("across a head, 0.2 m", 0.2), ("a room, 10 m", 10.0),
                   ("the Earth, 12,742 km", L_EARTH)):
        print("      %-22s exponent %.3e  (e-foldings)" % (lbl, z / R_EXTRA_MAX))
    print("    so for any compact bulk at this bound the shortcut carries nothing at")
    print("    brain frequencies, whatever its geometry, which is a stronger statement")
    print("    than the path-length one above and does not assume a flat brane.")
    print("    The escape is the zero mode, which is the ordinary four-dimensional")
    print("    field and takes no shortcut, or an infinite warped bulk, which has no")
    print("    gap and pays instead in coupling; this toy does not price that case.")

    assert abs(compton_range(gap_eV) / R_EXTRA_MAX - 1.0) < 1e-12, \
        "the first mode's reduced Compton wavelength has to be the radius"
    assert gap_Hz / F_GAMMA_BULK > 1e9, \
        "the mass gap has to sit far above any brain rhythm for this reading to hold"
    assert 0.2 / R_EXTRA_MAX > 1e3, \
        "even one head's width has to be thousands of e-foldings of suppression"


def bits_per_trial(k=GANZFELD_K, h=GANZFELD_H):
    """Information in one forced choice of k options at hit rate h (section 13)."""
    return np.log2(k) + h * np.log2(h) + (1.0 - h) * np.log2((1.0 - h) / (k - 1))


def nonlinear_rate(dE=DE_NONLINEAR):
    """Distinguishable states a second a non-linear term of energy dE can produce.

    A non-linear evolution signals by shifting the far state's energy, and two
    states separated by dE take at least h / (4 dE) to become distinguishable
    (the same Margolus-Levitin arithmetic section 32 uses). Taking the most
    generous reading, one state per cycle, the rate is dE / h.
    """
    return dE / PLANCK_EVS


def carrier_rate(field, floor=CORTEX_FIELD, band=BAND_CORTEX):
    """Shannon capacity of one arriving field, in the convention of toy 13.2.

    The 1 mV/mm threshold is the field that gives unit signal-to-noise in the
    cortical band, so a field is read as a ratio to it and power as its square.
    """
    return band * np.log2(1.0 + (field / floor) ** 2)


def rate_block():
    """What rate each framework could carry, not only what field it needs.

    The frameworks in section 22 are usually compared by the quantity they
    require: an extra dimension, a non-linear term, a field that does not fall
    off. A required field is cheap to supply, because any framework can be
    given a stronger coupling. A required rate is not, because a rate is what
    the published bounds actually limit. This block asks each framework for a
    rate and compares it with the three the study already uses.
    """
    lab = bits_per_trial() / SESSION_S
    ladder = (("the published effect", lab),
              ("a shared thought", THOUGHT_RATE),
              ("one distant channel", carrier_rate(TMS_FIELD)))
    print("\nthe rate ladder, as sections 13 and 32 state it")
    for name, r in ladder:
        print(f"  {name:22s} {r:10.3e} bits/s")
    print(f"  the published effect is {bits_per_trial():.4f} bits in a trial once a half hour")

    nu = nonlinear_rate()
    ceiling = field_from_density(P_BRAIN / (4.0 * np.pi * L_EARTH ** 2))
    cap = carrier_rate(ceiling)
    print("\nwhat the strongest published bound leaves each framework, as a rate")
    print(f"  signalling quantum mechanics: a non-linear term below {DE_NONLINEAR:.1e} eV is")
    print(f"    {nu * 1e6:.2f} uHz, so at most {nu:.3e} bits/s, one state every"
          f" {1.0 / nu / 86400.0:.1f} days")
    print(f"  any arriving carrier: the antipodal ceiling field {ceiling:.3e} mV/mm carries")
    print(f"    {cap:.3e} bits/s in a {BAND_CORTEX:.0f} Hz band, one bit every"
          f" {1.0 / cap / YEAR_S:.1f} years")

    print("\nagainst the ladder, as a shortfall")
    print(f"  {'rate wanted':22s} {'signalling QM':>14s} {'any carrier':>14s}")
    for name, r in ladder:
        print(f"  {name:22s} {r / nu:14.2e} {r / cap:14.2e}")
    print(f"  so the published effect is {lab / nu:.2f} times the non-linear bound, too close to call,")
    print(f"  and over the carrier ceiling by {lab / cap:.2e}. A shared thought is far over both.")

    field_needed = CORTEX_FIELD * np.sqrt(2.0 ** (lab / BAND_CORTEX) - 1.0)
    field_short = field_needed / ceiling
    print(f"\n  the carrier column is the fall-off result squared: the published effect needs")
    print(f"  {field_needed:.3e} mV/mm, which is {field_short:.2f} times the antipodal ceiling,")
    print(f"  and {field_short:.2f} squared is {field_short ** 2:.4e} against the {lab / cap:.4e} above,")
    print("  because at low signal capacity follows power and power follows the square")
    assert abs(field_short ** 2 / (lab / cap) - 1.0) < 0.01, "rate and field readings disagree"
    assert 1.0 < lab / nu < 3.0, "the non-linear bound and the published effect are the same size"
    assert THOUGHT_RATE / nu > 1e6, "a shared thought is far over the non-linear bound"
    print("\n  three of the eight frameworks carry no bound at all (hidden variables,")
    print("  retrocausality, emergent spacetime), and three carry a bound on something")
    print("  that is not a capacity: the torsion balance bounds a length for the bulk and")
    print("  the leakage rows, and the two-photon experiments bound a speed for the frame,")
    print("  so for six of the eight a rate cannot yet be asked for.")
    gap_Hz = kk_first_mode(R_EXTRA_MAX) / PLANCK_EVS
    print(f"  The bulk row is the exception among those six: read as a mass gap rather")
    print(f"  than a length, the same bound puts the first travelling bulk mode at")
    print(f"  {gap_Hz:.3e} Hz, so a brain rhythm excites nothing that travels there and the")
    print(f"  row is excluded outright rather than merely unbounded (see the bulk block).")
    return ladder, nu, cap


def departure_needed(excess, chance):
    """The fraction of maximal signalling a claimed excess asks the matter to carry."""
    return excess / (1.0 - chance)


def nonequilibrium_block(claimed=CLAIMED):
    """What each claimed effect asks of the matter, if it runs on non-equilibrium."""
    print("\nwhat the non-equilibrium route costs, priced from the claimed effects")
    worst = 0.0
    for name, (excess, chance) in claimed.items():
        frac = departure_needed(excess, chance)
        worst = max(worst, frac)
        print(f"    {name:44s} {excess * 100:5.2f} points above {chance:.2f}"
              f" -> {frac * 100:5.2f} % of maximal signalling")
    print("    Valentini's signal fraction runs from 0 to 100 per cent of outcomes as the")
    print("    distribution leaves the Born rule, so these are the departures the matter")
    print(f"    has to be carrying, up to {worst * 100:.1f} per cent for the strongest claim.")
    print("    Two things follow, and they pull against each other.")
    print("    First, in this route's favour: a few per cent is not an absurd number. The")
    print("    route does not ask for a new force or a new dimension, and it is the only")
    print("    published modification of physics that permits a usable signal at all.")
    print("    Second, against it: non-equilibrium is a property of the particles, not of")
    print("    their arrangement. The same carbon, oxygen and nitrogen is used in every")
    print("    laboratory, so matter a few per cent out of equilibrium would show a few")
    print("    per cent of departure from the Born rule in any experiment that used it,")
    print("    and no experiment shows one. That is the same objection the configuration")
    print("    argument meets elsewhere in this study, now with a number on it: the route")
    print("    needs a property of brain matter that brain matter cannot have privately.")
    print("    And the literature's own account of where non-equilibrium survives is")
    print("    relics that decoupled in the early universe, not tissue built from matter")
    print("    that equilibrated long before the Earth formed.")
    return worst


def main(quick=False):
    bulk_block()
    ladder, nonlinear, ceiling = rate_block()
    worst = nonequilibrium_block()
    print()
    print(f"[figure] the non-equilibrium route asks brain matter to sit up to {worst * 100:.1f} per cent out of quantum equilibrium,")
    print("         a property of the particles rather than their arrangement, so the same matter would show it in any laboratory")
    fig, ax = plt.subplots(figsize=(6.5, 4), dpi=80 if quick else 100)
    x = np.arange(len(ladder))
    ax.bar(x - 0.2, [r / nonlinear for _, r in ladder], width=0.4, label="a non-linear quantum theory")
    ax.bar(x + 0.2, [r / ceiling for _, r in ladder], width=0.4, label="any arriving carrier")
    ax.axhline(1.0, color="k", lw=0.6)
    ax.set_yscale("log")
    ax.set_xticks(x)
    ax.set_xticklabels([n for n, _ in ladder])
    ax.set(ylabel="times over what the bound allows", title="How far each rate is past the published bounds")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
