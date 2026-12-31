"""Level 2 - what a "brain frequency" channel could carry, and how far.
Status: [Established] (labels as in the README's label table).

Shannon-Hartley: C = B log2(1 + S/N) bits per second. The toy compares
three senders at 10 Hz bandwidth:
  * the brain's real magnetic field: a 10 nA m current dipole gives
    B(r) ~ mu0 Q / (4 pi r^2), against a quiet-environment noise floor of
    about 1 pT/sqrt(Hz) (urban noise is far higher);
  * the same with a perfect, shielded SQUID receiver (~1 fT/sqrt(Hz));
  * the hypothesised psi channel: constant signal-to-noise at any distance.
Physical fields fall with distance; capacity collapses beyond centimetres
to metres. A distance-independent channel is not a weak version of any
known field; it would be a new kind of interaction.

The second half runs the argument backwards. Instead of asking what a
field could carry, it asks what the published effect size demands: the
ganzfeld rate of 0.0178 bits per trial, one trial per half hour, turned
into a received signal power through Shannon's low-signal limit, and
then into a field at the receiving neuron. The answer is far under the
detection threshold of section 4, so the receiver bound of section 22
does not touch the published effect, while the fall-off bound still
does. Stated plainly because it corrects the reach of an argument this
study makes elsewhere.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, KB, C  # noqa: E402

MU0 = 4e-7 * np.pi

T_BODY = 310.0            # K, body temperature
R_INPUT = 1.0e8           # ohm, input resistance of a cortical pyramidal neuron
BAND_CORTEX = 100.0       # Hz, the band the 1 mV/mm threshold is quoted in
FLOOR_FIELD = 1.0         # mV/mm, measured threshold for shifting spike timing
ETA0 = 376.730313412      # ohm, the impedance of free space
P_BRAIN = 20.0            # W, the whole brain's power budget
L_EARTH = 1.2742e7        # m, the antipodal baseline
# The antipodal ceiling field, derived rather than copied, so that this toy and
# toy 22.4 read one number: the whole 20 W radiated into 4 pi r squared.
CEILING_FIELD = np.sqrt(2.0 * ETA0 * P_BRAIN / (4.0 * np.pi * L_EARTH ** 2))
GANZFELD_K = 4            # options per trial in the standard protocol
GANZFELD_H = 0.32         # hit rate reported by the meta-analyses
SESSION_S = 1800.0        # s, one trial per half-hour session

# Measured rates of human behavioural throughput, from Table 1 of Zheng &
# Meister (2025), a Neuron review of about a century of measurements. The
# individual figures are theirs, taken from the primary studies they review.
HUMAN_RATES = (
    ("binary digit memorisation", 4.9),
    ("choice reaction", 5.0),
    ("typing, English", 10.0),
    ("StarCraft, e-athlete", 10.0),
    ("blindfolded speedcubing", 11.8),
    ("listening comprehension", 13.0),
    ("speed card", 17.7),
    ("reading, English, low", 28.0),
    ("speech across 17 languages", 39.0),
    ("reading, English, high", 45.0),
    ("object recognition, high", 50.0),
)
SENSORY_RATE = 1.0e9      # bits/s, what the senses take in (same review)
TMS_FIELD = 100.0         # mV/mm, the scale of a transcranial magnetic pulse
HEAD_M = 0.2              # m, across a head
F_GAMMA_HZ = 40.0         # Hz, the carrier frequency used in section 22
C_LIGHT = 2.99792458e8    # m/s
R_ANTIPODAL = 1.27e7      # m, the antipodal range used in section 22
SEP_VISUAL = 0.04         # m, between early (BA17/18) and late (BA19/37) visual cortex
EARTH_D = 1.2742e7        # m, the Earth's diameter, as the largest aperture there is


def capacity(snr, B=10.0):
    return B * np.log2(1 + snr)


def noise_density(r=R_INPUT, temp=T_BODY):
    """Johnson-Nyquist noise in volts per root hertz across a resistance."""
    return np.sqrt(4.0 * KB * temp * r)


def bits_per_trial(k, h):
    """Information in one forced choice of k options at hit rate h."""
    return np.log2(k) + h * np.log2(h) + (1.0 - h) * np.log2((1.0 - h) / (k - 1))


def snr_for_rate(rate, band):
    """The signal-to-noise power ratio Shannon requires to carry rate in band."""
    return 2.0 ** (rate / band) - 1.0


def required_field(rate, band=BAND_CORTEX, floor=FLOOR_FIELD):
    """Field at the receiver that carries rate, as a multiple of the floor.

    Power goes as the square of the field, so the field ratio is the square
    root of the power ratio.
    """
    return floor * np.sqrt(snr_for_rate(rate, band))


def band_independence():
    """Print the absolute power the rate needs, computed in four bands.

    Shannon's low-signal limit is S = C N0 ln2, with N0 the noise power in
    one hertz. The power therefore depends on the bit rate alone, so no
    choice of bandwidth makes the bound easier or harder. Worth showing
    rather than asserting, because the 100 Hz figure below looks arbitrary
    until you see that it is not.
    """
    rate = bits_per_trial(GANZFELD_K, GANZFELD_H) / SESSION_S
    print("  required signal power, measured against the noise in one hertz:")
    vals = []
    for band in (1.0, 10.0, 100.0, 1000.0):
        p = snr_for_rate(rate, band) * band
        vals.append(p)
        print(f"    in a {band:6.0f} Hz band: {p:.4e}")
    spread = max(vals) / min(vals)
    assert spread < 1.00001, spread
    print(f"    the four agree to {(spread - 1.0) * 1e6:.1f} parts per million, as they must")


def published_effect_block():
    """What the published effect size demands of a receiver."""
    i_trial = bits_per_trial(GANZFELD_K, GANZFELD_H)
    rate = i_trial / SESSION_S
    e_n = noise_density()
    print("\nRunning it backwards: what does the published effect actually demand?")
    print(f"  one neuron's thermal noise: {e_n * 1e6:.3f} uV per root Hz, "
          f"{e_n * np.sqrt(BAND_CORTEX) * 1e6:.1f} uV in {BAND_CORTEX:.0f} Hz")
    print(f"  ganzfeld: {i_trial:.4f} bits per trial, one trial per {SESSION_S / 60:.0f} min")
    print(f"  that is {rate:.3e} bits per second, or one bit every {1.0 / rate / 3600:.1f} hours")
    band_independence()
    need = required_field(rate)
    print(f"  so the field at the neuron need only be {need:.3e} mV/mm,")
    print(f"  which is {FLOOR_FIELD / need:.0f} times BELOW the measured {FLOOR_FIELD:.0f} mV/mm threshold")
    print("  the detection bound therefore does not touch the published effect")
    print(f"  but it is still {need / CEILING_FIELD:.2f} times ABOVE the antipodal ceiling "
          f"of {CEILING_FIELD:.3e} mV/mm,")
    print("  so the fall-off bound bites even at this rate")
    assert need < FLOOR_FIELD
    assert need > CEILING_FIELD
    return rate


def threshold_rate_block(rate):
    """The rate at which the detection floor starts to bite, and who reaches it."""
    print("\nWhat rate would the detection floor actually bite at?")
    print("  the floor is reached at a signal-to-noise ratio of 1, which by Shannon")
    print(f"  means {BAND_CORTEX:.0f} bits per second in a {BAND_CORTEX:.0f} Hz band")
    print(f"  the ganzfeld sits {BAND_CORTEX / rate:.2e} times under that")
    trials = BAND_CORTEX / bits_per_trial(GANZFELD_K, GANZFELD_H)
    print(f"  the same protocol would have to run {trials:.0f} trials per second to reach it")
    print("\n  protocols, from the published one to ones nobody claims:")
    print(f"  {'options':>8} {'hit rate':>9} {'per trial':>10} {'bits/s':>11} {'field needed':>13} {'under floor':>12}")
    worst = 0.0
    for k, h, per, note in ((4, 0.32, 1800.0, "published ganzfeld"),
                            (4, 0.32, 1.0, "same hit rate, one per second"),
                            (64, 0.10, 60.0, "big pool, modest hit rate"),
                            (4, 0.50, 1.0, "half right, one per second"),
                            (2, 0.90, 1.0, "near-perfect binary"),
                            (64, 0.50, 1.0, "nobody has claimed this")):
        r = bits_per_trial(k, h) / per
        f = required_field(r)
        worst = max(worst, f)
        print(f"  {k:>8d} {h:>9.2f} {per:>9.0f}s {r:>11.3e} {f:>13.3e} {FLOOR_FIELD / f:>11.1f}x  {note}")
    assert worst < FLOOR_FIELD, worst
    print("  not one of them reaches the floor, so no detection bound has ever")
    print("  been the thing standing in the way of a claimed effect")


def neuron_capacity(field, band=BAND_CORTEX, floor=FLOOR_FIELD):
    """Bits per second a field of this strength can carry through one band."""
    return band * np.log2(1.0 + (field / floor) ** 2)


def experience_rate_block():
    """What rate telepathy would need to be the thing people mean by it.

    The experiments measure a forced choice. What people describe is a shared
    thought, sentence or image. Human throughput for those is measured, and
    the two differ by about a factor of a million, which decides whether the
    detection bound applies.
    """
    print("\nWhat would it take to share a thought rather than a forced choice?")
    lo = min(r for _, r in HUMAN_RATES)
    hi = max(r for _, r in HUMAN_RATES)
    print(f"  measured human throughput runs {lo:.1f} to {hi:.0f} bits per second across "
          f"{len(HUMAN_RATES)} tasks")
    print(f"  {'task':30} {'bits/s':>8} {'field needed':>13} {'under floor':>12} {'over ceiling':>13}")
    for name, rate in HUMAN_RATES:
        f = required_field(rate)
        print(f"  {name:30} {rate:8.1f} {f:13.4f} {FLOOR_FIELD / f:11.1f}x {f / CEILING_FIELD:12.2e}x")
    mid = required_field(10.0)
    print("  so at the typing and StarCraft rate of 10 bits per second the field is")
    print(f"  {mid:.3f} mV/mm, only {FLOOR_FIELD / mid:.1f} times under the detection threshold")
    print("  the detection bound therefore comes close to biting on what people mean by")
    print("  telepathy, and nowhere near what the experiments measure, a million times slower")
    assert required_field(hi) < FLOOR_FIELD
    assert FLOOR_FIELD / mid < 10.0
    return mid


def parallel_channel_block():
    """Why sharing raw experience fails on structure rather than on power."""
    print("\nAnd to share experience as it feels, rather than its reportable content?")
    log10_snr = (SENSORY_RATE / BAND_CORTEX) * np.log10(2.0)
    print(f"  the senses take in about {SENSORY_RATE:.0e} bits per second")
    print(f"  through one {BAND_CORTEX:.0f} Hz band that asks for a signal-to-noise ratio of")
    print(f"  10^{log10_snr:,.0f}, which is not a number anything physical has")
    cap = neuron_capacity(TMS_FIELD)
    print(f"  driving a neuron at {TMS_FIELD:.0f} mV/mm, the scale of a magnetic stimulation")
    print(f"  pulse, buys only {cap:.0f} bits per second, because capacity grows as the")
    print("  logarithm of power and only linearly with bandwidth")
    print(f"  so it would take {SENSORY_RATE / cap:.2e} neurons addressed independently")
    wavelength = C_LIGHT / F_GAMMA_HZ
    turn = 2.0 * np.pi * HEAD_M / wavelength
    print(f"  but at {F_GAMMA_HZ:.0f} Hz the wavelength is {wavelength:.2e} m, so across a "
          f"{HEAD_M:.1f} m head")
    print(f"  the phase turns by {turn:.2e} radians: the field is uniform to one part in "
          f"{1.0 / turn:.1e}")
    print("  a distant field is one channel, not a million, however much power it carries,")
    print("  so this reading fails on structure and not on strength")
    assert turn < 1e-5
    assert SENSORY_RATE / cap > 1e5


def reading_levels_block(rate_field):
    """What each of the three levels of reading a mind would demand of the physics.

    Level 1 is reading what the person believes, which is the everyday claim
    already priced above.  Level 2 is reading the processing underneath the
    belief, which is where a self-deception would show, and it needs something
    the rate calculation never asks for: telling two places inside the sender's
    head apart.  Level 3 is knowing whether the belief is true, which is not a
    demand on a reader of brains at all.
    """
    print("\nThree levels of reading a mind, and what each asks of the physics")
    print(f"  level 1, what the person believes: {rate_field:.3f} mV/mm at 10 bits a second,")
    print("          which is the everyday claim priced above; it catches a lie, because")
    print("          a liar's belief and statement differ, and misses a self-deception,")
    print("          because there the belief is what the person holds")
    wavelength = C_LIGHT / F_GAMMA_HZ
    theta = SEP_VISUAL / R_ANTIPODAL
    aperture = 1.22 * wavelength / theta
    earth_theta = 1.22 * wavelength / EARTH_D
    earth_spot = earth_theta * R_ANTIPODAL
    print("  level 2, the processing under the belief: a true and a false memory differ")
    print(f"          in early visual cortex, about {SEP_VISUAL * 100:.0f} cm from the late areas, so a")
    print("          reader has to tell two places in one head apart, not just hear it")
    print(f"          at {R_ANTIPODAL:.2e} m that separation subtends {theta:.2e} rad, and at "
          f"{F_GAMMA_HZ:.0f} Hz")
    print(f"          the wavelength is {wavelength:.2e} m, so the aperture needed is "
          f"{aperture:.2e} m")
    print(f"          = {aperture / 1.496e11:,.0f} times the Earth-Sun distance, "
          f"{aperture / 9.4607e15:.2f} light years")
    print(f"          an aperture the size of the Earth resolves {earth_spot / 1e3:,.0f} km there,")
    print(f"          {earth_spot / SEP_VISUAL:.2e} times coarser than the separation it must resolve")
    print("  level 3, whether the belief is true: two brains in the same state, one in a")
    print("          world that makes the belief true and one in a world that makes it")
    print("          false, are the same brain, so no reading of tissue at any resolution")
    print("          separates them. What a reader can find is disagreement between two")
    print("          records in the same head, which is not the same as falsity")
    assert aperture > 1e15
    assert earth_spot / SEP_VISUAL > 1e8
    return aperture


# "Basically fully accurate" is a stronger claim than a high hit rate, and nothing in this
# study had priced it. Accuracy is a statement about the per-symbol error rate, speed is a
# statement about the rate, and the two together fix what the channel has to be.
SENTENCE_BITS = 61.0            # "It is not your time", section 39's figure
RANK_CHOICES = 4                # what the record's protocols actually score


def error_for_intact(bits=SENTENCE_BITS, intact=0.99):
    """The per-bit error rate a message of this length can tolerate."""
    return 1.0 - intact ** (1.0 / bits)


def binary_entropy(p):
    """Shannon entropy of a biased bit."""
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return -p * np.log2(p) - (1.0 - p) * np.log2(1.0 - p)


def error_for_capacity(per_bit_capacity):
    """The per-bit error of a binary symmetric channel with this capacity."""
    lo, hi = 0.0, 0.5
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if 1.0 - binary_entropy(mid) > per_bit_capacity:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def accuracy_and_speed_block(rate=0.0178):
    """What accuracy and speed together demand, and what the record can measure."""
    print("\nwhat 'basically fully accurate' and 'realtime' demand together")
    trials = SENTENCE_BITS / rate
    print(f"    At the measured {rate} bits a trial, a {SENTENCE_BITS:.0f}-bit sentence takes"
          f" {trials:,.0f} trials,")
    hours = trials * 0.5
    print(f"    which at one trial per half-hour session is {hours:,.0f} hours, or"
          f" {hours / 24:.0f} days, for one sentence.")
    for latency, label in ((1.0, "one second"), (10.0, "ten seconds"), (60.0, "one minute")):
        print(f"    Delivering it within {label:12s} asks"
              f" {SENTENCE_BITS / latency:7.2f} bits a second.")
    want = error_for_intact()
    print(f"    Accuracy is a separate demand, and a harder one. For that sentence to arrive")
    print(f"    intact 99 times in 100, the per-symbol error rate has to stay below"
          f" {want:.3e},")
    print(f"    which is one error in {1.0 / want:,.0f} symbols.")
    ceiling = np.log2(RANK_CHOICES)
    implied = error_for_capacity(rate / ceiling)
    print(f"    Read as a binary channel, the measured rate is {rate / ceiling * 100:.2f} per"
          f" cent of a {ceiling:.0f}-bit ceiling,")
    print(f"    an error rate of {implied:.4f}, which is {implied / want:,.0f} times what the"
          f" claim needs.")
    print("    But that last comparison is the one to distrust, and saying so is the point of")
    print("    this block. A protocol that ranks targets reports whether the right one won,")
    print(f"    never how many symbols were right, so it caps at {ceiling:.0f} bits a trial"
          f" however much")
    print("    the receiver said and measures no per-symbol error rate at all. The record")
    print(f"    therefore cannot tell a {ceiling:.0f}-bit channel from a"
          f" {SENTENCE_BITS:.0f}-bit one, a span of"
          f" {SENTENCE_BITS / ceiling:.1f},")
    print("    a hit rate of 100 per cent is what full accuracy would score, and 32 is what is")
    print("    reported, so the record counts against accuracy on demand and leaves open only")
    print("    a channel that is rarely open or detail the scoring threw away.")
    print("    What would settle it is a large answer space rather than more trials. Naming")
    for bits in (20.0, 40.0, SENTENCE_BITS):
        print(f"      a {bits:4.0f}-bit target once is one chance in {2.0 ** bits:,.0f},"
              f" worth {bits / ceiling:4.1f} four-choice trials in a row")
    return trials, want, implied, implied / want


# Taking the strong claim as given rather than questioning it: if the channel is fully
# accurate, real-time and distance independent, what does it have to be, and what does that
# exclude? This is the author's own framing, and the exclusions are the useful output.
THOUGHT_RATE = 10.0             # bits a second, the conscious throughput figure section 13 cites
EARTH_DIAMETER = 12.742e6       # m
CLAIMED_LEAD = 0.550            # s, the pre-formation lead the record reports


def reach_for_lead(lead=CLAIMED_LEAD):
    """How far a light-speed carrier reaches in the claimed pre-formation lead."""
    return lead * C


def what_it_rules_out_block():
    """Take the strong claim as true and list what it excludes, with the figure for each."""
    light_ms = EARTH_DIAMETER / C * 1e3
    reach = reach_for_lead()
    print("\ntaking the claim as given: the channel it specifies")
    print(f"    rate            at least {THOUGHT_RATE:.0f} bits a second, to keep pace with a"
          f" thought")
    print(f"    accuracy        per-symbol error below {error_for_intact():.3e}")
    print(f"    distance        no fall-off, no effect of shielding")
    print(f"    latency         under {light_ms:.1f} ms across the Earth, the light time, or it"
          f" is not instant")
    print("\n  what that rules out, and why")
    print(f"    Any light-speed carrier, for the pre-formation version. A {CLAIMED_LEAD * 1e3:.0f}"
          f" ms lead")
    print(f"    corresponds to {reach / 1e3:,.0f} km of reach, {reach / EARTH_DIAMETER:.1f} times"
          f" the Earth's diameter,")
    print("    so every observer agrees that the receiving came first, and nothing sent when")
    print("    the thought forms can do that at light speed. Light speed is excluded by the")
    print("    claim's own wording, not by any measurement.")
    print(f"    The brain's own electromagnetic field, which meets the thermal noise floor at")
    print(f"    0.74 m for the alpha rhythm, so distance independence excludes it outright.")
    print(f"    A compact extra dimension as a shortcut, whose first travelling mode at the")
    print(f"    30 um bound is {1.590e12 / 40.0:.3e} times a 40 Hz rhythm.")
    print("    Entanglement by itself, which the no-signalling theorem forbids from carrying")
    print("    a message, whatever the correlation.")
    print("    And every theory that makes experience identical to local brain activity, as")
    print("    an account of shared experience rather than of an input: such a theory can")
    print("    host a channel delivering content to a brain, and cannot host two people")
    print("    sharing one experience, which is a distinction worth keeping separate.")
    print("\n  what survives, and what each then owes")
    print("    A preferred frame, bounded below at 1e4 c, owing a sidereal signature whose")
    print("    hour the literature does not agree on.")
    print("    Non-equilibrium hidden variables, owing 0.14 to 9.3 per cent off equilibrium in")
    print("    brain matter, which the same elements would show in any laboratory.")
    print("    Retrocausal formulations, which owe nothing and predict nothing new.")
    print("\n  the gap the assumption creates, which is now the main thing to explain")
    print("    A perfect channel against a 32 per cent hit rate on four choices is a factor")
    print("    the claim has to account for, and there are four accounts, each testable:")
    for duty, label in ((0.1, "a tenth"), (0.01, "a hundredth"), (0.001, "a thousandth")):
        print(f"      openings {label:14s} of the time cost {1.0 / np.sqrt(duty):4.1f} times the"
              f" sensitivity")
    print("    the scoring rule discards content, which the block above prices;")
    print("    the receiver's state gates it, which selection results support;")
    print("    and decoding fails late, which the analytical-overlay reports describe.")
    return light_ms, reach, reach / EARTH_DIAMETER



# The author's own nearest experience: two people at a carnival who look at
# each other and both know they want ice cream, sometimes with a slight nod.
# What a channel has to carry there is not the size of the choice but the
# part of it the shared scene does not already fix.
CARNIVAL = (
    (2, "ice cream or not"),
    (4, "one of four stalls in view"),
    (8, "one of eight things to do here"),
    (30, "anything at a carnival"),
)
BRAINNET_ACCURACY = 0.8125  # 13 of 16, the measured brain-to-brain link


def bits_per_decision(accuracy):
    """Information a binary decision carries at this accuracy."""
    p = accuracy
    return 1.0 - (-p * np.log2(p) - (1 - p) * np.log2(1 - p))


def shared_context_block(rate=0.0178, sentence_bits=61.0):
    """How much of a shared exchange a channel never has to carry."""
    print()
    print("what shared context carries, from the author's nearest experience")
    print(f"    a short sentence costs {sentence_bits:.0f} bits to send cold")
    for n, what in CARNIVAL:
        size = np.log2(n)
        print(f"    choosing among {n:>3} candidates both can see ({what}): {size:.2f} bits")
    print("    the choice is the same size whether context is shared or not, so context does")
    print("    not shrink it: what it does is supply it from the scene instead of the channel")
    residual = 0.05
    for n, _ in CARNIVAL[:3]:
        size = np.log2(n)
        print(f"        with the scene fixing all but {residual:.0%} of a {n}-way choice, a "
              f"channel carries {size * residual:.3f} bits, {1 / residual:.0f} times less")
    link = bits_per_decision(BRAINNET_ACCURACY)
    print(f"    a measured brain-to-brain link carries {link:.3f} bits a decision, so it covers")
    print(f"        a 4-way choice in {np.log2(4) / link:.1f} decisions and a residual nudge in one")
    flat = np.log2(4)
    print("    a laboratory trial is the opposite case: its target is independent of everything")
    print(f"        the receiver can see, so the whole {flat:.2f} bits must cross, which at the")
    print(f"        record's measured {rate:.4f} bits a trial is {flat / rate:,.0f} trials per choice")
    print("    so an exchange can feel complete while carrying almost nothing, and exactly where")
    print("    that happens there is nothing for a channel to do")
    return link


def main(quick=False):
    r = np.logspace(-2, 7, 300)                     # 1 cm to 10,000 km
    Q = 10e-9                                       # A m, typical evoked current dipole
    Bfield = MU0 * Q / (4 * np.pi * r**2)
    bw = 10.0
    cases = {
        "brain field, quiet room (1 pT/rtHz)": 1e-12,
        "brain field, shielded SQUID (1 fT/rtHz)": 1e-15,
    }
    fig, ax = plt.subplots(figsize=(7, 4))
    for name, nd in cases.items():
        snr = (Bfield / (nd * np.sqrt(bw)))**2
        C = capacity(snr, bw)
        r_1bit = r[np.argmax(C < 1.0)]
        print(f"{name}: C at 5 cm = {capacity((MU0*Q/(4*np.pi*0.05**2)/(nd*np.sqrt(bw)))**2, bw):.2f} bit/s; "
              f"falls below 1 bit/s beyond {r_1bit*100:.1f} cm")
        ax.loglog(r, np.maximum(C, 1e-12), label=name)
    psi = capacity(np.full_like(r, 0.05), bw)
    print(f"hypothetical distance-independent channel with SNR 0.05: {psi[0]:.2f} bit/s at every distance")
    ax.loglog(r, psi, "k--", label="hypothesised psi channel")
    ax.set(xlabel="distance (m)", ylabel="capacity (bit/s)", ylim=(1e-8, 1e3), title="Channel capacity versus distance")
    ax.legend(fontsize=7)
    rate = published_effect_block()
    threshold_rate_block(rate)
    experience_rate_block()
    parallel_channel_block()
    reading_levels_block(required_field(10.0))
    trials, want, implied, factor = accuracy_and_speed_block()
    light_ms, reach, spans = what_it_rules_out_block()
    link = shared_context_block()
    print()
    print(f"[figure] a 61-bit sentence takes {trials:,.0f} trials at the measured 0.0178 bits a trial, and arriving")
    print(f"         intact 99 times in 100 needs a per-symbol error below {want:.3e}, which a rank-scored protocol cannot measure")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
