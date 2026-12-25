"""Level 4 - induced electric field: the one route a weak oscillating field has.
Status: [Established] for the threshold and the standard, [Derived here] for the scaling.

A static field acts on moving charge. An oscillating field also induces an
electric field, by Faraday's law, and that is the route by which weak
alternating magnetic fields are known to affect a person at all. The clearest
measured threshold is the magnetophosphene: a faint flicker at the edge of
vision when the head sits in an alternating field. Hirata et al. (2011)
report the classic threshold as 8.14 mT at 20 Hz, and give 53 mV/m as the
corresponding in-situ retinal electric field in the exposure standard IEEE
C95.6. That value is used here as they report it; the standard itself was not
consulted.

For a circular path of radius r in a uniform field B sin(2 pi f t), the flux
is pi r^2 B sin(2 pi f t), so the induced electromotive force is
2 pi^2 r^2 f B cos(2 pi f t), and dividing by the circumference 2 pi r gives
a field amplitude

    E = pi f r B.

The toy first checks that this reproduces the standard's own number, by
solving for the radius that turns 8.14 mT at 20 Hz into 53 mV/m. It then
applies the same law to the fields the field theories in this study invoke.
The comparison is the point: induction is linear in both f and B, so a field
a trillion times weaker is not made up for by changing the frequency within
any biological range.

A second block turns the question round, from what a field does to a person to what
an instrument can pick up from one. The best magnetometer in the literature sits
within a factor of 1.6 of the thermal noise of body tissue, which the standard review
calls the ultimate limit for a biomagnetometer, so the magnetic route is no longer
limited by the device. The block finds how far a brain's own field can be followed
before it reaches that floor, and what averaging would cost to follow it further.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

# Hirata et al. (2011), Physics in Medicine and Biology 56(13).
B_PHOSPHENE = 8.14e-3     # T
F_PHOSPHENE = 20.0        # Hz
E_IEEE = 53.0e-3          # V/m, C95.6 in-situ retinal field as reported by Hirata et al.
MODEL_EXCESS = (0.10, 0.70)   # anatomical models gave 10 to 70 % above the standard

# The receiving side: what a magnetometer can pick up, not what a field does to a person.
# Hamalainen et al. (1993), Reviews of Modern Physics 65(2), 413-497, section I.E.
B_ALPHA = 1.5e-12         # T, the alpha rhythm over posterior head, reported as 1 to 2 pT
B_EVOKED = 1.0e-13        # T, evoked fields, reported as tens to hundreds of fT
FLOOR_BODY = 1.0e-16      # T/rtHz, thermal noise of body tissue, which the same review
                          # calls "the ultimate limit for the sensitivity of a biomagnetometer"
# Dang, Maloof & Romalis, arXiv:0910.2206: 160 aT/rtHz at 40 Hz in 0.45 cm^3.
FLOOR_BEST = 1.6e-16      # T/rtHz, the best atomic magnetometer reported there
R_SCALP = 0.03            # m, sensor to source in magnetoencephalography
R_ANTIPODE = 1.2742e7     # m, the antipodal baseline this study uses elsewhere
AGE_UNIVERSE_S = 4.35e17  # s


def dipole_field(B0, r0, r):
    """A current dipole's field falls as 1/r^3."""
    return B0 * (r0 / r) ** 3


def detection_range(B0, floor, r0=R_SCALP):
    """Where a dipole field crosses a noise floor, in one second of averaging."""
    return r0 * (B0 / floor) ** (1.0 / 3.0)


def integration_time(shortfall):
    """White noise falls as 1/sqrt(t), so closing a shortfall costs its square."""
    return shortfall ** 2


def induced_E(f, B, r):
    """Amplitude of the induced electric field around a loop of radius r. Units: V/m."""
    return np.pi * f * r * B


def loop_radius(E, f, B):
    """The loop radius that makes E = pi f r B come out at E."""
    return E / (np.pi * f * B)


# name, frequency (Hz), amplitude (T), where it comes from
CASES = [
    ("magnetophosphene threshold", F_PHOSPHENE, B_PHOSPHENE, "measured threshold"),
    ("power line at 1 m, 60 Hz", 60.0, 1.0e-6, "typical environmental"),
    ("Schumann fundamental, section 13", 7.83, 1.0e-12, "invoked by a field theory"),
    ("Schumann 2nd mode", 14.3, 1.0e-12, "invoked by a field theory"),
    ("brain's own field at the scalp (MEG)", 10.0, 1.0e-13, "measured, section 20"),
    ("hypothetical 40 Hz field at MEG strength", 40.0, 1.0e-13, "invoked by a field theory"),
]


