"""Level 4 - Eccles's dualist interactionism, priced in bits, watts and trials.
Status: [Proposed here] for the price and the trial count; the quantal release mechanism is
[Established] and sourced to Beck and Eccles 1992. The maturation milestones and the
contested brain-size slope are [Established] as their sources report them, and the test
costs are [Derived here].

John Eccles spent his last years defending the one position almost nobody else
would: that a non-physical mind acts on the brain. The standard objection was
that this breaks conservation of energy, and Eccles's answer, worked out with
the physicist Friedrich Beck, was that it need not, because the brain already
has a step that runs on probability rather than on force. Transmitter release
is quantal and fires with a probability well under one, and Beck and Eccles
modelled it as a tunnelling process. Their proposal was that intention shifts
that probability a little, across the thousands of synapses on a pyramidal
cell, and that no energy has to be delivered to shift a probability.

This toy takes that at its word and charges for it anyway, at Landauer's bound,
as if every biased release were a bit written into the brain. Then it asks how
many trials it would take to see the shift at one synapse.

The result is not the one the textbook objection expects, and it is also not a
rescue. It moves the theory's problem from one place to another.

A second block takes the other old idea that bears on this study: the brain as a filter
on a wider consciousness, which is Bergson's in 1896 and Huxley's "reducing valve" in
1954. Development is where it is decidable, because the filter tightening is measured.
The block sets the three published maturation milestones against each other, prices the
age-graded test the idea implies, and reads the same idea across evolution, where the
claim of a recent fall in brain size is contested in its own literature.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title, KB  # noqa: E402

P_BASE = 0.25              # baseline release probability, well under one as reported
P_SHIFT = 0.26             # the biased probability, a four per cent relative change
SYNAPSES = 1.5e14          # synapses in a human brain, the usual order (section 2)
MEAN_RATE = 4.0            # Hz, a mean cortical firing rate in the measured range
BODY_T = 310.0             # K
BRAIN_W = 20.0             # W, the brain's whole power budget
Z_ALPHA = 2.575829         # one-sided alpha of 0.005, the study's standard
Z_BETA = 0.841621          # 80 per cent power
RATES = (10.0, 1.0, 0.1)   # Hz, stimulation rates paired recordings actually use

# The other old idea that priced out: the brain as a filter on a wider consciousness
# (Bergson 1896, Huxley's "reducing valve" 1954). Development is its decisive test, because
# pruning and myelination are the filter tightening, and both are measured.
MILESTONES = [
    ("auditory cortex, synapse elimination ended by", 12.0),
    ("prefrontal cortex, synapse elimination into midadolescence", 16.0),
    ("association tracts, still maturing past adolescence", 32.0),
]
ADULT_RATE = 0.32      # the hit rate the positive ganzfeld reviews report
CHANCE_RATE = 0.25     # four alternatives
GANZFELD_N = 1198      # trials in the 1999 meta-analysis this study already uses
CHILD_RATES = (0.50, 0.45, 0.40, 0.37, 0.35)
EQUIV_MARGINS = (0.10, 0.07, 0.05)
Z_ALPHA_2 = 1.959964   # two-sided alpha of 0.05, for the equivalence arm
# Villmoare & Grabowski (2022), Frontiers in Ecology and Evolution 10, article 963568:
# a reassessment of DeSilva et al. (2021) on the same 987 fossil and museum specimens.
HOLOCENE_SLOPE = 2.78e-5       # their cranial size units a year, over the last 300 ka
HOLOCENE_SLOPE_ERR = 8.89e-5
HOLOCENE_P = 0.754


def n_two_proportions(p1, p2, z_a=Z_ALPHA, z_b=Z_BETA):
    """Per-arm trials to tell two hit rates apart."""
    pbar = 0.5 * (p1 + p2)
    num = (z_a * np.sqrt(2 * pbar * (1 - pbar))
           + z_b * np.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2
    return int(np.ceil(num / (p1 - p2) ** 2))


def n_for_agreement(p, margin, z_a=Z_ALPHA_2, z_b=Z_BETA):
    """Per-arm trials to show two age bands agree within a margin."""
    return int(np.ceil(2 * p * (1 - p) * (z_a + z_b) ** 2 / margin ** 2))


def filter_block():
    """What the reducing-valve idea owes, and what its own test would cost."""
    print("The reducing valve, and the one measurement that would settle it")
    print("  The idea is that a brain filters a wider consciousness, so loosening the filter")
    print("  lets more through. Development is where it is testable, because the filter")
    print("  tightening is measured: synapses are overproduced and then eliminated, and")
    print("  white matter keeps maturing for two decades after that starts.")
    print("\n  milestone                                                      age")
    for name, age in MILESTONES:
        print(f"  {name:58s} {age:5.1f}")
    spread = MILESTONES[-1][1] - MILESTONES[0][1]
    print(f"  The three run {spread:.0f} years apart, so the model has to name its tissue before")
    print("  it predicts an age at all. No version of it names one.")

    print(f"\n  What an age-graded test costs, against the adult rate of {ADULT_RATE:.2f}:")
    print("  child rate assumed     gap     trials an age band   the 1,198-trial record is")
    rows = []
    for pc in CHILD_RATES:
        n = n_two_proportions(pc, ADULT_RATE)
        rows.append((pc, n))
        print(f"  {pc:10.2f}        {pc - ADULT_RATE:10.2f}   {n:14,d}   {GANZFELD_N / n:10.2f} times it")
    strong = rows[0][1]
    assert strong < GANZFELD_N, "the strong reading must cost less than the record already holds"
    print(f"\n  So the strong reading, a filter wide open in childhood, needs {strong} trials an")
    print(f"  age band, which is a {GANZFELD_N / strong:.1f}th of what has already been spent in this")
    print("  literature without recording anyone's age. The weak readings are the expensive ones.")

    whole = ADULT_RATE - CHANCE_RATE
    print("\n  And the other arm, since no difference is not agreement:")
    for m in EQUIV_MARGINS:
        print(f"    agreement within {m:.2f}: {n_for_agreement(ADULT_RATE, m):,d} trials an age band"
              f"   ({m / whole:.2f} of the whole claimed effect)")
    print(f"  The whole claimed effect is {whole:.2f} over chance, so even the tightest margin")
    print("  priced here is most of it. Showing the rate does not change with age costs more")
    print("  than finding that it does, as it did for the species comparison in section 30.")
    assert min(CHILD_RATES) > CHANCE_RATE, "every assumed child rate must beat chance"

    print("\n  The same idea read across evolution, where the claim is contested in its own")
    print("  literature. One side reports a drop of about a standard deviation in the last")
    print("  10,000 years; the reassessment of the same material reports a slope of")
    print(f"  {HOLOCENE_SLOPE:+.3g} +/- {HOLOCENE_SLOPE_ERR:.3g} a year over 300 ka, p = {HOLOCENE_P:.3f}.")
    hi = HOLOCENE_SLOPE + Z_ALPHA_2 * HOLOCENE_SLOPE_ERR
    lo = HOLOCENE_SLOPE - Z_ALPHA_2 * HOLOCENE_SLOPE_ERR
    print(f"  That puts the true rate between {lo:+.3g} and {hi:+.3g} a year at 95 per cent, which")
    print(f"  over 3,000 years is {lo * 3000:+.3g} to {hi * 3000:+.3g} and over 10,000 years")
    print(f"  {lo * 10000:+.3g} to {hi * 10000:+.3g}, in their own size units.")
    assert lo < 0.0 < hi, "the reassessment's interval must straddle zero"
    print("  Two things follow. The interval straddles zero, so no decrease is established by")
    print("  it, and the point estimate is positive, pointing the other way from the claim")
    print("  though not significantly. And the units are a cranial size variable, not")
    print("  millilitres, so this cannot be set beside the standard-deviation figure without")
    print("  the spread in the same units, which was not read (check 39).")
    return rows, spread




def relative_entropy(p, q):
    """Bits a receiver needs to tell a p-coin from a q-coin, per toss."""
    return p * np.log2(p / q) + (1 - p) * np.log2((1 - p) / (1 - q))


def landauer_j():
    return KB * BODY_T * np.log(2.0)


def cost_block():
    bits = relative_entropy(P_SHIFT, P_BASE)
    print(f"biasing one release from p = {P_BASE} to p = {P_SHIFT}")
    print(f"  that is {relative_entropy(P_SHIFT, P_BASE):.3e} bits of steering, per attempt")
    print(f"  which is {bits * 1e6:.1f} millionths of a bit: a nudge, not a message")

    attempts = SYNAPSES * MEAN_RATE
    rate_bits = attempts * bits
    print(f"\n  across the whole brain, {SYNAPSES:.1e} synapses at {MEAN_RATE:.0f} Hz is"
          f" {attempts:.2e} attempts a second")
    print(f"  steering every one of them costs {rate_bits:.2e} bits a second")

    j = landauer_j()
    watts = rate_bits * j
    print(f"\n  at Landauer's bound, {j:.3e} J a bit at {BODY_T:.0f} K, that is {watts:.2e} W")
    print(f"  against the brain's own {BRAIN_W:.0f} W, a fraction of {watts / BRAIN_W:.1e},"
          f" short by {np.log10(BRAIN_W / watts):.0f} orders")
    print("  so the energy objection has no force. Even charged as information, and charged")
    print("  for every synapse in the head at once, the interaction is free at the brain's")
    print("  own scale. Whatever is wrong with this theory, it is not the energy")
    assert watts / BRAIN_W < 1e-9, "the cost should be many orders under the budget"
    return bits, rate_bits, watts


def trials_block():
    """Trials to see the shift at one synapse, by the study's own power formula."""
    num = (Z_ALPHA * np.sqrt(P_BASE * (1 - P_BASE))
           + Z_BETA * np.sqrt(P_SHIFT * (1 - P_SHIFT)))
    n = int(np.ceil(num ** 2 / (P_SHIFT - P_BASE) ** 2))
    print(f"\nseeing the shift at one synapse, at the study's alpha of 0.005 and 80 per cent"
          f" power")
    print(f"  {n:,} trials an arm, by the same formula sections 13 and 32 use")
    print(f"{'stimulation':>14s} {'recording time':>16s}")
    for r in RATES:
        hours = n / r / 3600.0
        unit = f"{hours:.2f} hours" if hours < 48 else f"{hours / 24:.1f} days"
        print(f"{f'{r:g} Hz':>14s} {unit:>16s}")
    print("  paired recordings run in this range, so the whole measurement is somewhere")
    print("  between an afternoon and a few days at a single synapse")
    assert 2e4 < n < 2.3e4, "the trial count should land near twenty-two thousand"
    return n


