"""Level 4 - the carriers that are not electromagnetic, and the receiving end.
Status: [Speculative] (labels as in the README's label table).

Toy 22.3 takes the carrier to be an ordinary electromagnetic wave. This one leaves
electromagnetism and asks what else could travel. Known
physics offers three carriers, and each fails differently. A brain's static
gravitational pull at one metre is 9.3e-11 m/s2, about ninety times what the
best superconducting gravimeter resolves, and gravity is the one carrier
nothing shields; it fails because it goes as 1/r^2, fourteen orders down at
the antipodes, and because a thinking brain's mass does not move, so there is
nothing to modulate. Gravitational radiation from a generous model of a brain
is 1.4e-42 W, which takes 7e13 years to carry one bit's worth of energy.
Potassium-40 gives the body about 4,400 neutrinos a second, and 1.1e19 of them
must cross a head for one interaction, which is 8e7 years of emission before
any dilution, and the rate is set by radioactive decay rather than by thought.
The point of the block is not that a mechanism is forbidden. It is that no
carrier now known can be the mechanism, which is why every candidate in the
section is a shared mode or a shortcut rather than something that travels.

The last block grants the most generous transmitter anyone could ask for, the brain's
whole 20 W, and asks whether anything in a head could detect it across the Earth. Cortex
falls five orders short and a shark's electric sense would manage it, so at that range
the missing part is an organ and not a transmitter.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, C  # noqa: E402
from _carriers import CORTEX_FIELD, G_NEWTON, L_EARTH, P_BRAIN, bit_cost, field_from_density  # noqa: E402

M_BRAIN = 1.4             # kg
L_BRAIN = 0.10            # m, the scale a brain's mass could move on
HEAD_AREA = 0.02          # m^2, the cross-section a head presents
F_GAMMA = 40.0            # Hz, the fastest rhythm worth modelling
SG_RESOLUTION = 1.0e-12   # m/s^2, GWR's specification for an observatory
                          # superconducting gravimeter, as quoted by Hu et al. (2020)
K40_RATE = 4.4e3          # neutrinos a second from a 70 kg body's potassium-40
SIGMA_NU = 1.0e-48        # m^2, order of magnitude at MeV energies
N_NUCLEON = 6.0e29        # nucleons per m^3 of tissue
YEAR = 3.15576e7          # s
SHARK_FIELD = 5.0e-7      # mV/mm, gradient a shark responds to (Kalmijn 1982, section 4)


def newtonian_pull(r, m=M_BRAIN):
    """The static gravitational acceleration one brain gives at range r."""
    return G_NEWTON * m / r ** 2


def quadrupole_power(m=M_BRAIN, L=L_BRAIN, f=F_GAMMA):
    """Order-of-magnitude gravitational radiation from a mass m moving L at f.

    The quadrupole formula carries a coefficient of order ten that depends on
    the geometry, so this is a scale and not a prediction. It is generous on
    every other count: it moves the whole brain's mass through a tenth of a
    metre forty times a second, which no brain does.
    """
    w = 2.0 * np.pi * f
    return (G_NEWTON / C ** 5) * m ** 2 * L ** 4 * w ** 6


def intercepted(r=1.0, area=HEAD_AREA):
    """Fraction of an isotropic emission a head at range r intercepts."""
    return area / (4.0 * np.pi * r ** 2)


def far_field_begins(f=F_GAMMA):
    """Range beyond which a plane-wave conversion from power to field is valid."""
    return C / (2.0 * np.pi * f)


def receiver_block():
    """Granted the most generous transmitter, could anything in a head detect it?"""
    print("\n  Granted all of that, the other end still has to detect it. Taking the whole")
    print("  20 W as radiation is some 28 orders more generous than the dipole figure above,")
    print("  so what follows is a ceiling and not a claim that any such field is there.")
    edge = far_field_begins()
    print(f"     a plane-wave reading only holds past {edge:.2e} m at {F_GAMMA:.0f} Hz,")
    print(f"     so of the three ranges only the antipodes at {L_EARTH:.2e} m qualifies")
    assert L_EARTH > edge, "the antipodal range has to be in the far field for this reading"
    assert 1e3 < edge, "a kilometre has to be inside the near field, where this does not hold"
    density = P_BRAIN / (4.0 * np.pi * L_EARTH ** 2)
    e_field = field_from_density(density)
    print(f"     density there {density:.3e} W/m2, which is a field of {e_field:.3e} mV/mm")
    print(f"     cortex responds at {CORTEX_FIELD:.2f} mV/mm, so that is {CORTEX_FIELD / e_field:.2e} times too small")
    print(f"     a shark's organ responds at {SHARK_FIELD:.1e} mV/mm, which this field clears {e_field / SHARK_FIELD:.1f} times over")
    assert e_field < CORTEX_FIELD, "the ceiling field must still fall short of cortex"
    assert e_field > SHARK_FIELD, "and it must clear the best organ biology has evolved"
    print("  So at planetary range the binding bound is the receiver, not the transmitter.")
    print("  The most generous transmitter anyone could ask for still leaves a field that")
    print("  a shark's ampullae would register and that cortex is five orders short of")
    print("  resolving. What the carrier readings are missing is an organ, and anatomy")
    print("  can check that in a way no physics argument can.")


def other_carriers_block():
    """Every carrier besides the electromagnetic one, and what stops each."""
    kt = bit_cost()
    print("\nIf something travels, what could it be")
    print("  The blocks above take the carrier to be electromagnetic, because that is")
    print("  what 'a frequency' means. Three other carriers exist in known physics. Each")
    print("  fails, and the interesting part is that each fails for a different reason.")

    print("\n  1. The static gravitational field of one brain")
    for r, lbl in ((1.0, "1 m"), (1e3, "1 km"), (L_EARTH, "antipodes")):
        g = newtonian_pull(r)
        print(f"     at {lbl:>9}   {g:.3e} m/s2   {g / SG_RESOLUTION:>10.3g} times a gravimeter's resolution")
    print("     Gravity is the one carrier nothing shields, which is why it is the most")
    print("     interesting candidate here, and at a metre a brain's pull is about ninety")
    print("     times what the best instrument built can resolve. It fails on two other")
    ratio = newtonian_pull(1.0) / newtonian_pull(L_EARTH)
    print(f"     counts. It falls as 1/r^2, so the antipodal field is {np.log10(ratio):.0f} orders down. And")
    print("     the mass of a brain does not move while it thinks, so there is nothing to")
    print("     modulate: the one unshieldable carrier is the one that carries no signal.")
    assert newtonian_pull(1.0) > SG_RESOLUTION, \
        "a brain's pull at a metre should exceed the best gravimeter's resolution"

    print("\n  2. Gravitational radiation from a brain")
    P = quadrupole_power()
    print(f"     whole mass moved {L_BRAIN * 100:.0f} cm at {F_GAMMA:.0f} Hz radiates   {P:.3e} W")
    print(f"     seconds to radiate one bit's worth of energy   {kt / P:.3e}")
    print(f"     which is {kt / P / YEAR:.3e} years, and with a head at 1 m taking")
    print(f"     {intercepted():.3e} of it, {kt / P / intercepted() / YEAR:.3e} years for one bit,")
    print("     before the receiver's absorption, which for a gravitational wave is")
    print("     smaller again by many orders. This one fails on power alone.")
    assert kt / P / YEAR > 1e12, "radiating one bit should take longer than the universe's age"

    print("\n  3. Neutrinos")
    p_int = N_NUCLEON * SIGMA_NU * (1.5 * L_BRAIN)
    need = 1.0 / p_int
    print(f"     a 70 kg body emits about {K40_RATE:.0f} a second, from potassium-40 decay")
    print(f"     chance that one crossing a head interacts   {p_int:.2e}")
    print(f"     neutrinos needed for a single interaction   {need:.2e}")
    print(f"     at that emission rate, undiluted            {need / K40_RATE / YEAR:.2e} years")
    print(f"     with the 1/4 pi r^2 dilution at 1 m         {need / K40_RATE / intercepted() / YEAR:.2e} years")
    print("     And the rate is set by radioactive decay, not by thought, so a brain has")
    print("     no way to modulate it. This one fails twice over, on cross-section and on")
    print("     having nothing to vary.")
    assert need / K40_RATE / YEAR > 1e6, "one neutrino interaction should take geological time"

    print("\n  For comparison, if the whole brain's 20 W went into some new carrier and")
    print("  spread isotropically, a head would receive")
    for r, lbl in ((1.0, "1 m"), (1e3, "1 km"), (L_EARTH, "antipodes")):
        print(f"     at {lbl:>9}   {P_BRAIN * intercepted(r):.3e} W")
    receiver_block()
    print("  so even a perfect carrier of the brain's entire power budget delivers about")
    print("  0.2 of a femtowatt across the Earth. Nothing here forbids a mechanism. What")
    print("  these numbers say is that it cannot be any carrier now known, which is why")
    print("  the section's candidates are all shared modes and shortcuts rather than")
    print("  things that travel.")
    return P


def main(quick=False):
    radiated = other_carriers_block()
    r = np.logspace(np.log10(far_field_begins()), np.log10(L_EARTH), 60 if quick else 200)
    field = field_from_density(P_BRAIN / (4.0 * np.pi * r ** 2))
    short = CORTEX_FIELD / field[-1]
    print(f"\n[figure] with all {P_BRAIN:.0f} W radiated, the field across the Earth is {short:.2e} times under what")
    print(f"         cortex answers to; a brain's own gravitational waves carry {radiated:.1e} W")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.loglog(r / 1e3, field, label="field if all 20 W were radiated")
    ax.axhline(CORTEX_FIELD, color="tab:red", ls="--", label="cortex responds (1 mV/mm)")
    ax.axhline(SHARK_FIELD, color="tab:green", ls=":", label="a shark responds")
    ax.set(xlabel="distance (km)", ylabel="field (mV/mm)",
           title="The best possible sender, and nobody able to hear it")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
