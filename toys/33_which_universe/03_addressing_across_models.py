"""Level 3 - who supplies the address, and whether a search could ever find it.
Status: [Established] for the Margolus-Levitin rate; the comparison across
models is Proposed here.

Every model universe in this section has to answer one question before any of
the others matter: how is the target picked out? Section 32 priced the address
at 357 bits for any event in the observable universe at a millimetre and a
second, and said a search for it is impossible. This toy supplies the number
that claim was missing, and finds the one case where it does not hold.

The address can be supplied three ways.

    pointed at   something outside the channel names the target. A pool of
                 four pictures supplies 2 bits; a named living person supplies
                 about 33; a place and a second on Earth, 106.
    indexed      the model assumes a lookup, so the address is free. Every
                 model that does this has assumed the hard part.
    searched     the channel tries targets until one matches.

For the third, the cost is the thing to compute. A search over 2^k addresses
takes 2^k tries, or 2^(k/2) if the search is of the amplitude-amplifying kind
that quantum mechanics allows. Against that stands how many operations a
physical system can perform, which is bounded by its energy:

    rate <= 2 E / h = E / (pi hbar)    (Margolus and Levitin 1998)

which the paper itself states as about 3 x 10^33 operations per second per
joule, and which this toy reproduces as a check.

For a 1.4 kg brain, E is dominated by rest mass, and the bound is enormous.
The result is worth stating plainly because it cuts against the easy version
of the argument: 1.4 kg of matter, run at the ultimate rate its mass allows
for half an hour, gets 1.26 times the tries a square-root search over the
whole 357-bit space needs, which is to say it only just clears it. So the search is not impossible for
an object of a brain's mass. It is impossible for a brain, by thirty-four
orders at synaptic rates and fifty at the rate of conscious moments, because a
brain runs on 20 W of chemistry and not on the annihilation of its own mass.

That sharpens section 32's conclusion instead of weakening it. The target must
still be pointed at, but now for a measured reason: the shortfall is between
what a brain does and what matter could do, and any model that proposes a
search is committed to the brain running at the quantum limit for its mass.

The toy prints the address sizes, the search costs, the three rates, and which
models supply an address and which assume one.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title, C, HBAR  # noqa: E402

FULL_ADDRESS = 357.0        # bits, section 32: 1 mm and 1 s anywhere, any time
M_BRAIN = 1.4               # kg
SESSION = 1800.0            # s, a half-hour sitting

TARGETS = (
    ("one of four pictures", 4.0),
    ("a person alive now", 8.1e9),
    ("a square metre of Earth's surface", 5.100e14),
    ("a second in Earth's history", 4.54e9 * 3.15576e7),
    ("a place and a second on Earth", 5.100e14 * 4.54e9 * 3.15576e7),
)

RATES = (
    ("the Margolus-Levitin bound for 1.4 kg", None),
    ("synaptic operations", 1.0e16),
    ("neural spikes", 1.0e11),
    ("conscious moments", 1.0 / 0.3),
)

# Who supplies the 357 bits, in each model the section catalogues.
SUPPLY = {
    "a global now": "pointed at",
    "information-first": "indexed",
    "panpsychist coupling": "pointed at",
    "a complete record": "indexed",
    "nonlocal hidden variables": "pointed at",
    "retrocausal": "pointed at",
    "a computed universe": "indexed",
    "a world-state coupling": "indexed",
}


def margolus_levitin(energy_joules):
    """The greatest number of orthogonal states per second, 2E/h = E/(pi hbar)."""
    return energy_joules / (math.pi * HBAR)


def brain_rate():
    """The bound for a brain's mass, whose rest energy dominates any other term."""
    return margolus_levitin(M_BRAIN * C ** 2)


def address_block():
    print("How many bits name the target")
    for label, n in TARGETS:
        print(f"  {label:36} {n:.3e} -> {math.log2(n):6.1f} bits")
    print(f"  {'any event, anywhere, ever (section 32)':36} {'':11}    {FULL_ADDRESS:6.1f} bits")


def search_block():
    print("\nWhether a search could supply it")
    root = FULL_ADDRESS / 2.0
    tries = 2.0 ** root
    print(f"  brute force over 2^{FULL_ADDRESS:.0f} is 10^{FULL_ADDRESS * math.log10(2.0):.1f} tries")
    print(f"  a square-root search leaves 2^{root:.1f} = {tries:.3e} tries")
    per_joule = margolus_levitin(1.0)
    print(f"  check: the bound for one joule is {per_joule:.3e} operations per second,"
          f" against the paper's 3e33")
    assert 2.5e33 < per_joule < 3.5e33, "the bound must reproduce the paper's own figure"
    out = {}
    for label, rate in RATES:
        r = brain_rate() if rate is None else rate
        have = r * SESSION
        ratio = have / tries
        if ratio >= 1.0:
            verdict = f"enough, {ratio:.2f} times over"
        else:
            verdict = f"short by 10^{math.log10(1.0 / ratio):.1f}"
        print(f"  {label:38} {r:.3e}/s -> {have:.3e} tries, {verdict}")
        out[label] = ratio
    return out, tries


def supply_block():
    print("\nWho supplies the address, by model")
    for name, how in SUPPLY.items():
        note = "assumes the lookup" if how == "indexed" else "needs a pointer from outside"
        print(f"  {name:28} {how:12} {note}")
    indexed = sum(1 for v in SUPPLY.values() if v == "indexed")
    print(f"\n  {indexed} of {len(SUPPLY)} models answer addressing by assuming an index,")
    print("  and the other half need something outside the channel to point.")
    print("  No model in the catalogue derives an address from its own physics.")
    return indexed


def main(quick=False):
    print(f"{toy_title(__file__)}\n")
    address_block()
    ratios, tries = search_block()
    indexed = supply_block()

    assert ratios["the Margolus-Levitin bound for 1.4 kg"] > 1.0, \
        "the ultimate bound must clear a square-root search"
    assert ratios["synaptic operations"] < 1.0e-30, \
        "synaptic rates must fall far short"
    assert 0 < indexed < len(SUPPLY), "both answers must be represented"

    if quick:
        return

    fig, ax = plt.subplots(figsize=(7.4, 3.8))
    labels = [lab.replace(" bound for 1.4 kg", "\nbound").replace(" ", "\n", 1)
              for lab, _ in RATES]
    vals = [math.log10(ratios[lab]) for lab, _ in RATES]
    ax.bar(labels, vals, color=["0.3" if v >= 0 else "0.65" for v in vals])
    ax.axhline(0.0, color="black", lw=1.0)
    ax.set_ylabel("log10 (tries available / tries needed)")
    ax.set_title("Whether a search could find a 357-bit address in half an hour")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