def what_it_settles(n):
    print("\nwhat a result would and would not show")
    print(f"  the experiment is two blocks at one synapse, {n:,} trials each, differing in")
    print("  nothing but whether the animal is about to make the movement that cell serves")
    print("  it has never been run, and nothing but patience stands in the way")
    print("  but a shift would not show a non-physical mind, because every ordinary")
    print("  mechanism predicts the same shift: neuromodulation, presynaptic inhibition and")
    print("  attention all change release probability, and all are physical")
    print("  so the theory's trouble is not that its prediction is too small to measure.")
    print("  Its prediction is measurable and its trouble is that a positive result belongs")
    print("  to the physiology as readily as to the mind. A theory is unfalsifiable when")
    print("  nothing can tell it from its rival, and that is the case here, in the one place")
    print("  where Beck and Eccles made it quantitative")
    print("  the refined version has to say what intention would do that modulation cannot:")
    print("  a different dependence on timing, on the cell's state, or on which synapses move")
    print("  together. Until it says that, the trial count above buys nothing")


# The author asked whether the Tree of Life can be converted into physics principles rather
# than only interpreted. One element of it can be measured rather than argued about: the
# diagram is a graph, so its three-pillar "balance" is either an exact symmetry or it is not,
# and either way the answer is a calculation. The Kircher arrangement is used, ten sefirot
# and the twenty-two paths. What the tradition means by the diagram is a separate matter,
# stated in the section; this block measures the figure and nothing else.
TREE_EDGES = ((1, 2), (1, 3), (1, 6), (2, 3), (2, 4), (2, 6), (3, 5), (3, 6),
              (4, 5), (4, 6), (4, 7), (5, 6), (5, 8), (6, 7), (6, 8), (6, 9),
              (7, 8), (7, 9), (7, 10), (8, 9), (8, 10), (9, 10))