def detection_block():
    """What the best instrument in existence can reach, and where the limit sits."""
    print("The receiving side: whose limit is it, the instrument's or the body's?")
    ratio = FLOOR_BEST / FLOOR_BODY
    print(f"  best magnetometer reported   {FLOOR_BEST * 1e18:.0f} aT/rtHz at 40 Hz, in 0.45 cm^3")
    print(f"  thermal noise of body tissue {FLOOR_BODY * 1e18:.0f} aT/rtHz, the review's own"
          f" ultimate limit")
    print(f"  the device sits at           {ratio:.2f} times that floor")
    print("  So the magnetic route is no longer instrument limited. What stands in the way")
    print("  is the subject being warm, and no better magnetometer removes that.")

    print("\n  How far a brain's own field can be followed, in one second:")
    print("  signal                        at the scalp      floor used     range")
    ranges = {}
    for name, B0 in (("alpha rhythm", B_ALPHA), ("evoked field", B_EVOKED)):
        for fname, floor in (("body", FLOOR_BODY), ("device", FLOOR_BEST)):
            d = detection_range(B0, floor)
            ranges[(name, fname)] = d
            print(f"  {name:28s}  {B0 * 1e12:6.2f} pT      {fname:8s}     {d:.2f} m")
    best = max(ranges.values())
    assert best < 1.0, "the range must fall inside a metre"
    print(f"  The furthest of those is {best:.2f} m. Not kilometres: less than arm's length.")

    far = dipole_field(B_ALPHA, R_SCALP, R_ANTIPODE)
    shortfall = FLOOR_BODY / far
    t_needed = integration_time(shortfall)
    print(f"\n  At the antipodal baseline of {R_ANTIPODE / 1e3:,.0f} km the same field is"
          f" {far:.3g} T,")
    print(f"  short of the floor by {shortfall:.3g}. Averaging buys 1/sqrt(t), so closing it")
    print(f"  takes {t_needed:.3g} s, which is {t_needed / AGE_UNIVERSE_S:.3g} times the age of"
          f" the universe.")
    print("  Range grows as the sixth root of time, so doubling it costs 64 times as long.")
    doubled = integration_time((2.0 ** 3))
    assert abs(doubled - 64.0) < 1e-9, "doubling the range must cost 64 times the time"
    return best, shortfall, t_needed


def main(quick=False):
    detection_block()
    print()
    r = loop_radius(E_IEEE, F_PHOSPHENE, B_PHOSPHENE)
    print("Check the law against the published standard")
    print(f"  threshold field            {B_PHOSPHENE * 1e3:.2f} mT at {F_PHOSPHENE:.0f} Hz")
    print(f"  in-situ field for it       {E_IEEE * 1e3:.0f} mV/m (C95.6, as Hirata et al. report it)")
    print(f"  loop radius that gives it  {r * 100:.1f} cm, from r = E / (pi f B)")
    back = induced_E(F_PHOSPHENE, B_PHOSPHENE, r)
    assert abs(back - E_IEEE) < 1e-12, "the radius must reproduce the standard's field"
    print(f"  checking forwards          pi f r B = {back * 1e3:.0f} mV/m, as required")
    lo, hi = MODEL_EXCESS
    print(f"  Hirata et al. report that anatomically detailed models put the brain field"
          f" {lo:.0%} to {hi:.0%}")
    print("  above the standard's value, so a single loop radius is a simplification of"
          " their result.")

    print(f"\nThe same law at other fields, with the same {r * 100:.1f} cm loop:")
    print("  case                                           f (Hz)      B (T)     E (V/m)   vs threshold")
    rows = []
    for name, f, B, origin in CASES:
        E = induced_E(f, B, r)
        rows.append((name, f, B, E, origin))
        print(f"  {name:44s} {f:7.2f}  {B:9.1e}  {E:10.3g}   {E / E_IEEE:9.2e}")

    schumann = [row for row in rows if "Schumann fundamental" in row[0]][0]
    shortfall = E_IEEE / schumann[3]
    print(f"\nThe Schumann fundamental falls short of the measured threshold by a factor"
          f" of {shortfall:.2e}.")
    print("To close that gap by frequency alone, since E is linear in f, the field would")
    print(f"have to oscillate at about {F_PHOSPHENE * shortfall:.2e} Hz, which is far outside any")
    print("rhythm a brain produces and far above where tissue stops following a field at all.")
    print("So the shortfall cannot be argued away by picking a different brain rhythm.")

    print("\nWhat this does and does not show. It does not show that a weak field has no")
    print("effect: the phosphene threshold is a threshold for one coarse conscious report,")
    print("not for every physical consequence. It shows that any theory invoking an external")
    print("field at picotesla strength must say what couples to it, because induction at that")
    print("strength delivers a field roughly ten orders of magnitude below the weakest effect")
    print("on experience anyone has measured.")

    print("\nIt also does not touch the brain's own electric field inside the skull, and that")
    print("distinction matters for section 4. The rows above start from a magnetic flux density")
    print("measured outside the head and induce a field from it. The brain's endogenous local")
    print("field potentials are electric fields in tissue, of order volts per metre, which is")
    print(f"already above the {E_IEEE * 1e3:.0f} mV/m threshold rather than below it. So a theory built on the")
    print("brain's own field in situ is not constrained by this calculation at all; a theory")
    print("built on an external magnetic field at picotesla strength is. The MEG rows above are")
    print("the field that leaks out, not the field the tissue sits in.")

    print("\nFalsifier: a replicated perceptual or behavioural effect of an applied field at")
    print("picotesla strength, with a sham-exposure control and the exposure measured at the")
    print("head, would show that the induced-field route is not the binding constraint.")

    fig, ax = plt.subplots(figsize=(8, 4.2))
    names = [row[0] for row in rows]
    Es = [row[3] for row in rows]
    colours = ["tab:red" if "threshold" in row[4] else "0.6" for row in rows]
    y = np.arange(len(rows))
    ax.barh(y, Es, color=colours)
    ax.axvline(E_IEEE, color="k", ls="--", lw=1)
    ax.text(E_IEEE, -0.75, " measured threshold", fontsize=7, va="top")
    ax.set_yticks(y)
    ax.set_yticklabels([n if len(n) < 36 else n[:33] + "..." for n in names], fontsize=7)
    ax.set_xscale("log")
    ax.set_xlabel("induced electric field $E = \\pi f r B$ (V/m, log scale)")
    ax.set_title("red: the one field strength measured to change what a person sees", fontsize=8)
    ax.invert_yaxis()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
