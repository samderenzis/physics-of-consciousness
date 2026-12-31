"""Level 1 - The case for and against a fundamental consciousness.

Status: [Speculative]. Neither side of this argument is settled, and the toy
takes no side. What it does is price the one objection that is usually
treated as decisive, which is that no extra force has ever been measured
acting on a neuron. The surprise is how weak that objection is.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import KB, QE, np, plt, quick_flag, savefig, toy_title  # noqa: E402

T_BODY = 310.0                 # K, body temperature
KT = KB * T_BODY               # J, the thermal quantum a nudge competes with
GATING_CHARGE = 12.0           # elementary charges, a voltage-gated channel's
MEMBRANE_V = 0.070             # V, resting potential across the membrane
BRAIN_W = 20.0                 # W, the adult brain's power
BRAIN_KG = 1.4                 # kg
METABOLIC_ERROR = 0.05         # the fraction a careful measurement can hide
CHANNELS = 1e14                # channels in a human brain, order of magnitude
RATE_HZ = 1e3                  # the fastest they gate

# Each argument, which way it cuts, and the measurement that would move it.
ARGUMENTS = (
    ("for", "argument", "The hard problem: structure and function leave the felt quality out",
     "An account that derives a quality from a mechanism, accepted by both camps"),
    ("for", "argument", "Physics gives relations, so something must carry the intrinsic nature",
     "A physics whose terms are not relational, or a reason none is needed"),
    ("for", "argument", "Awareness is reported as always present, with no off state from inside",
     "A report of its absence that cannot be a lost memory (section 43 has reports of gaps)"),
    ("for", "argument", "Strong emergence has no accepted example anywhere else in nature",
     "One uncontested case of a genuinely new power emerging from arrangement"),
    ("against", "experiment", "Anaesthesia, lesions and drugs change experience by changing tissue",
     "An experience that survives the tissue it depends on, measured not reported"),
    ("against", "argument", "The combination problem: many small subjects make no large one",
     "A rule that says when subjects combine, with a case that obeys it"),
    ("against", "experiment", "Causal closure: no unaccounted force has been measured on a neuron",
     "An energy or force budget that fails to close in living tissue"),
    ("against", "argument", "Parsimony: a new fundamental is a large price for one puzzle",
     "The puzzle solved without it, or the price paid and something bought"),
    ("against", "experiment", "Illusionism explains why it would seem fundamental either way",
     "An introspective report that illusionism cannot model"),
)


def nudge_energy(fraction):
    """Work to shift a fair coin's open probability by this fraction."""
    p = 0.5
    q = p * (1.0 + fraction)
    return KT * np.log((q / (1.0 - q)) / (p / (1.0 - p)))


def gating_work():
    """Work to gate one channel outright, for scale."""
    return GATING_CHARGE * QE * MEMBRANE_V


def budget_block():
    """What a nudge at a tipping point costs against what a brain spends."""
    print("The one objection that can be priced")
    print()
    print(f"  gating a channel outright      {gating_work():10.3g} J"
          f"  = {gating_work() / KT:7.1f} kT")
    for frac, label in ((0.01, "one per cent"), (0.10, "ten per cent"),
                        (0.50, "fifty per cent")):
        e = nudge_energy(frac)
        print(f"  shifting it by {label:14s} {e:10.3g} J  = {e / KT:7.3f} kT")
    print()
    every = CHANNELS * RATE_HZ * nudge_energy(0.01)
    hidden = BRAIN_W * METABOLIC_ERROR
    print(f"  nudging EVERY channel in the brain, every time it gates:")
    print(f"    {CHANNELS:.0e} channels x {RATE_HZ:.0e} Hz x {nudge_energy(0.01):.3g} J"
          f" = {every:.3g} W, or {every * 1e6:.2f} uW")
    print(f"  the brain spends {BRAIN_W:.0f} W over {BRAIN_KG:.1f} kg"
          f" ({BRAIN_W / BRAIN_KG:.1f} W/kg), so that is"
          f" {100 * every / BRAIN_W:.6f} % of its budget")
    print(f"  a careful metabolic measurement hides {hidden:.1f} W, which is"
          f" {hidden / every:.3g} times more")
    print()
    print("  So the causal-closure objection does not bite on energy. Whatever")
    print("  rules this idea out, a power budget is not it, and a paper that")
    print("  leans on 'no unaccounted energy' is leaning on nothing.")
    return every


def ledger_block():
    """Every argument with the observation that would move it."""
    print()
    print("Each argument, and what would move it")
    print()
    for side, kind, claim, mover in ARGUMENTS:
        print(f"  [{side:7s}] [{kind:10s}] {claim}")
        print(f"                         moved by: {mover}")
    fors = sum(1 for s, _, _, _ in ARGUMENTS if s == "for")
    against = len(ARGUMENTS) - fors
    by_argument = sum(1 for _, k, _, _ in ARGUMENTS if k == "argument")
    print()
    print(f"  {fors} arguments for, {against} against, and not one of the"
          f" {len(ARGUMENTS)} is settled by a measurement anyone has made.")
    print(f"  {by_argument} of the {len(ARGUMENTS)} would be moved by an argument"
          f" rather than an experiment,")
    print(f"  and only {len(ARGUMENTS) - by_argument} by something a laboratory could do,"
          f" which is why the dispute has lasted.")
    return fors, against, by_argument


def main(quick=False):
    print(toy_title(__file__))
    print()
    every = budget_block()
    fors, against, by_argument = ledger_block()

    fractions = np.logspace(-4, np.log10(0.98), 200 if not quick else 40)
    costs = np.array([CHANNELS * RATE_HZ * nudge_energy(f) for f in fractions])

    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    ax.loglog(fractions * 100, costs, lw=2, label="cost of nudging every channel")
    ax.axhline(BRAIN_W, ls="--", lw=1.4, color="0.35",
               label=f"the brain's own {BRAIN_W:.0f} W")
    ax.axhline(BRAIN_W * METABOLIC_ERROR, ls=":", lw=1.4, color="0.5",
               label=f"what a {METABOLIC_ERROR:.0%} measurement hides")
    ax.set_xlabel("shift in a channel's open probability (per cent)")
    ax.set_ylabel("power the shift would take (W)")
    ax.set_title("A nudge at a tipping point costs almost nothing")
    ax.legend(loc="lower right", fontsize=8)
    ax.grid(alpha=0.3, which="both")
    savefig(fig, __file__)

    print()
    worst = float(costs.max())
    hidden = BRAIN_W * METABOLIC_ERROR
    print(f"[figure] even at the top of the sweep, nudging every channel by"
          f" {fractions[-1] * 100:.0f} % costs {worst:.3g} W,")
    print(f"         still {hidden / worst:.0f} times under what a metabolic"
          f" measurement hides,")
    print("         so the curve never crosses either line and no shift large")
    print("         enough to matter would show up in a power budget at all.")
    return every, fors, against, by_argument, worst


if __name__ == "__main__":
    main(quick=quick_flag())