TREE_NODES = 10
PILLAR_SWAP = {1: 1, 2: 3, 3: 2, 4: 5, 5: 4, 6: 6, 7: 8, 8: 7, 9: 9, 10: 10}


def edge_set(edges):
    return {tuple(sorted(e)) for e in edges}


def is_invariant(edges, perm):
    """Does this relabelling leave the graph the same?"""
    es = edge_set(edges)
    return {tuple(sorted((perm[a], perm[b]))) for a, b in es} == es


def automorphisms(edges, n=TREE_NODES):
    """How many relabellings leave the graph unchanged, counting the identity."""
    import itertools
    es = edge_set(edges)
    degree = {i: 0 for i in range(1, n + 1)}
    for a, b in es:
        degree[a] += 1
        degree[b] += 1
    by_degree = {}
    for node, d in degree.items():
        by_degree.setdefault(d, []).append(node)
    originals = list(by_degree.values())
    pools = [list(itertools.permutations(group)) for group in originals]
    found = 0
    for combo in itertools.product(*pools):
        perm = {}
        for group, shuffled in zip(originals, combo):
            perm.update(dict(zip(group, shuffled)))
        if is_invariant(edges, perm):
            found += 1
    return found


def tree_of_life_block(samples=3000, seed=7):
    """Measure the diagram as a graph, and say how special the measurement makes it."""
    import itertools
    import random as _random
    adjacency = np.zeros((TREE_NODES, TREE_NODES))
    for a, b in TREE_EDGES:
        adjacency[a - 1, b - 1] = adjacency[b - 1, a - 1] = 1.0
    degree = adjacency.sum(axis=1)
    laplacian = np.diag(degree) - adjacency
    spectrum = np.sort(np.linalg.eigvalsh(adjacency))
    connectivity = float(np.sort(np.linalg.eigvalsh(laplacian))[1])
    symmetric = is_invariant(TREE_EDGES, PILLAR_SWAP)
    order = automorphisms(TREE_EDGES)
    fixed = sorted(k for k, v in PILLAR_SWAP.items() if k == v)

    _random.seed(seed)
    pairs = list(itertools.combinations(range(1, TREE_NODES + 1), 2))
    with_symmetry = 0
    for _ in range(samples):
        drawn = _random.sample(pairs, len(TREE_EDGES))
        if automorphisms(drawn) > 1:
            with_symmetry += 1
    share = with_symmetry / samples

    print("\nthe Tree of Life measured as a graph, which is the one part that can be")
    print(f"    {TREE_NODES} nodes, {len(TREE_EDGES)} edges, the busiest node carrying"
          f" {int(degree.max())} of them")
    print(f"    the left-right pillar exchange leaves the figure unchanged:"
          f" {'yes' if symmetric else 'no'}")
    print(f"    its whole symmetry group has order {order}, so that exchange is the only"
          f" symmetry there is,")
    print(f"    and the nodes it fixes are exactly the middle pillar, {fixed}")
    print(f"    adjacency spectrum runs {spectrum[0]:.3f} to {spectrum[-1]:.3f};"
          f" algebraic connectivity {connectivity:.4f}")
    print(f"    Of {samples:,} random graphs with the same {TREE_NODES} nodes and"
          f" {len(TREE_EDGES)} edges, {with_symmetry:,}")
    print(f"    have some symmetry, which is {share * 100:.1f} per cent, so one graph in"
          f" {1.0 / share:.1f} does.")
    print("    The honest reading is in two halves. The three-pillar balance is a real")
    print("    symmetry rather than a figure of speech: the exchange is exact and its fixed")
    print("    axis is exactly the middle pillar, which is what a physicist means by a parity")
    print("    symmetry and its invariant subspace. But a symmetry of that kind is not rare")
    print("    enough to be evidence of anything, since about one random graph in six has")
    print("    one, so the measurement supports the translation of the language and not any")
    print("    claim that the figure encodes physics.")
    return order, share, connectivity, float(degree.max())


