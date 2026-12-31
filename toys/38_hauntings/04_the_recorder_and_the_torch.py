"""Level 4 - The recorder that hears what nobody heard, and the torch that answers.

Status: [Speculative] for the leak; [Established] for the noise figures, which
are ordinary electronics. Two modern claims have a shape the older ones lack:
they involve devices, and a device can be priced. This toy prices both, and in
each case the usual argument turns out to be wrong while a better one is
available.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import KB, np, plt, quick_flag, savefig, toy_title  # noqa: E402

T_ROOM = 300.0
KT = KB * T_ROOM
INPUT_OHMS = 2000.0            # a microphone preamp's input impedance
AUDIO_BAND = 20000.0           # Hz
SAMPLE_RATE = 44100.0
HEARING_THRESHOLD = 1e-12      # W/m2, the quietest audible sound
EARDRUM_AREA = 4e-5            # m2

# The torch: a twist-cap contact set a hair's breadth from closing.
GAP = 10e-6                    # m
SPRING = 50.0                  # N/m, a light contact spring
ALUMINIUM_ALPHA = 23e-6        # per K
BARREL = 0.12                  # m


def johnson_noise(ohms, band):
    return np.sqrt(4.0 * KB * T_ROOM * ohms * band)


def recorder_block():
    """What a recorder's own floor is, against the ear's."""
    print("The recorder: what it can and cannot hear")
    print()
    vn = johnson_noise(INPUT_OHMS, AUDIO_BAND)
    electrical = vn * vn / INPUT_OHMS
    acoustic = HEARING_THRESHOLD * EARDRUM_AREA
    print(f"  Johnson noise in a {INPUT_OHMS:.0f} ohm input over"
          f" {AUDIO_BAND / 1e3:.0f} kHz: {vn * 1e6:.3f} uV")
    print(f"  that is {electrical:.3g} W of electrical noise")
    print(f"  the ear's threshold over a {EARDRUM_AREA * 1e4:.1f} cm2 eardrum:"
          f" {acoustic:.3g} W")
    print()
    print(f"  So the recorder's floor is {electrical / acoustic:.1f} times"
          f" ABOVE the ear's,")
    print("  not below it. The claim that a recorder is far more sensitive than")
    print("  the ear is false as usually stated, and this study says so.")
    print()
    print("  The better argument is a different one. A leak coupling into the")
    print("  wiring, the capsule's coil or the preamp bypasses the air entirely.")
    print("  Then the comparison of sensitivities is the wrong comparison: a")
    print("  voice induced in a preamp never moved air, so no ear in the room")
    print("  could have heard it however sensitive the ear was. That version")
    print("  predicts something the sensitivity version does not: the voice")
    print("  should appear on a channel whose microphone is disconnected.")
    return electrical, acoustic, electrical / acoustic


def torch_block():
    """What it would take to close a barely-open contact."""
    print()
    print("The torch: what closing a contact costs")
    print()
    work = 0.5 * SPRING * GAP * GAP
    print(f"  closing a {GAP * 1e6:.0f} um gap against a {SPRING:.0f} N/m spring:"
          f" {work:.3e} J")
    print(f"  in thermal units that is {work / KT:.3g} kT")
    print()
    print("  That is the result, and it goes against the idea rather than for it.")
    print("  A contact is NOT a knife edge at the thermal scale: it takes about a")
    print(f"  {work / KT:.0e}-fold multiple of the thermal quantum to close one,")
    print("  so a torch flickering is not an example of a tiny nudge at a tipping")
    print("  point. Whatever it is, it is not the same mechanism as biasing an ion")
    print("  channel, and this section does not get to use it as one.")
    print()
    print("  The ordinary account fits the numbers exactly:")
    for dT in (0.5, 1.0, 5.0, 10.0):
        move = ALUMINIUM_ALPHA * BARREL * dT
        print(f"    warming the body by {dT:4.1f} K expands it by {move * 1e6:6.2f} um"
              f"   ({'closes' if move > GAP else 'does not close'} a"
              f" {GAP * 1e6:.0f} um gap)")
    needed = GAP / (ALUMINIUM_ALPHA * BARREL)
    print(f"  so {needed:.1f} K of warming closes it, which a hand supplies in")
    print("  a minute. A torch held, then set down, then picked up again walks")
    print("  back and forth across that threshold on its own.")
    return work, work / KT, needed


# A neuron is the knife edge everyone reaches for, so price it properly. A cortical
# cell in vivo sits in its own synaptic noise, a few millivolts wide, with its mean
# some way below threshold, so it is already crossing at random. The question is not
# what it costs to drive it from rest to threshold but what it costs to shift how
# often it crosses.
C_MEMBRANE = 100e-12       # whole-cell capacitance of a cortical pyramidal cell, F
V_NOISE = 2e-3             # standard deviation of the membrane potential in vivo, V
V_GAP = 4e-3               # how far the mean sits below threshold, V
V_QUANTAL = 0.2e-3         # one vesicle's depolarisation at the soma, V
NEURONS = 8.6e10           # neurons in a human brain, as registered in shared.tsv
RHYTHM = 40.0              # a gamma-band rate, Hz
BRAIN_W = 20.0             # the brain's power budget, W


def crossing_rate(gap, sigma):
    """Probability per window that the membrane noise reaches threshold."""
    return 0.5 * math.erfc(gap / sigma / math.sqrt(2.0))


def crossing_slope(gap, sigma):
    """How fast that probability moves with the membrane potential, per volt."""
    return math.exp(-0.5 * (gap / sigma) ** 2) / math.sqrt(2.0 * math.pi) / sigma


def nudge_cost(relative, capacitance=C_MEMBRANE):
    """Energy to change the crossing rate by a relative fraction, at this capacitance."""
    p = crossing_rate(V_GAP, V_NOISE)
    volts = relative * p / crossing_slope(V_GAP, V_NOISE)
    return capacitance * V_GAP * volts, volts


def neuron_block():
    """What the gentlest useful nudge on a brain actually costs."""
    print("(c) a neuron in its own synaptic noise, the knife edge everyone reaches for:")
    p = crossing_rate(V_GAP, V_NOISE)
    print(f"    it crosses threshold on {p:.2%} of windows by itself,"
          f" with the mean {V_GAP * 1e3:.0f} mV short and {V_NOISE * 1e3:.0f} mV of noise")
    costs = {}
    for relative in (0.01, 0.001):
        joules, volts = nudge_cost(relative)
        costs[relative] = joules
        print(f"    a {relative:.1%} change in how often it fires:"
              f" {volts * 1e6:.2f} uV, {joules:.3e} J, {joules / KT:,.0f} kT")
    climb = 0.5 * C_MEMBRANE * V_GAP ** 2
    quantal = C_MEMBRANE * V_GAP * V_QUANTAL
    print(f"    for contrast, the whole climb to threshold is {climb / KT:,.0f} kT and one"
          f" {V_QUANTAL * 1e3:.1f} mV vesicle there is {quantal / KT:,.0f} kT,"
          f" moving firing by {crossing_slope(V_GAP, V_NOISE) * V_QUANTAL / p:.0%}")
    print("    so a neuron is not a thermal-limited detector. Its membrane is a 100 pF")
    print("    capacitor, and that alone puts the gentlest useful nudge hundreds of kT up.")
    target = C_MEMBRANE * KT / costs[0.01]
    print(f"(d) what capacitance would put that same nudge at 1 kT: {target * 1e12:.2f} pF,")
    for farads in (1e-12, 1e-13):
        print(f"    so at {farads * 1e12:.1f} pF it costs"
              f" {costs[0.01] * farads / C_MEMBRANE / KT:.2f} kT")
    print("    which is why a built detector can beat a brain: pick a small capacitance.")
    power = costs[0.01] * RHYTHM * NEURONS
    print(f"    steering every neuron that way at {RHYTHM:.0f} Hz takes {power * 1e6:.2f} uW,"
          f" {power / BRAIN_W * 100:.2e} % of {BRAIN_W:.0f} W,")
    print("    which section 37 reached independently at 8.56 uW from channel currents.")
    return costs[0.01], costs[0.001], target, power


def design_block():
    """What would separate the accounts."""
    print()
    print("What would separate them")
    print()
    rows = (
        ("a disconnected microphone channel",
         "an electrical leak shows; an acoustic one cannot"),
        ("the whole recorder in a Faraday cage",
         "an electrical leak vanishes; so does stray radio, hence the next row"),
        ("a dummy recorder with no microphone at all",
         "separates stray radio pickup from a leak"),
        ("a spectrum check for a broadcast carrier",
         "catches demodulated radio, the commonest ordinary cause"),
        ("transcription by listeners blind to the condition and unprimed",
         "collapses auditory pareidolia, which no shielding touches"),
        ("the torch contact held at a measured gap, temperature logged",
         "separates thermal expansion from anything else"),
        ("questions whose answers the questioner does not know",
         "separates an informed agent from coincidence and cueing"),
    )
    for cond, what in rows:
        print(f"  {cond}")
        print(f"    {what}")
    print()
    print("  The torch rows are the cheap ones and have never been run. The")
    print("  recorder rows are cheaper still. Note which way each cuts: shielding")
    print("  removes a leak AND stray radio together, so a cage alone proves")
    print("  nothing, and the dummy channel is what tells the two apart.")
    return len(rows)


def main(quick=False):
    print(toy_title(__file__))
    print()
    electrical, acoustic, ratio = recorder_block()
    work, in_kt, needed = torch_block()
    arms = design_block()

    bands = np.logspace(2, 5, 200 if not quick else 40)
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.4, 4.2))
    noise = johnson_noise(INPUT_OHMS, bands) ** 2 / INPUT_OHMS
    ax.loglog(bands, noise, lw=2, label="the recorder's electrical floor")
    ax.axhline(acoustic, ls="--", lw=1.4, color="0.35",
               label="the ear's threshold power")
    ax.set_xlabel("bandwidth (Hz)")
    ax.set_ylabel("noise power (W)")
    ax.set_title("The recorder is not the more sensitive of the two")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3, which="both")

    temps = np.linspace(0, 12, 200 if not quick else 40)
    bx.plot(temps, ALUMINIUM_ALPHA * BARREL * temps * 1e6, lw=2,
            label="expansion of the body")
    bx.axhline(GAP * 1e6, ls="--", lw=1.4, color="0.35",
               label=f"a {GAP * 1e6:.0f} um contact gap")
    bx.axvline(needed, ls=":", lw=1.2, color="0.5")
    bx.set_xlabel("warming of the torch body (K)")
    bx.set_ylabel("how far the body grows (um)")
    bx.set_title("A hand closes the contact by itself")
    bx.legend(fontsize=8)
    bx.grid(alpha=0.3)
    savefig(fig, __file__)

    print()
    print(f"[figure] the recorder's floor sits {ratio:.1f} times above the ear's,"
          f" and {needed:.1f} K of warming closes the contact;")
    print(f"         {arms} arms would settle both, and none of them is expensive")
    nudge, fine, target, power = neuron_block()
    print()
    print(f"[figure] the gentlest useful nudge on one neuron is {nudge / KT:,.0f} kT,"
          f" a tenth of it {fine / KT:,.0f} kT, and {target * 1e12:.2f} pF would put it at 1 kT;")
    print(f"         doing it to every neuron at once takes {power * 1e6:.2f} uW")
    return electrical, ratio, in_kt, needed, arms, nudge, target


if __name__ == "__main__":
    main(quick=quick_flag())
