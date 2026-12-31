"""Level 1 - the cosmic clock: the earliest and the last date for any mind.
Status: [Established] for the cosmology and the holographic bound; the budget
identity is Derived here, and reading it as a limit on minds is Proposed here.

"Where did consciousness come from" is three questions on three clocks, and
this toy sets the outermost one. Whatever consciousness is, a physical theory
of it says that some arrangements of matter have it, so there is a first date
at which such an arrangement could exist and a last date after which none can.
Both ends are computable from cosmology alone, with no theory of consciousness
at all, which is why this clock is the one to fix first: every candidate
origin in section 35 has to sit inside it.

The early end is set by chemistry. Carbon and oxygen are made in stars, so no
arrangement that needs them can predate the first stellar generation. The late
end is set by two things that pull in opposite directions. Star formation ends
(Adams and Laughlin 1997 put the close of the stelliferous era near a
cosmological decade of 14, meaning 10^14 years), which ends the supply of free
energy in the form this universe actually uses. And expansion cools the
accessible background toward the de Sitter floor,

    T_dS = hbar H / (2 pi k_B),

which for the asymptotic H = H_0 sqrt(Omega_Lambda) is of order 10^-30 K. A
cold floor sounds generous, because Landauer's limit k_B T ln 2 makes a bit
cheaper the colder you erase it. That is the reading this toy checks.

It checks it with an identity. Take all the matter inside the horizon,
Omega_m times the critical density out to radius c/H, convert every gram of it
to energy, and spend the lot erasing bits at the horizon's own temperature.
Compare the bits that buys with the horizon's own holographic capacity. The
answer is exactly Omega_m, whatever H is: both the energy and the price per
bit are set by the same H, so the Hubble rate cancels. The
algebra is

    bits  = Omega_m c^5 pi / (G hbar H^2 ln 2),
    holo  = c^5 pi / (G hbar H^2 ln 2),

which is why the ratio carries no units. The toy verifies it numerically at
three Hubble rates and three matter fractions.

The Hubble rate cancels, but the matter fraction does not stand still. Matter
thins as the universe grows and dark energy does not, so Omega_m was close to
1 when the universe was a tenth of its present size, is 0.315 now and falls
toward zero. The toy follows it. (Before the late de Sitter era the horizon
used here is the Hubble radius, and T_dS is that horizon's own temperature.)

That makes the cold floor worth much less than it looks. No era of this
universe is compute-rich against its own memory: a matter fraction cannot
exceed 1, so the erasing an era can pay for never exceeds what it can store,
and the late cold era is the worst off of all. Section 33 found that a complete
history, written out, is over the horizon's capacity by sixty-one orders. This
is the same wall from the other side, and it is the reason the "mind reads
the whole record" models in that section cannot be rescued by waiting for a
colder universe to compute in.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title, C, G, HBAR, KB  # noqa: E402

H0_KM_S_MPC = 67.4           # Planck 2018 TT,TE,EE+lowE+lensing
MPC = 3.0856775814913673e22  # m
OMEGA_M = 0.315              # Planck 2018
OMEGA_L = 0.685              # Planck 2018
OMEGA_R = 9.2e-5             # photons and light neutrinos, from the 2.725 K background
T_CMB = 2.72548              # K, Fixsen 2009
T_BODY = 310.0               # K, human body temperature
YEAR_S = 3.15576e7           # s
AGE_UNIVERSE_GYR = 13.787    # Gyr, Planck 2018
FIRST_STARS_MYR = 180.0      # Myr, the earliest reported 21 cm signal epoch
STELLIFEROUS_END_LOG10_YR = 14.0   # Adams and Laughlin 1997, cosmological decade
LN2 = math.log(2.0)


def hubble_now():
    return H0_KM_S_MPC * 1.0e3 / MPC


def planck_area():
    return HBAR * G / C ** 3


def de_sitter_temperature(h):
    """Gibbons-Hawking temperature of a de Sitter horizon with Hubble rate h."""
    return HBAR * h / (2.0 * math.pi * KB)


def landauer_joules(temperature):
    """Least energy to erase one bit at this temperature."""
    return KB * temperature * LN2


def horizon_bits(h):
    """Holographic capacity of the horizon at Hubble rate h, in bits."""
    radius = C / h
    return math.pi * radius ** 2 / planck_area() / LN2, radius


def matter_bits(h, omega_m=OMEGA_M):
    """Bits buyable by burning the horizon's matter at the horizon's own T."""
    radius = C / h
    rho_c = 3.0 * h * h / (8.0 * math.pi * G)
    mass = omega_m * rho_c * (4.0 / 3.0) * math.pi * radius ** 3
    return mass * C * C / landauer_joules(de_sitter_temperature(h)), mass


def temperature_block():
    h0 = hubble_now()
    h_late = h0 * math.sqrt(OMEGA_L)
    t_now = de_sitter_temperature(h0)
    t_late = de_sitter_temperature(h_late)
    print("The temperature floor")
    print(f"  H0                      {h0:.4e} /s, Hubble time {1.0 / h0 / YEAR_S / 1e9:.2f} Gyr")
    print(f"  asymptotic H            {h_late:.4e} /s, H0 sqrt(Omega_Lambda)")
    print(f"  T_dS now                {t_now:.4e} K")
    print(f"  T_dS asymptotic         {t_late:.4e} K")
    print(f"  microwave background    {T_CMB:.5f} K, above the floor by "
          f"{math.log10(T_CMB / t_late):.1f} orders")
    print("\n  Landauer cost of one bit")
    for name, temp in (("body, 310 K", T_BODY), ("background, 2.73 K", T_CMB),
                       ("floor", t_late)):
        print(f"    {name:22} {landauer_joules(temp):.4e} J")
    print(f"  so the floor makes a bit cheaper than a warm brain does by "
          f"{landauer_joules(T_BODY) / landauer_joules(t_late):.3e}")
    return h0, h_late, t_late


def identity_block(h0):
    print("\nWhat the whole horizon's matter buys, against what the horizon can hold")
    bits, radius = horizon_bits(h0)
    buy, mass = matter_bits(h0)
    print(f"  horizon radius          {radius:.4e} m")
    print(f"  holographic capacity    {bits:.4e} bits = 10^{math.log10(bits):.2f}")
    print(f"  matter inside it        {mass:.4e} kg")
    print(f"  bits that buys at T_dS  {buy:.4e} bits = 10^{math.log10(buy):.2f}")
    print(f"  ratio                   {buy / bits:.6f}, against Omega_m = {OMEGA_M}")
    print("\n  the same ratio at other Hubble rates and matter fractions")
    for h in (h0, 0.5 * h0, 2.0 * h0):
        row = []
        for omega in (0.315, 0.300, 0.250):
            got, _ = matter_bits(h, omega)
            cap, _ = horizon_bits(h)
            row.append(got / cap)
            assert abs(got / cap - omega) < 1e-9, (h, omega, got / cap)
        print(f"    H = {h:.3e} /s   " + "   ".join(f"{x:.6f}" for x in row))
    print("  the Hubble rate cancels, so what is left is the matter fraction of")
    print("  whichever epoch is asked about")
    return bits, buy


def matter_fraction(scale):
    """Omega_m when the universe is `scale` times its present size."""
    matter = OMEGA_M * scale ** -3
    radiation = OMEGA_R * scale ** -4
    return matter / (matter + radiation + OMEGA_L)


def epoch_block():
    print("\nHow that fraction moves as the universe grows")
    rows = []
    for scale in (0.1, 0.5, 1.0, 2.0, 10.0):
        share = matter_fraction(scale)
        rows.append((scale, share))
        print(f"    {scale:5.1f} times today's size   Omega_m = {share:.4f}")
        assert share < 1.0
    print("  so the budget never exceeds the memory, and it falls toward nothing")
    print("  as the universe cools: waiting for a colder era makes it worse")
    return rows


def window_block():
    print("\nThe window for any arrangement at all")
    first = FIRST_STARS_MYR / 1.0e3
    end_yr = 10.0 ** STELLIFEROUS_END_LOG10_YR
    print(f"  no carbon before the first stars, near {first:.2f} Gyr")
    print(f"  now                     {AGE_UNIVERSE_GYR:.3f} Gyr, "
          f"{AGE_UNIVERSE_GYR / first:.0f} times that")
    print(f"  stars stop forming near 10^{STELLIFEROUS_END_LOG10_YR:.0f} yr, "
          f"{end_yr / (AGE_UNIVERSE_GYR * 1e9):.0f} times the present age")
    print("  so the window is open now, has been for nearly all of the past, and is barely begun,")
    print("  which is the one cosmological fact every origin story must fit")
    return first, end_yr


def figure(h0):
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.2))

    scale = np.logspace(-0.5, 0.7, 240)
    temps = np.array([de_sitter_temperature(h0 * s) for s in scale])
    ax.loglog(scale, temps, color="C0", label="de Sitter floor")
    ax.axvline(1.0, color="C1", ls="--", lw=1, label="today")
    ax.axvline(math.sqrt(OMEGA_L), color="C2", ls=":", lw=1, label="asymptotic")
    ax.set_xlabel("Hubble rate, in units of $H_0$")
    ax.set_ylabel("horizon temperature (K)")
    ax.set_title("the floor moves with H")
    ax.legend(fontsize=8)

    omegas = np.linspace(0.05, 1.0, 60)
    got = np.array([matter_bits(h0, w)[0] / horizon_bits(h0)[0] for w in omegas])
    bx.plot(omegas, got, color="C0", lw=2, label="bits bought / capacity")
    bx.plot(omegas, omegas, color="C3", ls="--", lw=1, label="$\\Omega_m$")
    bx.axvline(OMEGA_M, color="C1", ls=":", lw=1, label="measured $\\Omega_m$")
    bx.set_xlabel("matter fraction $\\Omega_m$")
    bx.set_ylabel("fraction of the horizon's capacity")
    bx.set_title("the budget is the matter fraction, exactly")
    bx.legend(fontsize=8)
    savefig(fig, __file__)


def main(quick=False):
    print(toy_title(__file__))
    h0, _, _ = temperature_block()
    identity_block(h0)
    epoch_block()
    window_block()
    if not quick:
        figure(h0)


if __name__ == "__main__":
    main(quick=quick_flag())
