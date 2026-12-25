"""Level 3 - the one magnetic field known to move a sense organ, scaled down.
Status: [Established] for the effect and its field dependence, [Derived here] for the pressures.

Roberts et al. (2011) found that people inside a strong MRI magnet develop a
sustained nystagmus: the eyes drift with the static field present and stop
when it is removed. The effect grew with field strength, reversed with the
polarity of the magnet, changed with head orientation, and was absent in
people with no labyrinthine function. Their explanation is a Lorentz force:
the ionic current that the dark cells push through the endolymph sits in the
field, and the resulting force per unit volume, f = J x B, presses on the
cupula.

This matters for the field theories in this study, because it is the clearest
case of a magnetic field changing what a person experiences through known
physics, with no new mechanism needed. So it also sets a scale. The toy runs
that scale down from an MRI magnet to the fields the field theories actually
invoke.

The pressures are derived here, not taken from the paper. The assumptions are
printed with them. The headline result is the ratio between two fields, and
the ratio does not depend on the assumed current density at all, because the
current density cancels. The toy demonstrates that cancellation rather than
asserting it.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

# Assumptions for the absolute numbers. These are order-of-magnitude values
# chosen here, not measurements reported by Roberts et al.
I_DARK = 1.0e-6        # A, ionic current through the endolymph
A_CUPULA = 2.0e-7      # m^2, cupula cross-section (about 0.2 mm^2)
L_COLUMN = 5.0e-3      # m, length of endolymph column the force acts along
J_DARK = I_DARK / A_CUPULA   # A/m^2

FIELDS = [
    ("MRI, 7 T", 7.0, "nystagmus reported"),
    ("MRI, 3 T", 3.0, "nystagmus reported"),
    ("MRI, 1.5 T", 1.5, "nystagmus reported"),
    ("fridge magnet at the skin", 5.0e-3, "no vestibular effect reported"),
    ("Earth's field", 5.0e-5, "no vestibular effect reported"),
    ("transcranial magnetic stimulation, mean over a pulse", 1.0e-1, "acts by induction, not this route"),
    ("Schumann resonance, section 13", 1.0e-12, "no vestibular effect reported"),
    ("brain's own field at the scalp (MEG)", 1.0e-13, "no vestibular effect reported"),
]


def lorentz_pressure(B, J=J_DARK, L=L_COLUMN):
    """Pressure across the cupula from f = J x B acting along a column of length L.

    Units: [A/m^2][T][m] = [N/m^3][m] = N/m^2 = Pa.
    """
    return J * B * L


def fmt(x):
    return f"{x:.3g}"


def main(quick=False):
    print("Assumptions for the absolute pressures (chosen here, not measured):")
    print(f"  ionic current            {fmt(I_DARK)} A")
    print(f"  cupula cross-section     {fmt(A_CUPULA)} m^2")
    print(f"  so current density       {fmt(J_DARK)} A/m^2")
    print(f"  column length            {fmt(L_COLUMN)} m")
    print("  pressure across the cupula  p = J B L")

    print("\n  field                                                 B (T)      p (Pa)    observed")
    rows = []
    for name, B, note in FIELDS:
        p = lorentz_pressure(B)
        rows.append((name, B, p, note))
        print(f"  {name:52s} {fmt(B):>9s}  {fmt(p):>10s}    {note}")

    b_mri, b_schumann = 3.0, 1.0e-12
    ratio = b_mri / b_schumann
    print(f"\nA 3 T magnet exceeds a 1 pT Schumann field by a factor of {fmt(ratio)}.")
    print("Because p is linear in B, the pressure ratio is the same number, whatever the")
    print("current density is. Checking that across four decades of assumed current density:")
    for J in (0.5, 5.0, 50.0, 500.0):
        r = lorentz_pressure(b_mri, J=J) / lorentz_pressure(b_schumann, J=J)
        print(f"  J = {J:6.1f} A/m^2   pressure ratio = {fmt(r)}")
        assert abs(r / ratio - 1.0) < 1e-9, "the ratio must not depend on J"
    print("  So the conclusion below survives any plausible error in the assumptions above.")

    print("\nWhere the threshold must lie, from the observations alone:")
    print("  The effect appears at 1.5 T and above. Nobody reports vertigo from the Earth's")
    print(f"  field, which is {fmt(1.5 / 5.0e-5)} times weaker. So the threshold for this route sits")
    print("  somewhere in that gap, and the Earth's field is already below it.")
    print(f"  A 1 pT field is a further factor of {fmt(5.0e-5 / 1.0e-12)} below the Earth's field.")
    print("  A mechanism of this kind therefore cannot be how a Schumann-scale field would")
    print("  act on a brain. Any theory in sections 13 or 20 that invokes such a field needs")
    print("  a different coupling, not this one, and should say which.")

    print("\nFalsifier for the derivation: a vestibular or perceptual effect of a static field")
    print("at or below the Earth's field, replicated, with labyrinthine origin confirmed the way")
    print("Roberts et al. confirmed it, would show the force law is not the limiting factor.")

    fig, ax = plt.subplots(figsize=(8, 4.2))
    names = [r[0] for r in rows]
    ps = [r[2] for r in rows]
    colours = ["tab:red" if "reported" == r[3][:8] else "tab:blue" for r in rows]
    colours = ["tab:red" if r[3].startswith("nystagmus") else "0.6" for r in rows]
    y = np.arange(len(rows))
    ax.barh(y, ps, color=colours)
    ax.set_yticks(y)
    ax.set_yticklabels([n if len(n) < 34 else n[:31] + "..." for n in names], fontsize=7)
    ax.set_xscale("log")
    ax.set_xlabel("pressure across the cupula from $p = JBL$ (Pa, log scale)")
    ax.set_title("red: nystagmus observed at this field. grey: no vestibular effect reported.",
                 fontsize=8)
    ax.invert_yaxis()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
