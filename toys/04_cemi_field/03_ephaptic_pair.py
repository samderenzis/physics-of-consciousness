"""Level 3 - ephaptic coupling: two neurons synchronised only through a shared field.
Status: [Established] (labels as in the README's label table).

Two leaky integrate-and-fire neurons with slightly different drives have no
synapse between them. Each spike adds a decaying pulse to a common
extracellular field F, and F feeds back onto both membranes with gain kappa:
    tau dV_i/dt = -(V_i - V_rest) + R I_i + kappa F,     dF/dt = -F / tau_F + sum spikes
As kappa rises the spike trains lock together. (Much stronger feedback
makes the pair excite each other into runaway firing; the sweep stops before that.) This is the physical channel
CEMI relies on: a field that is not just a by-product but acts back on neurons.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, KB, H, C  # noqa: E402


def run(kappa, t_max=2.0, dt=1e-4):
    tau, v_rest, v_th, v_reset, tau_f = 0.02, -70e-3, -54e-3, -70e-3, 0.005
    drive = np.array([17.0e-3, 17.4e-3])
    v = np.array([-70e-3, -62e-3])
    f = 0.0
    spikes = [[], []]
    for k in range(int(t_max / dt)):
        v += dt / tau * (-(v - v_rest) + drive + kappa * f)
        f += -dt * f / tau_f
        fired = v >= v_th
        for i in np.where(fired)[0]:
            spikes[i].append(k * dt)
            f += 1.0
        v[fired] = v_reset
    return [np.array(s) for s in spikes]


def sync_index(s1, s2):
    """Mean distance from each spike of neuron 1 to the nearest spike of neuron 2 (ms)."""
    if len(s1) == 0 or len(s2) == 0:
        return np.nan
    return 1e3 * np.mean([np.min(abs(s2 - t)) for t in s1[len(s1) // 2:]])


# what a human applied-field test has to deliver, from Voroslakos et al. 2018
E_NEEDED = 1.0            # mV/mm, least gradient that changed spiking in rat cortex
MA_NEEDED = (4.0, 6.0)    # mA at the scalp to reach it in a human brain
MA_CONVENTIONAL = (1.0, 2.0)   # mA used in conventional tACS and tDCS
MA_ALPHA_BIAS = 4.5       # mA above which occipital alpha amplitude was reliably biased
# A second, independent intracranial measurement, checked at source: Huang et al. 2017
# recorded potentials in ten epilepsy patients and report that at 2 mA cortical fields
# "reach 0.8 V/m, the lower limit of effectiveness in animal studies". That is a peak
# over cortex rather than a field at a chosen target, so it gives a lower requirement
# than Voroslakos' figure, and the two are compared below rather than averaged.
HUANG_FIELD_AT_2MA = 0.8   # V/m, peak cortical field at 2 mA (Huang et al. 2017)
HUANG_CURRENT = 2.0        # mA
LOSS_SCALP = 0.80         # fraction of scalp-applied current lost in soft tissue and skull


def field_per_mA(ma_for_unit_field):
    """Gradient delivered per milliamp, if the loss is intensity independent."""
    return E_NEEDED / ma_for_unit_field


# the noise a neuron has to beat, and what biology's best detectors reach
T_BODY = 310.0             # K, body temperature
R_INPUT = 1.0e8            # ohm, input resistance of a cortical pyramidal neuron
BAND = 100.0               # Hz, bandwidth the membrane passes
R_RANGE = (5.0e7, 3.0e8)   # ohm, the textbook spread of cortical input resistance
BAND_RANGE = (30.0, 300.0)  # Hz
CHANNEL_OVER_JOHNSON = 1.0e3    # Faisal et al. 2008 put channel noise this far above Johnson
# How far a uniform field moves the soma's membrane voltage, in mV per mV/mm. The unit
# is a length in mm, because the whole cell collects the field along its dendrites and
# not only across its cell body. Measured, in slices, with steady fields.
COUPLING = 0.12            # rat hippocampus CA1 (Bikson et al. 2004)
COUPLING_SPREAD = 0.05     # the +- the same paper gives
COUPLING_CA3 = 0.18        # rat hippocampus CA3 (Deans et al. 2007)
COUPLING_BEST = 0.49       # the most sensitive layer 5 cell of rat motor cortex (Radman 2009)
FERRET_SHIFT, FERRET_FIELD = 0.49, 2.0   # mV of shift at mV/mm, deep-layer ferret neocortex
AC_FACTOR = 0.4            # coupling at 50 to 60 Hz over the steady value (Deans et al. 2007)
# Everything that moves a resting cell's voltage, measured at the soma of layer 4 to 5
# pyramidal cells in rat neocortex: standard deviation at -75 mV and at -55 mV
MEMBRANE_NOISE = (0.19e-3, 0.54e-3)      # V (Jacobson et al. 2005)
FIELD_USED = 1.0           # mV/mm, the figure this study uses for the brain's own field
FIELD_FERRET = 2.29        # mV/mm, average peak in anaesthetised ferret V1 (Frohlich 2010)
NETWORK_BAND = (0.25, 0.5)  # mV/mm, between which a ferret slice network began to respond
SHARK_FIELD = 5.0e-7       # V/m, gradient that elicited a feeding response (Kalmijn 1982)
AMPULLA_LENGTH = 0.10      # m, canal length of an ampulla in a large shark
SHARK_RESPONSE_TIME = 1.0  # s, the scale of the behavioural response


def johnson_volts(r=R_INPUT, b=BAND, temp=T_BODY):
    """Johnson-Nyquist noise voltage across a resistance: the lowest floor there is."""
    return np.sqrt(4.0 * KB * temp * r * b)


def volts_to_field(v, coupling=COUPLING):
    """The field in mV/mm that moves the soma's membrane by `v` volts.

    `coupling` is the measured shift, in mV per mV/mm. Read mV/mm and V/m as the same
    number, since both are 1e-3 V over 1e-3 m.
    """
    return v * 1e3 / coupling


def samples_to_resolve(signal, noise):
    """Independent samples needed for a signal to clear a noise floor."""
    return (noise / signal) ** 2


def noise_floor_block():
    """Put the brain's own field and a neuron's own noise in the same units."""
    print()
    print("a neuron's own noise, in the units of a field")
    weak, strong = COUPLING - COUPLING_SPREAD, COUPLING + COUPLING_SPREAD
    ferret = FERRET_SHIFT / FERRET_FIELD
    print("  what 1 mV/mm along the cell does to the soma, as measured:")
    print("    rat CA1 %.2f +- %.2f mV, rat CA3 %.2f mV, ferret neocortex %.3f mV,"
          % (COUPLING, COUPLING_SPREAD, COUPLING_CA3, ferret))
    print("    best layer 5 cell in rat motor cortex %.2f mV" % COUPLING_BEST)
    vj = johnson_volts()
    thermal = volts_to_field(vj)
    print("  thermal: Johnson noise across %.0f Mohm in %.0f Hz at %.0f K is %.1f uV,"
          % (R_INPUT / 1e6, BAND, T_BODY, vj * 1e6))
    print("    which is a field of %.2f mV/mm (%.2f to %.2f over the +-)"
          % (thermal, volts_to_field(vj, strong), volts_to_field(vj, weak)))
    lo = volts_to_field(johnson_volts(R_RANGE[0], BAND_RANGE[0]), strong)
    hi = volts_to_field(johnson_volts(R_RANGE[1], BAND_RANGE[1]), weak)
    print("    over the textbook spread of resistance and bandwidth as well: %.2f to %.2f mV/mm"
          % (lo, hi))
    print("    so a field of %.0f mV/mm is %.1f times above the thermal floor"
          % (FIELD_USED, FIELD_USED / thermal))
    assert hi < E_NEEDED, "the thermal range must sit below the measured threshold"
    # The review gives channel noise as three orders above thermal without saying of what.
    as_variance = vj * np.sqrt(CHANNEL_OVER_JOHNSON)
    as_amplitude = vj * CHANNEL_OVER_JOHNSON
    quiet, busy = MEMBRANE_NOISE
    print("  channel noise, reported %.0e above thermal: %.2f mV read as a ratio of variances,"
          % (CHANNEL_OVER_JOHNSON, as_variance * 1e3))
    print("    %.1f mV read as a ratio of amplitudes" % (as_amplitude * 1e3))
    print("  measured membrane noise from every source: %.2f mV at -75 mV, %.2f mV at -55 mV"
          % (quiet * 1e3, busy * 1e3))
    print("    so the amplitude reading is %.0f to %.0f times too large to be true of these"
          % (as_amplitude / busy, as_amplitude / quiet))
    print("    cells, and the variance reading falls inside what was measured")
    assert quiet < as_variance < busy < as_amplitude, \
        "the measurement must pick out the variance reading for the claim to hold"
    print("  the brain's own field against that noise, in one cell and one look:")
    used = FIELD_USED * COUPLING * 1e-3
    print("    %.0f mV/mm at the CA1 coupling moves the soma %.2f mV, which is %.1f times below"
          % (FIELD_USED, used * 1e3, as_variance / used))
    print("    the channel-noise figure (%.1f to %.1f over the +-) and %.1f to %.1f times below"
          % (as_variance / (FIELD_USED * strong * 1e-3),
             as_variance / (FIELD_USED * weak * 1e-3), quiet / used, busy / used))
    print("    the measured noise")
    seen = FIELD_FERRET * ferret * 1e-3
    print("    %.2f mV/mm, the peak measured in ferret cortex, at the ferret coupling moves it"
          % FIELD_FERRET)
    print("    %.2f mV, which is %.1f to %.1f times the measured noise"
          % (seen * 1e3, seen / busy, seen / quiet))
    print("    at 50 to 60 Hz the coupling falls to %.1f of its steady value, so against the"
          % AC_FACTOR)
    print("    same noise the first shortfall is %.1f times there and not %.1f"
          % (as_variance / (used * AC_FACTOR), as_variance / used))
    print("  as a field, the measured noise is %.1f to %.1f mV/mm at the CA1 coupling and"
          % (volts_to_field(quiet), volts_to_field(busy)))
    print("    %.1f to %.1f at the ferret one, and the measured threshold for spiking is %.0f"
          % (volts_to_field(quiet, ferret), volts_to_field(busy, ferret), E_NEEDED))
    print("  one cell's noise is not a wall: averaging recovers a signal under it, and a")
    print("    shortfall of %.1f takes %.0f independent looks, over time or over cells"
          % (as_variance / used, np.ceil(samples_to_resolve(used, as_variance))))
    print("  and networks do go lower: a ferret slice began to respond between %.2f and %.2f"
          % NETWORK_BAND)
    print("    mV/mm, which is %.0f to %.0f times below the %.0f mV/mm used here for the brain's"
          % (FIELD_USED / NETWORK_BAND[1], FIELD_USED / NETWORK_BAND[0], FIELD_USED))
    print("    own field")


def detector_block():
    print()
    print("what a dedicated organ buys, and what cortex lacks")
    vj = johnson_volts()
    ratio = E_NEEDED / SHARK_FIELD   # 1 mV/mm and 1 V/m are the same number
    print("  cortex responds at %.2f mV/mm; a shark responds at %.1e mV/mm"
          % (E_NEEDED, SHARK_FIELD))
    print("  the shark's organ is %.1e times more sensitive to a gradient" % ratio)
    v_canal = SHARK_FIELD * AMPULLA_LENGTH
    print("  how: a %.0f cm canal turns that gradient into %.0f nV"
          % (AMPULLA_LENGTH * 100, v_canal * 1e9))
    print("  which is still %.0f times under one cell's %.1f uV of thermal noise"
          % (vj / v_canal, vj * 1e6))
    n = samples_to_resolve(v_canal, vj)
    print("  so it needs %.2e independent samples; at %.0f Hz for %.0f s that is %.0e"
          % (n, BAND, SHARK_RESPONSE_TIME, BAND * SHARK_RESPONSE_TIME))
    print("  leaving about %.0e receptor cells to average over, which an ampulla has"
          % (n / (BAND * SHARK_RESPONSE_TIME)))
    assert ratio > 1e5, "the shark's organ must be orders more sensitive than cortex"
    assert n / (BAND * SHARK_RESPONSE_TIME) < 1e4, \
        "the cell count the arithmetic demands must be one an ampulla could have"
    print("  a detector needs a long conductive antenna and independent averaging")
    reach = COUPLING * 1e-3     # m, since mV per mV/mm is a length in mm
    print("  a cortical cell collects a field over about %.2f mm, %.0f times shorter than the"
          % (reach * 1e3, AMPULLA_LENGTH / reach))
    print("  canal, and its noise is correlated with its neighbours', not independent")
    print("  which is why biology built a separate organ rather than using the brain")


def applied_field_block():
    print()
    print("what the applied-field test of a field theory has to deliver")
    print("  %.0f %% of scalp current is lost before the cortex (80 +- 5 %% measured)"
          % (LOSS_SCALP * 100))
    lo, hi = MA_NEEDED
    print("  so 1 mV/mm in a human brain needs %.0f to %.0f mA at the scalp"
          % (lo, hi))
    for ma in MA_CONVENTIONAL:
        reach_hi = ma * field_per_mA(lo)
        reach_lo = ma * field_per_mA(hi)
        print("  a conventional %.0f mA protocol reaches %.2f to %.2f mV/mm, "
              "that is %.0f to %.0f %% of the threshold"
              % (ma, reach_lo, reach_hi, reach_lo * 100, reach_hi * 100))
    shortfall_lo = lo / MA_CONVENTIONAL[1]
    shortfall_hi = hi / MA_CONVENTIONAL[0]
    print("  the shortfall is a factor of %.0f to %.0f" % (shortfall_lo, shortfall_hi))
    print("  and the one human reading that did move needed above %.1f mA" % MA_ALPHA_BIAS)
    assert 2.0 * field_per_mA(hi) < E_NEEDED, \
        "a conventional protocol must fall short of the measured threshold"
    assert MA_ALPHA_BIAS >= MA_NEEDED[0], \
        "the measured alpha effect must sit inside the estimated requirement"
    print("  so a null result below %.0f mA tests the protocol, not the theory, if single-cell"
          % MA_NEEDED[0])
    print("  spiking is what has to move")
    top = MA_CONVENTIONAL[1]
    print("  a %.0f mA protocol does reach %.2f to %.2f mV/mm, which overlaps the %.2f to %.2f"
          % (top, top * field_per_mA(hi), top * field_per_mA(lo), *NETWORK_BAND))
    print("  at which a slice network began to respond, so a null on a rhythm says more")
    # Two measurements, and they do not agree, which is worth printing rather than hiding.
    huang_need = HUANG_CURRENT * E_NEEDED / HUANG_FIELD_AT_2MA
    print("  A second intracranial measurement puts it lower: %.1f V/m at %.0f mA peak over"
          % (HUANG_FIELD_AT_2MA, HUANG_CURRENT))
    print("  cortex, so %.2f mV/mm would need %.1f mA, which is %.1f to %.1f times less than"
          % (E_NEEDED, huang_need, MA_NEEDED[0] / huang_need, MA_NEEDED[1] / huang_need))
    print("  the figure above. The likely reason is peak against target: a peak somewhere in")
    print("  cortex is easier to reach than a given field at a chosen place. Both are")
    print("  reported, because the conclusion survives either: a conventional %.0f mA"
          % MA_CONVENTIONAL[1])
    print("  protocol still falls short of %.2f mV/mm on both readings." % E_NEEDED)
    assert huang_need > MA_CONVENTIONAL[1], \
        "even the lower estimate must exceed a conventional protocol"
    # The other edge of the same argument, which this section's falsifier does not face.
    print("  The same numbers cut the other way. At a dose that does arrive, the field")
    print("  is changing spike timing directly, and every theory that cares about")
    print("  spiking predicts that too, so one intervention cannot tell them apart.")
    print("  The falsifier asks for field coupling to be disrupted without disrupting")
    print("  synapses, and a field above %.2f mV/mm does exactly that, but it also does"
          % E_NEEDED)
    print("  the thing the rival theories need, so a positive result is ambiguous.")
    print("  What separates them is the shape of the dose response: this theory says")
    print("  awareness tracks the field's own coupling, so holding the spiking change")
    print("  fixed while varying the field's geometry should still move awareness.")
    print("  That experiment has not been run, and the falsifier does not ask for it.")
    return MA_NEEDED[0] / MA_CONVENTIONAL[1], MA_NEEDED[1] / MA_CONVENTIONAL[0]


# Does biology's one quantum-limited detector show that a faint nudge can be detected?
# The single-photon result is the strongest case anyone can point to, so it is worth
# pricing against the thing it is offered to support.
PHOTON_NM = 500.0               # a green photon, near the rods' peak sensitivity
T_BODY_K = 310.0


def photon_energy(nm=PHOTON_NM):
    """Energy of one photon of the given wavelength."""
    return H * C / (nm * 1e-9)


def quantum_limit_block():
    """Compare the single photon with the thermal energy it is said to hide under."""
    quantum = photon_energy()
    thermal = KB * T_BODY_K
    print("\nthe single-photon case, priced against thermal energy")
    print(f"    one {PHOTON_NM:.0f} nm photon carries           {quantum:.3e} J")
    print(f"    kT at body temperature is          {thermal:.3e} J")
    print(f"    so the photon carries              {quantum / thermal:.1f} times kT")
    print("    That settles what the single-photon result does and does not show. It is")
    print("    not an example of detecting something below the thermal noise floor: the")
    print("    quantum sits about two orders of magnitude above kT, so the difficulty is")
    print("    isolating one absorption in space and time, not pulling a signal out from")
    print("    under the noise. The retina solves an isolation problem with a dedicated")
    print("    amplifying cascade whose gain is tuned by recent light, across about nine")
    print("    orders of dynamic range.")
    print("    A nudge at a neuron's threshold is the opposite case in the one respect")
    print("    that matters. It is offered as a sub-thermal influence, far below kT, and")
    print("    no amount of amplification helps there, because an amplifier multiplies")
    print("    its noise along with its signal. So the single-photon result cannot be")
    print("    borrowed as evidence that faint influences are detectable in tissue. It")
    print("    shows the reverse: biology reaches its limit exactly where the quantum is")
    print("    already well above thermal energy, and it needs purpose-built structure")
    print("    even there.")
    return quantum, thermal, quantum / thermal


def main(quick=False):
    kappas = np.linspace(0, 0.016, 5 if quick else 9)
    vals = []
    for kp in kappas:
        s1, s2 = run(kp, t_max=1.0 if quick else 2.0)
        vals.append(sync_index(s1, s2))
        print(f"kappa = {kp*1e3:5.1f} mV: spikes {len(s1):3d}/{len(s2):3d}, mean spike offset {vals[-1]:6.2f} ms")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(kappas * 1e3, vals, "o-")
    ax.set(xlabel="field feedback kappa (mV per unit field)", ylabel="mean spike offset (ms)",
           title="Synchrony through the field alone")
    _short_lo, _short_hi = applied_field_block()
    noise_floor_block()
    detector_block()
    quantum, thermal, ratio = quantum_limit_block()
    print()
    print(f"[figure] one 500 nm photon carries {ratio:.1f} times kT at body temperature, so biology's one quantum-limited detector")
    print("         works above the noise floor rather than below it, and still needs a dedicated amplifying cascade")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
