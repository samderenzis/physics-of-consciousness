"""Level 2 - what one conscious moment costs, against what the universe has.
Status: [Established] for the report rate, the brain's power and Landauer's
limit; the ratios and the lifetime counts are Derived here, and reading them
as a bound on when a mind can run is Proposed here.

Section 35's cosmic clock gives dates. This toy gives the rate, which is the
harder test, for the reason section 22 found: a quantity can always be
supplied by assumption, where a rate is what the measurements actually pin.

Three measured numbers set the cost of being conscious now.

    report rate     10 bits a second     Zheng and Meister 2025
    brain power     20 W                 Attwell and Laughlin 2001 and others
    ignition        about 0.3 s          Dehaene and Changeux 2011

Dividing the first two gives the cost of one reported bit: 2 J. Landauer's
limit says erasing a bit at body temperature need cost only k_B T ln 2, so
the brain is over the thermodynamic floor by about 7 x 10^20. That factor is
not waste in the ordinary sense. It is the price of doing the erasing with
ions across a membrane at 310 K in salt water, and it is the single largest
gap in this study between what a theory of consciousness assumes a physical
system must do and what the system actually spends.

The toy then asks the question the cosmic clock raises. If the cost per bit
followed the temperature, a mind at the de Sitter floor would think for almost
nothing: 10^-53 J a bit instead of 10^-21. Spend the Local Group's baryons at
that price and the Local Group's share buys 10^111 bits, which is 5 x 10^100
streams of report as long as a human life. So energy is not what closes the window, and a theory that
says consciousness ends when the stars go out needs a reason other than the
bill.

Two reasons are available, and they are different in kind. Krauss and
Starkman (2000) argue that the horizon radiation at the floor "cannot be
extracted for useful work without tapping the vacuum energy itself", so the
cheap bits are unreachable rather than expensive, and that with Dyson's (1979)
scaling of metabolic rate as T^2 a civilisation that cools to keep thinking
runs out of states to distinguish. The second reason is section 35's own: by
toy 35.1 the whole matter budget of any epoch buys only Omega_m of that
epoch's memory, so no era is ever compute-rich. The toy prices both readings
and marks which is sourced and which is this study's.

The figure is the one correlation this section can draw from measured values
alone: cost per reported bit against temperature, with the brain's measured
point sitting twenty orders above the line it would sit on if thinking were
erasing at the thermodynamic floor.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title, C, G, HBAR, KB  # noqa: E402

REPORT_BITS_S = 10.0         # bits/s, Zheng and Meister 2025
BRAIN_WATTS = 20.0           # W, the whole brain's budget
IGNITION_S = 0.30            # s, the workspace ignition window
T_BODY = 310.0               # K
T_CMB = 2.72548              # K, Fixsen 2009
H0_KM_S_MPC = 67.4           # Planck 2018, as toy 35.1 uses it
MPC = 3.0856775814913673e22  # m
OMEGA_L = 0.685              # Planck 2018
LIFE_YEARS = 80.0
YEAR_S = 3.15576e7           # s
MSUN = 1.98847e30            # kg
LOCAL_GROUP_BARYONS_MSUN = 1.5e11   # solar masses, order of the baryonic mass
MILKY_WAY_STARS_MSUN = 5.0e10       # solar masses
LN2 = math.log(2.0)


def floor_temperature():
    """The asymptotic de Sitter temperature, derived here rather than copied.

    Toy 35.1 computes the same number from the same constants, and a test in
    tests/test_toys.py holds the two equal, because round 32 found that a
    rounded copy of a derived figure drifts where nobody is looking.
    """
    h_late = H0_KM_S_MPC * 1.0e3 / MPC * math.sqrt(OMEGA_L)
    return HBAR * h_late / (2.0 * math.pi * KB)


T_FLOOR = floor_temperature()


def landauer_joules(temperature):
    return KB * temperature * LN2


def cost_per_reported_bit(watts=BRAIN_WATTS, rate=REPORT_BITS_S):
    """Joules the brain spends for each bit it can report."""
    return watts / rate


def bits_from_energy(joules, temperature):
    """Bits that energy buys at the thermodynamic floor for this temperature."""
    return joules / landauer_joules(temperature)


def life_stream_bits(years=LIFE_YEARS, rate=REPORT_BITS_S):
    return rate * years * YEAR_S


def life_stream_joules(years=LIFE_YEARS, watts=BRAIN_WATTS):
    return watts * years * YEAR_S


def measured_block():
    per_bit = cost_per_reported_bit()
    floor_body = landauer_joules(T_BODY)
    print("What one reported bit costs now")
    print(f"  report rate             {REPORT_BITS_S:.0f} bits/s")
    print(f"  brain power             {BRAIN_WATTS:.0f} W")
    print(f"  so per reported bit     {per_bit:.3f} J")
    print(f"  Landauer at 310 K       {floor_body:.4e} J")
    print(f"  the brain is over it by {per_bit / floor_body:.3e}")
    print(f"  one ignition window     {BRAIN_WATTS * IGNITION_S:.2f} J, "
          f"carrying {REPORT_BITS_S * IGNITION_S:.0f} reported bits")
    return per_bit, floor_body


def floor_block(per_bit):
    print("\nThe same bit at colder floors")
    for name, temp in (("body, 310 K", T_BODY), ("background, 2.73 K", T_CMB),
                       ("de Sitter floor", T_FLOOR)):
        cost = landauer_joules(temp)
        print(f"  {name:22} {cost:.4e} J, "
              f"below the brain by {per_bit / cost:.3e}")
    stream = life_stream_bits()
    spent = life_stream_joules()
    print(f"\n  one human life reports  {stream:.4e} bits over {LIFE_YEARS:.0f} years")
    print(f"  and spends              {spent:.4e} J doing it")
    bought = bits_from_energy(spent, T_FLOOR)
    print(f"  that energy at the floor buys {bought:.4e} bits, "
          f"{bought / stream:.3e} times the stream")
    return stream, spent


def budget_block(stream, spent):
    print("\nWhat a bound structure's matter would buy at the floor")
    for name, msun in (("Local Group baryons", LOCAL_GROUP_BARYONS_MSUN),
                       ("Milky Way stars", MILKY_WAY_STARS_MSUN)):
        energy = msun * MSUN * C * C
        bits = bits_from_energy(energy, T_FLOOR)
        lives = energy / spent
        print(f"  {name:22} {energy:.4e} J -> {bits:.4e} bits")
        print(f"  {'':22} or {bits / stream:.3e} life-length streams of report,")
        print(f"  {'':22} or {lives:.3e} lives at the brain's own 20 W")
    print("\n  so the bill is not what closes the window, and a theory that ends")
    print("  consciousness with the stars needs a reason other than energy")
    print("  Krauss and Starkman 2000: the horizon's own radiation cannot be")
    print("  extracted for work without tapping the vacuum, so the cheap bits")
    print("  are unreachable rather than dear, and by Dyson's T^2 scaling a mind")
    print("  that cools to keep thinking runs out of states to distinguish")
    print("  toy 35.1, this study: the whole matter budget of any epoch buys")
    print("  only Omega_m of that epoch's memory, so no era is compute-rich")


def figure(per_bit):
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.2))

    temps = np.logspace(-30, 3, 300)
    ax.loglog(temps, KB * temps * LN2, color="C0", lw=2,
              label="Landauer floor, $k_BT\\ln 2$")
    ax.plot([T_BODY], [per_bit], "o", color="C3", ms=8,
            label="the brain, measured")
    ax.axvline(T_CMB, color="C2", ls=":", lw=1, label="background")
    ax.axvline(T_FLOOR, color="C1", ls="--", lw=1, label="de Sitter floor")
    ax.set_xlabel("temperature (K)")
    ax.set_ylabel("joules per bit")
    ax.set_title("the measured point sits far above the line")
    ax.legend(fontsize=8, loc="upper left")

    labels = ["brain\n(310 K)", "floor at\n310 K", "floor at\n2.73 K", "floor at\n$T_{dS}$"]
    values = [per_bit, landauer_joules(T_BODY), landauer_joules(T_CMB),
              landauer_joules(T_FLOOR)]
    bx.bar(range(len(values)), values, color=["C3", "C0", "C2", "C1"])
    bx.set_yscale("log")
    bx.set_xticks(range(len(labels)))
    bx.set_xticklabels(labels, fontsize=8)
    bx.set_ylabel("joules per bit")
    bx.set_title("thirty-two orders between the ends")
    savefig(fig, __file__)


def main(quick=False):
    print(toy_title(__file__))
    per_bit, _ = measured_block()
    stream, spent = floor_block(per_bit)
    budget_block(stream, spent)
    if not quick:
        figure(per_bit)


if __name__ == "__main__":
    main(quick=quick_flag())
