"""Level 1 - how large a hidden volume makes a strong coupling look this weak.
Status: [Established] for the extra-dimension arithmetic; [Speculative] for the analogy.

Gravity is the standard case of something that looks feeble here and need not be
feeble anywhere. In the large-extra-dimension picture (Arkani-Hamed, Dimopoulos
and Dvali 1998) the true scale of gravity is near the electroweak scale, and the
Planck mass we measure is an artefact of the field spreading into n extra
dimensions of size R:

    M_Pl^2 = M_*^(2+n) R^n

so

    R = (hbar c / M_*) (M_Pl / M_*)^(2/n)

The apparent weakness is then a volume effect and nothing about the coupling.
This toy works out R for a true scale of 1 and 10 TeV, for n = 1 to 6, and marks
each against the shortest distance at which the inverse-square law has been
tested, which section 22 gives as 38.6 micrometres from a torsion balance.

The result is the useful part of the analogy, and it cuts against the idea as
often as for it. One extra dimension is excluded by the solar system. Two are
excluded by the torsion balance at a true scale of 1 TeV. From three upward the
size drops below anything a balance reaches, and colliders take over: ATLAS (2021)
excludes true scales below 11.2 TeV for two dimensions and 5.9 TeV for six. The
picture survives only by moving its scale up, which is what a diluted
consciousness that names no scale does from the start.

What the analogy says, read honestly, is that a dilution story owes two numbers:
a true scale and a volume. Give both and it predicts a deviation at a stated
distance. Give neither and it predicts nothing, because any apparent weakness can
be matched by some choice of the pair.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402

HBARC = 1.97327e-7       # eV m
M_PL = 2.435e27          # eV, the reduced Planck mass, section 23's convention
TORSION = 38.6e-6        # m, shortest distance the inverse-square law is tested to
SOLAR = 1.0e9            # m, a generous bound from solar-system dynamics
LHC_TEV = 5.9            # TeV, ATLAS 2021's weakest published bound (six dimensions; 11.2 for two)
DIMENSIONS = (1, 2, 3, 4, 6)
SCALES_TEV = (1.0, 10.0)


def radius(m_star_ev, n):
    """The size each extra dimension needs, for a true scale m_star_ev."""
    return HBARC / m_star_ev * (M_PL / m_star_ev) ** (2.0 / n)


def dilution_block():
    """Print R for each true scale and dimension count, and return the n=2 case."""
    print("A strong coupling, diluted into n hidden dimensions of size R, looks as")
    print("weak here as gravity does. What size would R have to be?\n")
    two = None
    for tev in SCALES_TEV:
        m = tev * 1e12
        print(f"  true scale {tev:.0f} TeV")
        for n in DIMENSIONS:
            r = radius(m, n)
            if r > SOLAR:
                verdict = "excluded by the solar system"
            elif r > TORSION:
                verdict = f"excluded: {r / TORSION:.0f} times the torsion-balance reach"
            else:
                verdict = f"{TORSION / r:.3g} times under the balance's reach"
                if tev < LHC_TEV:
                    verdict += ", but excluded by colliders"
            print(f"    n = {n}: R = {r:.3g} m   {verdict}")
            if tev == 1.0 and n == 2:
                two = r
        print()
    print("So a balance tests n = 2 and colliders test the rest, and every version at")
    print("1 TeV is gone. That is the shape of every dilution story: it predicts")
    print("something only when it names a scale, and then it can be ruled out.\n")
    return two


def owed_block(r_two):
    """What a dilution account of consciousness would owe, by the same arithmetic."""
    print("Read as an analogy, the arithmetic says what such an account owes.")
    print("Two numbers fix everything: a true scale and a volume. Fix the apparent")
    print("strength alone and n is free, so any weakness can be fitted.\n")
    ratio = r_two / TORSION
    print(f"  n = 2 at 1 TeV needs R = {r_two * 1e3:.2f} mm, which is {ratio:.0f} times")
    print(f"  the {TORSION * 1e6:.1f} micrometre reach of the torsion balance, so it is")
    print("  already excluded. That is what a prediction looks like.")
    print("  A consciousness diluted by an unspecified volume names no distance, so")
    print("  no experiment can fail it. The analogy is a demand, not a defence.\n")
    return ratio


def main(quick=False):
    print(toy_title(__file__))
    print()
    r_two = dilution_block()
    ratio = owed_block(r_two)
    print(f"That excluded case overshoots the shortest tested distance by {ratio:.0f}")
    print("times, which is what it means for a dilution story to say something.\n")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    for tev in SCALES_TEV:
        m = tev * 1e12
        rs = [radius(m, n) for n in DIMENSIONS]
        ax.semilogy(DIMENSIONS, rs, "o-", label=f"true scale {tev:.0f} TeV")
    ax.axhline(TORSION, ls="--", color="grey")
    ax.text(DIMENSIONS[-1], TORSION * 1.6, "shortest tested distance",
            ha="right", fontsize=8, color="grey")
    ax.set_xlabel("hidden dimensions, n")
    ax.set_ylabel("size each one needs, m")
    ax.set_title("A strong coupling looks weak only while the volume is large")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
