"""Level 4 - A second system sharing our universe, and how much it could change.

Status: [Speculative]. Suppose a system with physics of its own shares the
space we occupy, and consciousness is one place where we touch it. The
question is not whether that is conceivable but how strongly it could be
coupled before we would have noticed. This toy walks the coupling from
nothing to everything and says what each rung would already have shown.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import KB, np, plt, quick_flag, savefig, toy_title  # noqa: E402

KT = KB * 310.0
BRAIN_W = 20.0
METABOLIC_ERROR = 0.05
CHANNELS = 1e14
RATE_HZ = 1e3
CHANNEL_NUDGE = 8.56e-23          # J, a one-per-cent shift, from toy 37.1

# Each rung: what it would deliver into the brain, and what already bounds it.
RUNGS = (
    ("no coupling at all", 0.0,
     "nothing, by construction",
     "not a physical claim; it predicts the world we would see without it"),
    ("tips a channel now and then", CHANNELS * 1e-6 * RATE_HZ * CHANNEL_NUDGE,
     "one channel in a million nudged by one per cent",
     "nothing bounds this and nothing ever will from a power budget"),
    ("tips every channel, always", CHANNELS * RATE_HZ * CHANNEL_NUDGE,
     "every gating event biased by one per cent",
     "still 1e5 times under what a metabolic measurement hides"),
    ("carries one visible watt", 1.0,
     "a watt arriving from somewhere unaccounted",
     "just at the edge of a careful metabolic measurement"),
    ("carries a tenth of the budget", 2.0,
     "a tenth of the brain's power from outside",
     "would show as an energy budget that does not close"),
    ("breaks conservation outright", 20.0,
     "the brain's whole budget from outside",
     "ruled out; clocks agree to parts in 1e18 and no budget fails"),
)

# Three readings of "it has laws of its own, but not ones we could use".
READINGS = (
    ("lawful, in terms we lack",
     "a flatlander meeting a sphere; a theory whose variables are not our observables",
     "we could still fix the traces in OUR terms, which is all a test needs",
     "not hopeless: every past case of this was eventually translated"),
    ("lawful, but not compressible by us",
     "a dynamics that is not computable, or a sequence that is lawful and random",
     "its outputs would pass every test for randomness while being determined",
     "hopeless to predict, testable only as a departure from our own statistics"),
    ("not lawful in any sense",
     "no rule relates one moment to the next",
     "then physics is the wrong word, and only the contact point can be studied",
     "self-limiting: a lawless layer can be named but never described"),
)


def ladder_block():
    """How much power each rung would deliver, against what bounds it."""
    print("How strongly it could be coupled before we would know")
    print()
    hidden = BRAIN_W * METABOLIC_ERROR
    for name, watts, what, bound in RUNGS:
        if watts == 0.0:
            margin = "n/a"
        elif watts < hidden:
            margin = f"{hidden / watts:.3g} x under the limit"
        elif watts == hidden:
            margin = "exactly at the limit"
        else:
            margin = f"{watts / hidden:.3g} x OVER the limit"
        print(f"   {name:32s} {watts:11.3g} W   {margin}")
        print(f"     delivers: {what}")
        print(f"     bounded by: {bound}")
    visible = sum(1 for _, w, _, _ in RUNGS if w > hidden)
    print()
    print(f"   {visible} of the {len(RUNGS)} rungs would already have been seen."
          f" The other {len(RUNGS) - visible}")
    print("   are at or below the floor of any measurement anyone has made on a brain.")
    print("   So the honest answer to 'how much could it change things' is:")
    print("   everything about what a brain decides, and nothing about what it spends.")
    return visible


def reading_block():
    """What 'laws of its own' could mean, in three readings."""
    print()
    print("If it has laws of its own, natural to itself but not to us")
    print()
    for name, example, consequence, verdict in READINGS:
        print(f"   {name}")
        print(f"     looks like:   {example}")
        print(f"     which means:  {consequence}")
        print(f"     verdict:      {verdict}")
    print()
    print("   All three share one thing, and it is the only foothold there is.")
    print("   Wherever such a system touches ours, the touching happens in our")
    print("   terms, because that is where our instruments are. An unmeasurable")
    print("   interior is still constrained at its edge, and the edge is the")
    print("   whole of what any experiment here could ever address.")
    return len(READINGS)


def nature_block(visible):
    """How much of the universe's nature this would change."""
    print()
    print("Does it change the nature of the universe, and how much")
    print()
    print("   The question has a quantitative answer, and it is a strange one.")
    print()
    print("   By energy:     not at all. Every rung that matters sits so far")
    print("                  under the brain's own budget that nothing changes")
    print("                  in any conservation law we have ever tested.")
    print("   By dynamics:   completely. A one-per-cent bias on every gating")
    print(f"                  event is {CHANNELS * RATE_HZ:.0e} biased decisions a second,")
    print("                  which is the whole of what a brain does.")
    print("   By explanation: partly. Physics would still predict every")
    print("                  measurement it predicts now, and would no longer")
    print("                  be the complete account of why a brain did a thing.")
    print()
    print("   That is the useful shape of the idea: it is cheap in energy,")
    print("   expensive in explanation, and invisible to a budget. Which also")
    print("   means it cannot be ruled out by one, and anyone claiming it has")
    print("   been is pointing at the wrong measurement.")
    return visible


def main(quick=False):
    print(toy_title(__file__))
    print()
    visible = ladder_block()
    readings = reading_block()
    decided = nature_block(visible)

    names = [n for n, _, _, _ in RUNGS]
    watts = [max(w, 1e-12) for _, w, _, _ in RUNGS]
    hidden = BRAIN_W * METABOLIC_ERROR

    fig, ax = plt.subplots(figsize=(8.0, 4.4))
    colors = ["0.65" if w < hidden else "0.3" for w in watts]
    ax.barh(range(len(names)), watts, color=colors)
    ax.axvline(hidden, ls="--", lw=1.6, color="black",
               label=f"what a {METABOLIC_ERROR:.0%} measurement hides ({hidden:.1f} W)")
    ax.axvline(BRAIN_W, ls=":", lw=1.6, color="black",
               label=f"the brain's own budget ({BRAIN_W:.0f} W)")
    ax.set_yticks(range(len(names)))
    ax.set_yticklabels(names, fontsize=8)
    ax.set_xscale("log")
    ax.set_xlabel("power the coupling would deliver into a brain (W)")
    ax.set_title("Only the top two rungs would ever have been noticed")
    ax.legend(loc="lower right", fontsize=8)
    ax.grid(alpha=0.3, axis="x", which="both")
    savefig(fig, __file__)

    print()
    print(f"[figure] {len(RUNGS) - visible} of {len(RUNGS)} rungs sit at or under the"
          f" measurement floor, and {readings} readings of its own laws all")
    print("         end at the same place, which is the point of contact")
    return visible, readings, len(RUNGS), decided


if __name__ == "__main__":
    main(quick=quick_flag())
