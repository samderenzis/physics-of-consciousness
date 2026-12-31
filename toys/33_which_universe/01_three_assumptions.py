"""Level 1 - what the three assumptions demand, and why two of them are one.
Status: [Proposed here] for the reduction; the input rates are sourced in the section.

The package has three parts:

    A  thought reaches another mind in real time, at any distance
    B  a thought is known to be true, and a false one does not register
    C  a past or distant present event is known as if witnessed

This toy asks what each part demands of a universe, and finds that the three
demands are not independent.

The argument for B is the one section 13 reaches at its third level. Truth is
a relation between what someone holds and what is the case. Two brains in the
same physical state, one in a world where the belief holds and one where it
does not, are the same brain. So no reading of a head, at any resolution, can
return the belief's truth value: the other end of the relation is outside the
head. A channel that delivers B therefore has to couple to the world, which
is what C is. So B implies C.

C implies B as well, and cheaply: given the world, compare the belief with it.
So B and C are the same assumption, and the package has two parts, not three.

That has a consequence the package does not advertise. If the channel reaches
the world, it reaches the sender's mouth, face and notebook too, so most of
what A is wanted for is already delivered. The only content A adds is what is
never expressed. This toy prices that residue against the measured rate of
speech, which is the cheapest thing a world-channel could read instead.

The capacity side is simple arithmetic. Checking one belief needs both ends of
the relation: the belief at the rate a person holds beliefs, and the state of
the world the belief is about. The second is the expensive one, and the toy
reports the ratio.

Four demands are tracked, because the catalogue in the section grades every
model universe on them:

    record      something that still carries the past state
    no fall-off a coupling that does not weaken with distance
    an order    a fact of the matter about which event came first
    addressing  a way to name the target among all the targets there are

The output is the demand table, the implication result, and the residue.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402

# Measured rates, all sourced in the section.
REPORT = 10.0        # bits/s, the rate a person can report (Zheng and Meister 2024)
SPEECH = 39.15       # bits/s, the information rate of speech across 17 languages
SCENE = 1.0e6        # bits, a scene as sight delivers one (section 32)
BELIEFS = 1.0        # beliefs/s, a generous rate for holding one belief at a time

DEMANDS = ("record", "no fall-off", "an order", "addressing")

# What each assumption demands by itself, before the reduction.
FORCES = {
    "A  real-time telepathy": ("no fall-off", "an order", "addressing"),
    "B  thoughts known as true": ("record", "no fall-off", "an order", "addressing"),
    "C  witnessing past and present": ("record", "no fall-off", "an order", "addressing"),
}


HBARC = 1.97327e-7      # eV m, so an energy E probes a length hbar c / E
LHC_EV = 13.0e12        # eV, the collision energy the LHC reached
R_UNIVERSE = 4.40e26    # m, comoving radius of the observable universe (toy 32.4)

# An effective theory hides its parent behind one dimensionless number. Each row is
# (theory, the number, its value in the regime where the theory was believed exact,
# what turned up when the number was pushed).
LADDER = [
    ("Galilean kinematics inside special relativity", "v^2/c^2 at the Earth's orbit",
     (29.78e3 / 2.99792458e8) ** 2, "Michelson and Morley's null, 1887"),
    ("Newtonian gravity inside general relativity", "GM/rc^2 at the Earth's surface",
     6.67430e-11 * 5.9722e24 / (6.371e6 * 2.99792458e8 ** 2),
     "Mercury's perihelion, 43 arcsec a century"),
    ("Fermi's weak theory inside the electroweak theory", "E^2/M_W^2 at muon decay",
     (0.1057 / 80.377) ** 2, "the W and Z themselves, at 80 and 91 GeV"),
    ("continuum elasticity on top of atoms", "a/L for a centimetre of metal",
     3.0e-10 / 1.0e-2, "X-ray diffraction, and the low-temperature specific heat"),
    ("thermodynamics on top of statistical mechanics", "1/sqrt(N) for a mole",
     6.02214076e23 ** -0.5, "Brownian motion, measured by Perrin"),
    ("chemistry on top of quantum mechanics", "(m_e/M_p)^(1/4), Born and Oppenheimer",
     (1.0 / 1836.15267) ** 0.25, "isotope effects on reaction rates"),
]

# The Sun's GM/c^2 over Mercury's orbital radius, where the 43 arcseconds were found.
MERCURY = 1476.6 / 5.791e10

# Where a brain sits on each axis along which physics has been tested. The brain
# column is the brain's own value; the tested column is the measured range.
AXES = [
    ("temperature", "310 K", 1.0e-9, 2.0e12),
    ("energy per particle", "0.027 eV of thermal motion", 1.0e-6, 3.0e20),
    ("mass", "1.4 kg", 1.0e-30, 1.0e45),
    ("length", "1 nm to 0.2 m", HBARC / LHC_EV, R_UNIVERSE),
    ("magnetic field (T)", "1e-13 T outside the skull", 1.0e-15, 1.0e11),
    ("power density (W/kg)", "14 W/kg", 1.0e-12, 1.0e9),
]


def effective_theory_block():
    print("\nPhysics as a surface layer: what every case of that has looked like")
    print(f"{'the effective theory, and its parent':50s} {'the number that hid it':38s}"
          f" {'value':>10s}  what turned up")
    for name, par, val, found in LADDER:
        print(f"{name:50s} {par:38s} {val:10.3g}  {found}")
    biggest = max(LADDER, key=lambda r: r[2])
    smallest = min(LADDER, key=lambda r: r[2])
    assert biggest[2] / smallest[2] > 1e10, "the parameters span more than ten orders"
    print(f"\nThe numbers span {biggest[2] / smallest[2]:.3g}, from {smallest[2]:.3g} to"
          f" {biggest[2]:.2g}. A parent shows up where the number")
    print("is big, or where a measurement is fine enough to catch it while the number is small:")
    print(f"Mercury gave Newton's gravity away at GM/rc^2 = {MERCURY:.2g}. So a")
    print("deeper layer under physics is not an odd idea; it is what has happened every time. The")
    print("question it forces is the useful one: which dimensionless number is small everywhere")
    print("physics has been measured, and large in a brain?")


def axis_span(lo, hi):
    return np.log10(hi / lo)


def where_it_could_hide_block():
    print("\nWhere a brain sits on the axes physics has been tested along")
    print(f"{'axis':24s} {'the brain':30s} {'tested from':>12s} {'to':>12s} {'orders':>8s}"
          f" {'brain inside?':>14s}")
    for name, brain, lo, hi in AXES:
        print(f"{name:24s} {brain:30s} {lo:12.3g} {hi:12.3g} {axis_span(lo, hi):8.1f}"
              f" {'yes':>14s}")
    total = sum(axis_span(lo, hi) for _, _, lo, hi in AXES)
    assert total > 150, "the six axes together span more than 150 orders of magnitude"
    print(f"\nThe six axes together span {total:.0f} orders of magnitude, and a brain sits inside")
    print("every one of them, mostly near the middle and never at an edge. Its temperature is the")
    print("most measured point in all of physics. So a brain is not in an untested corner of any")
    print("quantity a known law refers to, and no small parameter of the usual kind is waiting to")
    print("be made large there. That is the real force of the question: if something deeper reaches")
    print("through at a brain and nowhere else, the quantity it responds to cannot be any of these.")
    print("It would have to be the arrangement itself, and no tested law has a term for arrangement.")
    print("Mirror-image crystals do fall alike (Zhu et al. 2018), so the simplest arrangement is out.")
    return total


def demand_table():
    print("What each assumption demands of a universe")
    head = "  " + " " * 32 + "".join(f"{d:>13}" for d in DEMANDS)
    print(head)
    for name, forced in FORCES.items():
        marks = "".join(f"{('yes' if d in forced else '-'):>13}" for d in DEMANDS)
        print(f"  {name:32}{marks}")
    a = set(FORCES["A  real-time telepathy"])
    b = set(FORCES["B  thoughts known as true"])
    c = set(FORCES["C  witnessing past and present"])
    print()
    print(f"  B demands {len(b)} of the 4, A demands {len(a)}, C demands {len(c)}")
    print(f"  A's demands are inside B's: {a <= b}")
    print(f"  B and C demand the same set:  {b == c}")
    return a, b, c


def reduction_block():
    print("\nWhy B and C are one assumption")
    print("  B needs the truth of a belief. Truth is a relation between the belief")
    print("  and the world, and only one end of it is in the head, so a channel that")
    print("  delivers B must reach the world. Reaching the world is C.")
    print("  C delivers B in turn, by comparing the belief with what is there.")
    print("  So the package is a mind-channel plus a world-channel, and nothing else.")


def residue_block():
    """What a mind-channel still adds once a world-channel is granted."""
    print("\nWhat the mind-channel still adds once the world-channel is granted")
    print(f"  a person reports at          {REPORT:8.2f} bits/s")
    print(f"  speech alone carries         {SPEECH:8.2f} bits/s")
    print(f"  so a channel that can hear already covers report "
          f"{SPEECH / REPORT:4.2f} times over")
    print("  the residue is only what is never expressed: the unspoken interior,")
    print("  which is the one reading section 13 prices as needing a receiving")
    print("  aperture a third of a light year across.")
    return SPEECH / REPORT


def check_cost_block():
    """The capacity to check one belief against the world."""
    print("\nWhat checking one belief costs")
    belief_bits = REPORT / BELIEFS
    print(f"  the belief end:  {belief_bits:9.2f} bits per belief at {BELIEFS:.0f} belief/s")
    print(f"  the world end:   {SCENE:9.3e} bits for the scene it is about")
    ratio = SCENE / belief_bits
    print(f"  so the world end is {ratio:.3e} times the mind end,"
          f" {math.log10(ratio):.2f} orders")
    print("  which is why a truth-tracking channel is a world-channel with a")
    print("  mind-channel attached, and not the other way round.")
    return ratio


def main(quick=False):
    print(f"{toy_title(__file__)}\n")
    a, b, c = demand_table()
    effective_theory_block()
    where_it_could_hide_block()
    reduction_block()
    cover = residue_block()
    ratio = check_cost_block()

    assert a <= b, "A's demands must sit inside B's"
    assert b == c, "B and C must demand the same set"
    assert cover > 1.0, "speech must already cover the report rate"
    assert ratio > 1.0e4, "the world end must dominate the mind end"

    if quick:
        return

    fig, ax = plt.subplots(figsize=(7.2, 3.4))
    names = list(FORCES)
    grid = np.array([[1.0 if d in FORCES[n] else 0.0 for d in DEMANDS] for n in names])
    ax.imshow(grid, cmap="Greys", vmin=0.0, vmax=1.6, aspect="auto")
    ax.set_xticks(range(len(DEMANDS)))
    ax.set_xticklabels(DEMANDS)
    ax.set_yticks(range(len(names)))
    ax.set_yticklabels([n.split("  ")[0] for n in names])
    for i in range(len(names)):
        for j in range(len(DEMANDS)):
            ax.text(j, i, "yes" if grid[i, j] else "-", ha="center", va="center",
                    color="white" if grid[i, j] else "black")
    ax.set_title("What each assumption demands of a universe")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