def main(quick=False):
    print(toy_title(__file__))
    filter_block()
    print()
    bits, rate_bits, watts = cost_block()
    n = trials_block()
    order, share, conn, hub = tree_of_life_block()
    what_it_settles(n)

    shifts = np.linspace(0.251, 0.33, 60 if quick else 400)
    bits_each = np.array([relative_entropy(p, P_BASE) for p in shifts])
    num = (Z_ALPHA * np.sqrt(P_BASE * (1 - P_BASE))
           + Z_BETA * np.sqrt(shifts * (1 - shifts)))
    trials = num ** 2 / (shifts - P_BASE) ** 2

    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.0, 4.2))
    ax.plot(shifts, bits_each * SYNAPSES * MEAN_RATE * landauer_j(), color="steelblue")
    ax.axhline(BRAIN_W, color="indianred", lw=1.0, ls="--", label=f"the brain's {BRAIN_W:.0f} W")
    ax.set(yscale="log", xlabel="biased release probability",
           ylabel="watts to steer every synapse",
           title="The interaction costs nothing the brain would notice")
    ax.legend(fontsize=8)

    bx.plot(shifts, trials, color="seagreen")
    bx.axvline(P_SHIFT, color="grey", lw=0.9, ls=":", label=f"p = {P_SHIFT}")
    bx.set(yscale="log", xlabel="biased release probability",
           ylabel="trials an arm to see it",
           title="And it is measurable at one synapse")
    bx.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
