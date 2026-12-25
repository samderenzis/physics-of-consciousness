"""Level 1 - Leibniz's mill, built to scale, and what the walker could see.
Status: [Proposed here] for the sizing and the bandwidth gap; the brain's own counts are
[Established] and sourced in section 2.

In the Monadology (1714, section 17) Leibniz asks us to imagine a machine whose
structure produces thought and feeling, enlarged until one could walk inside it
"as into a mill". On entering, he says, "we should only find pieces working upon
one another, and never anything by which to explain a perception". The argument
is still made in the same shape: you can see the mechanism or the experience,
never both, so the mechanism cannot be the experience.

The argument has never been given a size. This toy gives it one, because the
size decides what the walker could see. Take the brain's synaptic events a
second, implement each by a mechanical part working at a mechanical rate, and
ask three things.

    How big is the mill?
    How long does it take to walk across?
    How much of its state can a visitor take in while inside?

The third question is the one that settles it, and the study already has the
number it needs: a person gets about 10 bits a second out, whatever they are
looking at (section 32). A mill that changes faster than a visitor can read is
a mill in which the visitor sees parts, and would see parts whatever the parts
were doing, because nothing about perception is being tested.

The output is the size table, the walk, and the reading gap.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402

SYNAPSES = 1.5e14          # synapses in a human brain, the usual order (section 2)
MEAN_RATE = 4.0            # Hz, a mean cortical firing rate in the measured range
WALK_SPEED = 1.4           # m/s, an ordinary walking pace
REPORT_RATE = 10.0         # bits a second a person can report (section 32)
GAMMA_CYCLE = 0.025        # s, one gamma cycle, the fastest the state is said to turn over
YEAR = 3.156e7             # s

# Each row is a way of building one part: how fast it works and how much room it takes.
BUILDS = [
    ("brass linkage, 1 cm cube", 100.0, 1.0e-6),
    ("fast linkage, 1 mm cube", 100.0, 1.0e-9),
    ("slow linkage, 1 cm cube", 10.0, 1.0e-6),
    ("relay, 1 kHz, 1 cm cube", 1000.0, 1.0e-6),
]


def events_per_second(synapses=SYNAPSES, rate=MEAN_RATE):
    """Synaptic events a second: the work the mill has to reproduce."""
    return synapses * rate


def mill_size(parts, volume_per_part):
    """Volume of the mill, and the side of a cube holding it."""
    volume = parts * volume_per_part
    return volume, volume ** (1.0 / 3.0)


def size_block():
    ev = events_per_second()
    print(f"synaptic events a second to reproduce: {ev:.2e}"
          f"  ({SYNAPSES:.1e} synapses at {MEAN_RATE:.0f} Hz)")
    print(f"\n{'build':26s} {'parts':>10s} {'volume (m^3)':>13s} {'cube side (m)':>14s} "
          f"{'walk across':>12s}")
    rows = []
    for name, f_mech, vol in BUILDS:
        parts = ev / f_mech
        volume, side = mill_size(parts, vol)
        walk = side / WALK_SPEED
        print(f"{name:26s} {parts:10.2e} {volume:13.2e} {side:14.4g} {walk:9.0f} s")
        rows.append((name, parts, side, walk))
    print("the mill is a building, not a planet: at a centimetre a part and a hundred working")
    print("strokes a second it is a cube under 200 m on a side, and a walk across takes minutes")
    return rows


def reading_block():
    """What a visitor could take in while inside, against what the mill is doing."""
    ev = events_per_second()
    parts = ev / 100.0
    state_bits = parts                      # one bit a part, the most generous reading
    seconds = state_bits / REPORT_RATE
    behind = seconds / GAMMA_CYCLE
    print(f"\nwhat the walker could see")
    print(f"  the mill's state, at one bit a part: {state_bits:.2e} bits")
    print(f"  a visitor gets {REPORT_RATE:.0f} bits a second out, so one snapshot takes"
          f" {seconds:.3e} s = {seconds / YEAR:.3e} years")
    print(f"  the mill turns its state over every {GAMMA_CYCLE * 1e3:.0f} ms, so the visitor")
    print(f"  is behind by a factor of {behind:.3e}")
    print(f"  put the other way: in one gamma cycle the visitor reads"
          f" {REPORT_RATE * GAMMA_CYCLE:.2f} bits of {state_bits:.1e}")
    assert behind > 1e12, "the gap should be twelve orders or more"
    print("so the walker sees parts. That is what a 13-order reading gap looks like from inside,")
    print("and it would look the same in a mill that did nothing at all, which is why the")
    print("observation settles nothing about whether the mechanism is the perception")
    return state_bits, seconds, behind


def what_would_change_it():
    """How much bandwidth a visitor would need to see a whole state inside one cycle."""
    ev = events_per_second()
    state_bits = ev / 100.0
    needed = state_bits / GAMMA_CYCLE
    print(f"\nwhat it would take to see the state whole, once a cycle:"
          f" {needed:.2e} bits a second")
    print(f"  that is {needed / REPORT_RATE:.1e} times human report, and"
          f" {needed / 1e9:.2e} Gbit/s, which is engineering rather than metaphysics")
    print("  the refined claim is therefore a prediction, not an intuition: a visitor given that")
    print("  bandwidth either reports the perception or does not, and nobody has said which")
    print("  Leibniz's own answer is that no bandwidth helps, and that is what makes his version")
    print("  of the argument unfalsifiable rather than wrong")
    return needed


def main(quick=False):
    print(toy_title(__file__))
    rows = size_block()
    state_bits, seconds, behind = reading_block()
    needed = what_would_change_it()

    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.2))
    names = [r[0].split(",")[0] for r in rows]
    sides = [r[2] for r in rows]
    ax.barh(names, sides, color="steelblue")
    ax.set_xscale("log")
    ax.set_xlabel("cube side (m)")
    ax.set_title("How big the mill has to be")
    for y, s in enumerate(sides):
        ax.text(s * 1.1, y, f"{s:.3g} m", va="center", fontsize=8)

    labels = ["human report", "seeing the state\nonce a cycle"]
    rates = [REPORT_RATE, needed]
    bx.bar(labels, rates, color=["darkorange", "seagreen"])
    bx.set_yscale("log")
    bx.set_ylabel("bits a second")
    bx.set_title(f"The reading gap: {behind:.1e}")
    for x, r in enumerate(rates):
        bx.text(x, r * 1.5, f"{r:.2e}", ha="center", fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
