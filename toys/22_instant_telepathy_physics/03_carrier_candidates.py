"""Level 3 - one candidate, an ordinary carrier at some frequency: what it would imply.
Status: [Speculative] (labels as in the README's label table).

One description reported for telepathy is "a frequency someone taps into".
The mechanism is unknown, so this toy takes that reading literally, as one
candidate among several in section 22, and asks what any ordinary carrier
would bring with it at five frequencies: the alpha and gamma rhythms, a
radio band, microwaves and visible light.

For each it prints the wavelength; the delay over three distances (a carrier
cannot be instant); the power radiated by a typical cortical current dipole
of 10 nA m (MEG source strength), P = mu0 w^2 Q^2 / (12 pi c), against the
thermal noise k_B T B in the carrier's own bandwidth B = f; the skin depth in
copper, delta = sqrt(2 / (w mu0 sigma)), which says whether a Faraday cage
would block it; and the most a channel of that bandwidth could carry at a
signal-to-noise ratio of one, C = B bits/s. At brain rhythms the radiated
power is about nine orders of magnitude below thermal noise at the source,
and a thin copper cage does not block 10 Hz magnetic fields, so "shielding
stops it" is not a test of a literal brain-rhythm carrier either.

A later block leaves electromagnetism and asks what else could travel. Known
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

A second block takes the distance-independence assumption on its own and
asks whether any field at all could satisfy it. In 3+1 dimensions a local
quadratic field has the Yukawa Green's function, so a static source gives
V(r) = (g^2/4 pi) exp(-m r) / r for mass m, and the massless limit is the
most slowly falling case there is. The toy shows that the ratio between
1 m and 10,000 km is at best 1e-7 in potential and 1e-14 in intensity, for
every mass and every coupling, and that holding the received intensity
fixed across that range would need 1e14 times the emitted power, which for
a 20 W brain is 2e15 W. Distance independence therefore rules out every
local field mediator outright, not merely the electromagnetic one, and it
does so without any appeal to shielding or to the strength of the coupling.

A third block prices the shielding arm itself. Both of the shields used in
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

A fourth block prices the bulk-shortcut reading against the measurement that
bounds it. Lee et al. (2020) took torsion-balance data between 52 um and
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
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, HBAR, H, QE, C, KB  # noqa: E402

MU0 = 4e-7 * np.pi
SIGMA_CU = 5.8e7          # S/m
Q = 1e-8                  # A m, cortical current dipole
T_BODY = 310.0
BANDS = {"alpha 10 Hz": 10.0, "gamma 40 Hz": 40.0, "radio 1 MHz": 1e6,
         "microwave 1 GHz": 1e9, "light 500 THz": 5e14}
DIST = {"10 m": 10.0, "Earth antipodes": 1.2742e7, "Mars": 2.25e11}


def radiated_power(f, q=Q):
    w = 2 * np.pi * f
    return MU0 * w**2 * q**2 / (12 * np.pi * C)


def skin_depth(f, sigma=SIGMA_CU):
    return np.sqrt(2 / (2 * np.pi * f * MU0 * sigma))


P_BRAIN = 20.0            # W, the whole brain's metabolic power
R_NEAR, R_FAR = 1.0, 1.2742e7   # m, a room and the Earth's diameter


def yukawa(r, m_inv):
    """Static potential of a local field in 3+1 D, up to the coupling.

    m_inv is the field's Compton wavelength 1/m in metres; None means massless.
    This is the Green's function of (nabla^2 - m^2), so it is what any local
    quadratic Lagrangian gives, whatever the coupling strength.
    """
    return np.exp(0.0 if m_inv is None else -r / m_inv) / r


def falloff_block():
    print("Can any local field be distance independent? Ratio of the static potential at "
          f"{R_FAR / 1e3:.0f} km to its value at {R_NEAR:.0f} m:")
    ranges = [("massless (infinite range)", None), ("Compton wavelength 1e9 m", 1e9),
              ("Compton wavelength 1e7 m", 1e7), ("Compton wavelength 1e3 m", 1e3)]
    best = 0.0
    for name, m_inv in ranges:
        ratio = yukawa(R_FAR, m_inv) / yukawa(R_NEAR, m_inv)
        best = max(best, ratio)
        print(f"  {name:28s} {ratio:11.3e}   (intensity ratio {ratio ** 2:.3e})")
    assert best == yukawa(R_FAR, None) / yukawa(R_NEAR, None), \
        "the massless case must be the slowest fall-off available"
    assert abs(best - R_NEAR / R_FAR) < 1e-12, "the massless case is exactly 1/r"
    print(f"The best any mass can do is {best:.3e}, which is 1/r. No coupling strength changes a "
          f"ratio, so no local field in 3+1 dimensions is distance independent.")
    need = (R_FAR / R_NEAR) ** 2
    print(f"To hold the received intensity fixed from {R_NEAR:.0f} m out to {R_FAR / 1e3:.0f} km, the "
          f"emitted power has to rise by {need:.2e}. From a {P_BRAIN:.0f} W brain that is "
          f"{need * P_BRAIN:.2e} W, so energy conservation alone (F3) excludes a carrier at that "
          f"range before shielding or noise is considered.")
    print("Only a mechanism in which nothing propagates through space is left, which is what makes "
          "separation the sharpest experimental handle on the hypothesis: a field mediator predicts "
          f"{need:.0e} times less signal power across the Earth than across a room, and a shared mode "
          "predicts exactly none.")
    return best, need


HBAR_EVS = 6.582119569e-16      # eV s, reduced Planck constant
G_NEWTON = 6.67430e-11          # m^3 kg^-1 s^-2
M_BRAIN = 1.4                   # kg
MEDIATORS = [("photon (electromagnetism)", 0.0), ("W boson (weak)", 80.3692e9),
             ("Z boson (weak)", 91.1880e9), ("pion (residual strong)", 0.13957e9)]


def compton_range(mass_eV):
    """Range (m) of a force carried by a particle of this rest energy: hbar / (m c)."""
    if mass_eV <= 0.0:
        return np.inf
    return HBAR_EVS * C / mass_eV


def force_block():
    print("\nwhat the known forces could reach, from their carriers' masses alone")
    print(f"{'carrier':30s} {'rest energy':>14s} {'range':>14s}")
    for name, m in MEDIATORS:
        r = compton_range(m)
        shown = "unlimited" if np.isinf(r) else f"{r:.3g} m"
        print(f"{name:30s} {m / 1e9:11.4f} GeV {shown:>14s}")
    assert compton_range(80.3692e9) < 1e-17, "the weak force cannot reach beyond a nucleus"
    print("only electromagnetism and gravity reach past a nucleus at all, and both fall off")
    dm, g_earth = 1.0e-3, 9.80665
    for label, r in (("1 m", 1.0), ("Earth antipodes", 1.2742e7)):
        a = G_NEWTON * dm / r ** 2
        print(f"shifting 1 g of fluid inside a head changes the gravitational pull at {label} by "
              f"{a:.3e} m/s^2,")
        print(f"which is {a / g_earth:.3e} of the receiver's own weight")
    assert G_NEWTON * dm / 1.0 ** 2 / g_earth < 1e-14, "a gram at a metre is far below any body's own weight"
    print("gravity is the only force besides electromagnetism that reaches, and a receiver would have to")
    print("resolve that fraction of its own weight to read it, which no tissue does")
    print("\nextra dimensions make the fall-off steeper, not flatter")
    print(f"{'extra dimensions':20s} {'short-range potential':>24s} {'ratio, 1 m to 12,742 km':>26s}")
    for n_extra in range(0, 4):
        power = 1 + n_extra
        ratio = (1.0 / 1.2742e7) ** power
        print(f"{n_extra:17d}   {'1/r^' + str(power):>22s} {ratio:26.3e}")
    print("so a force leaking into a bulk is worse for distance independence than one that does not")
    print("(section 23 for the dimensions themselves)")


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


R_EXTRA_MAX = 30.0e-6     # m, largest toroidal extra dimension, Lee et al. 2020
LAMBDA_MAX = 38.6e-6      # m, longest gravitational-strength Yukawa range, same paper
L_EARTH = 1.2742e7        # m, Earth's diameter


F_GAMMA_BULK = 40.0       # Hz, the fastest brain rhythm worth asking the bulk for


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


L_BRAIN = 0.10            # m, the scale a brain's mass could move on
HEAD_AREA = 0.02          # m^2, the cross-section a head presents
F_GAMMA = 40.0            # Hz, the fastest rhythm worth modelling
SG_RESOLUTION = 1.0e-12   # m/s^2, GWR's specification for an observatory
                          # superconducting gravimeter, as quoted by Hu et al. (2020)
K40_RATE = 4.4e3          # neutrinos a second from a 70 kg body's potassium-40
SIGMA_NU = 1.0e-48        # m^2, order of magnitude at MeV energies
N_NUCLEON = 6.0e29        # nucleons per m^3 of tissue
YEAR = 3.15576e7          # s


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


ETA0 = 376.730313412      # ohm, the impedance of free space
CORTEX_FIELD = 1.0        # mV/mm, measured gradient that changes spiking (section 4)
SHARK_FIELD = 5.0e-7      # mV/mm, gradient a shark responds to (Kalmijn 1982, section 4)


def far_field_begins(f=F_GAMMA):
    """Range beyond which a plane-wave conversion from power to field is valid."""
    return C / (2.0 * np.pi * f)


def field_from_density(s):
    """Plane-wave electric field for a power density, in mV/mm (= V/m)."""
    return np.sqrt(2.0 * ETA0 * s)


def receiver_block():
    """Granted the most generous transmitter, could anything in a head detect it?"""
    print("\n  Granted all of that, the other end still has to detect it. Taking the whole")
    print("  20 W as radiation is nine orders more generous than the dipole figure above,")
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
    kt = KB * T_BODY * np.log(2.0)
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
    print("  so even a perfect carrier of the brain's entire power budget delivers less")
    print("  than a femtowatt across the Earth. Nothing here forbids a mechanism. What")
    print("  these numbers say is that it cannot be any carrier now known, which is why")
    print("  the section's candidates are all shared modes and shortcuts rather than")
    print("  things that travel.")
    return P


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


def landauer_block():
    cost = KB * T_BODY * np.log(2.0)
    ceiling = P_BRAIN / cost
    print(f"\nerasing one bit at body temperature costs {cost:.3e} J, so a 20 W brain could in principle")
    print(f"clear {ceiling:.3e} bits per second, against the 0.0178 bits per trial section 13 reports.")
    print("energy is not what rules the hypothesis out; the fall-off and the causal structure are")
    assert ceiling > 1e20, "the thermodynamic ceiling should be enormous next to the reported effect"


PLANCK_EVS = 2.0 * np.pi * HBAR_EVS   # eV s, from the reduced constant above
DE_NONLINEAR = 2.4e-26            # eV, bound on any non-linear contribution to the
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
    ceiling = field_from_density(P_BRAIN / (4.0 * np.pi * DIST['Earth antipodes'] ** 2))
    cap = carrier_rate(ceiling)
    print("\nwhat the strongest published bound leaves each framework, as a rate")
    print(f"  signalling quantum mechanics: a non-linear term below {DE_NONLINEAR:.1e} eV is")
    print(f"    {nu * 1e12:.2f} pHz, so at most {nu:.3e} bits/s, one state every"
          f" {1.0 / nu / YEAR_S:,.0f} years")
    print(f"  any arriving carrier: the antipodal ceiling field {ceiling:.3e} mV/mm carries")
    print(f"    {cap:.3e} bits/s in a {BAND_CORTEX:.0f} Hz band, one bit every"
          f" {1.0 / cap / YEAR_S:.1f} years")

    print("\nagainst the ladder, as a shortfall")
    print(f"  {'rate wanted':22s} {'signalling QM':>14s} {'any carrier':>14s}")
    for name, r in ladder:
        print(f"  {name:22s} {r / nu:14.2e} {r / cap:14.2e}")
    print("  so the smallest effect anyone has published is already over the non-linear")
    print(f"  bound by {lab / nu:.2e}, and over the carrier ceiling by {lab / cap:.2e}")

    field_needed = CORTEX_FIELD * np.sqrt(2.0 ** (lab / BAND_CORTEX) - 1.0)
    field_short = field_needed / ceiling
    print(f"\n  the carrier column is the fall-off result squared: the published effect needs")
    print(f"  {field_needed:.3e} mV/mm, which is {field_short:.2f} times the antipodal ceiling,")
    print(f"  and {field_short:.2f} squared is {field_short ** 2:.4e} against the {lab / cap:.4e} above,")
    print("  because at low signal capacity follows power and power follows the square")
    assert abs(field_short ** 2 / (lab / cap) - 1.0) < 0.01, "rate and field readings disagree"
    assert lab / nu > 1e6, "the non-linear bound should fail even the published effect"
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
    print(f"{'carrier':16s} {'wavelength':>11s} {'P_rad/noise':>12s} {'Cu skin depth':>14s} {'max bit/s':>10s} "
          + " ".join(f"{'delay ' + k:>20s}" for k in DIST))
    snr = []
    for name, f in BANDS.items():
        lam = C / f
        ratio = radiated_power(f) / (KB * T_BODY * f)
        snr.append(ratio)
        d = skin_depth(f)
        delays = " ".join(f"{L / C:20.3g}" for L in DIST.values())
        print(f"{name:16s} {lam:11.3g} {ratio:12.2e} {d:14.3g} {f:10.3g} {delays}")
    falloff_block()
    force_block()
    landauer_block()
    other_carriers_block()
    shield_block()
    bulk_block()
    rate_block()
    worst = nonequilibrium_block()
    print()
    print(f"[figure] the non-equilibrium route asks brain matter to sit up to {worst * 100:.1f} per cent out of quantum equilibrium,")
    print("         a property of the particles rather than their arrangement, so the same matter would show it in any laboratory")
    print("Same dipole at 40 Hz radiates", f"{radiated_power(40):.2e} W; thermal noise in 40 Hz is {KB * T_BODY * 40:.2e} W")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    fs = np.logspace(0, 15, 300)
    ax.loglog(fs, radiated_power(fs) / (KB * T_BODY * fs), label="dipole power / thermal noise")
    ax.loglog(fs, skin_depth(fs), label="copper skin depth (m)")
    ax.axhline(1, color="k", lw=0.6, ls="--")
    for name, f in BANDS.items():
        ax.axvline(f, color="grey", lw=0.4)
    ax.set(xlabel="carrier frequency (Hz)", title="A literal carrier: weak, delayed, shieldable only at high f")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
