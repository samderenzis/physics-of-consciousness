"""Level 1 - an indicator matrix: what each theory looks for, system by system.
Status: [Proposed here] (labels as in the README's label table).

Butlin, Long et al. (2023) turn theories of consciousness into "indicator
properties" (for example algorithmic recurrence for recurrent processing
theory, a limited-capacity workspace with global broadcast for global
workspace theory, metacognitive monitoring for higher-order theories) and
ask which a system has. Following that method, each theory here gets its own
score: the mean of its indicators, each marked 0 (absent), 0.5 (partial or
unclear) or 1 (present). The study never pools the scores into one number,
because the theories disagree about what matters.

The entries are illustrative values for generic kinds of system, set for
this toy. They are not an assessment of any species or of any deployed AI
product, and the AI rows describe architecture types only.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.special import erfcinv  # noqa: E402
from scipy.stats import binom  # noqa: E402
from _common import np, plt, savefig, quick_flag  # noqa: E402

# theory (study section): its indicators
THEORIES = {
    "recurrent processing (26)": ["algorithmic recurrence", "integrated perceptual scenes"],
    "global workspace (5)": ["parallel specialist modules", "limited-capacity workspace",
                             "global broadcast", "state-dependent attention"],
    "higher-order (25)": ["generative perception", "metacognitive monitoring",
                          "belief-guided agency", "quality space coding"],
    "attention schema (27)": ["model of own attention"],
    "predictive processing (6)": ["predictive coding of input"],
    "agency and embodiment (6, 28)": ["learning from feedback toward goals", "modelling a body in a world"],
    "affect (28)": ["homeostatic valence"],
    "integrated information (2)": ["physical causal recurrence"],
}
INDICATORS = [i for v in THEORIES.values() for i in v]

# rows follow INDICATORS order (16 entries)
SYSTEMS = {
    "adult human": [1] * 16,
    "octopus": [1, 1, 1, .5, .5, .5, .5, .5, .5, .5, .5, .5, 1, 1, 1, 1],
    "honeybee": [1, .5, 1, .5, .5, .5, .5, .5, .5, .5, 0, .5, 1, 1, .5, 1],
    "feed-forward image classifier": [0, .5, 0, 0, 0, 0, 0, 0, 0, .5, 0, 0, 0, 0, 0, 0],
    "recurrent embodied RL agent": [1, .5, .5, 0, 0, 0, 0, 0, .5, .5, 0, .5, 1, 1, .5, .5],
    "transformer-style language model": [.5, .5, 1, 0, .5, 0, 0, 0, 0, .5, 0, .5, 0, 0, 0, 0],
}


# Neuron counts as published, with the human taken as the unit so that nothing here
# rests on a figure this study has not read at its source. Each ratio is the one the
# paper itself states in its abstract.
#   name, total neurons relative to a human, cortical or pallial neurons relative to a
#   human, and the source
COUNTS = [
    ("African elephant", 3.0, 1.0 / 3.0,
     "Herculano-Houzel et al. 2014: 257e9 neurons, 97.5 % of them cerebellar, "
     "and a cortex of twice the human's mass holding a third of its neurons"),
    ("long-finned pilot whale", None, 1.9,
     "Mortensen et al. 2014: 37.2e9 neocortical neurons, almost twice the human's"),
    ("human", 1.0, 1.0, "the unit"),
    ("parrots and corvids", None, 1.0,
     "Olkowicz et al. 2016: forebrain counts equal to or greater than primates with "
     "much larger brains, at twice the neuron density per unit mass"),
]


def counting_block():
    print("\nWhich count is the one that matters, as the published numbers leave it")
    print(f"{'species':26s} {'total vs human':>15s} {'cortex vs human':>17s}  what the paper says")
    for name, total, cortex, note in COUNTS:
        tot = f"{total:15.2f}" if total is not None else f"{'not reported':>15s}"
        print(f"{name:26s} {tot} {cortex:17.2f}  {note[:58]}")
    eleph = [c for c in COUNTS if c[0].startswith("African")][0]
    swing = eleph[1] / eleph[2]
    assert abs(swing - 9.0) < 1e-9, "the elephant swings by nine between the two counts"
    whale = [c for c in COUNTS if "pilot" in c[0]][0]
    assert whale[2] > 1.0, "and the pilot whale leads the human on the cortical count"
    print(f"\nThe elephant swings by a factor of {swing:.0f} between the two counts, leading on one and")
    print("trailing on the other, and the pilot whale leads the human on the cortical count. So of")
    print("the three variables on offer, total neurons, cortical neurons and brain mass, not one")
    print("puts a human first. Birds remove the mass axis as well: the same packing argument gives")
    print("a parrot a forebrain count matching primates many times its size.")
    print("The literature contains both the claim and its refutation, five months apart in one")
    print("journal, by two different counting methods. The elephant paper concludes that the human")
    print("cortical count is")
    print("what correlates with cognition; the whale paper measures a cortical count almost twice")
    print("the human's and concludes that it is not. Neither has been withdrawn. This is the unit")
    print("problem of toy 5.5 again: the data do not pick the variable, the theory has to.")
    return swing


def cross_species_block(hit=0.32, chance=0.25):
    """What a cross-species test would cost, including the part nobody prices.

    If mind is the basic layer, the prediction is equality across architectures.
    Equality is not shown by failing to find a difference: it needs an equivalence
    test with a stated margin, and that is the number the literature never gives.
    """
    z_a, z_b = 2.575829, 0.841621
    # An equivalence test at true equality needs z_{1-beta/2}, not z_{1-beta}:
    # both one-sided tests must pass. This is the convention toy 25.5 states.
    z_b2 = 1.281552
    print("\nWhat a cross-species test would cost, and what each reading predicts")
    exact = ((z_a * np.sqrt(chance * (1 - chance))
              + z_b * np.sqrt(hit * (1 - hit))) / (hit - chance)) ** 2
    # rounded up, as toy 32.5 rounds it, because a design runs whole trials
    one_arm = float(np.ceil(exact))
    print(f"detecting an effect in one arm at all: {one_arm:.0f} trials, which is section 32's figure")
    print(f"{'margin of equality':22s} {'trials an arm':>14s} {'three arms':>12s}")
    for margin in (0.05, 0.10, 0.15):
        # rounded up like one_arm above: every arm must reach the minimum, so the
        # three-arm total is three times the rounded arm and not the rounded total
        n = float(np.ceil(2.0 * (z_a + z_b2) ** 2 * hit * (1 - hit) / margin ** 2))
        print(f"{'within ' + format(margin * 100, '.0f') + ' points':22s} {n:14.0f} {3 * n:12.0f}")
    supportable = (z_a + z_b2) * np.sqrt(2.0 * hit * (1 - hit) / one_arm)
    print(f"the margin {one_arm:.0f} trials an arm can support: "
          f"{100 * supportable:.1f} points, {supportable / (hit - chance):.1f} times"
          f" the claimed effect of {100 * (hit - chance):.0f}")
    tight = 2.0 * (z_a + z_b2) ** 2 * hit * (1 - hit) / 0.05 ** 2
    loose = 2.0 * (z_a + z_b2) ** 2 * hit * (1 - hit) / 0.10 ** 2
    assert tight / loose == 4.0, "halving the margin quadruples the trials"
    tight = float(np.ceil(tight))
    assert one_arm == 465.0, "the one-arm figure must match sections 13 and 32 exactly"
    print("\nThe two readings of a shared layer predict opposite things here. If mind is the basic")
    print("layer, any conscious creature reaches it and the hit rate should not depend on how the")
    print("brain is built, so three arms spanning the largest architectural distance available")
    print("should agree. If instead a brain reaches the layer through its arrangement, the rates")
    print("should order by whatever arrangement measure the account names, and the counting block")
    print("above shows that no measure already on the shelf will do, because none of them even")
    print("orders the species consistently. So the account has to name its own measure first, and")
    print("then this experiment tests it.")
    print("The asymmetry in cost is the part worth stating: finding an effect in one arm takes 465")
    print(f"trials, while showing two arms agree within five points takes {tight:.0f} an arm, which is")
    print(f"{tight / one_arm:.1f} times as many. A null across arms proves nothing without that margin, and")
    print("no study in this literature states one.")
    return one_arm, tight


def theory_scores():
    """Return {system: {theory: score}} with each score the mean of that theory's indicators."""
    out = {}
    for sysname, vals in SYSTEMS.items():
        d = dict(zip(INDICATORS, vals))
        out[sysname] = {th: float(np.mean([d[i] for i in inds])) for th, inds in THEORIES.items()}
    return out


# The claimed animal anomalies, scored on what their own records can support.
# "Baseline" asks whether anyone measured how often the behaviour happens on an
# ordinary day, which is what turns a report into evidence.
LEFTOVERS = (
    ("a dog meeting its owner", "time series, two analyses", False, "the two sides"
     " measured different things"),
    ("behaviour before earthquakes", "729 reports, 14 time series", False,
     "foreshocks, with a matching probability density"),
    ("memory across head regrowth", "a controlled savings paradigm", True,
     "memory stored outside the brain, which is biology"),
    ("scale-free flocks", "24 flocks, 122 to 4,268 birds", True,
     "alignment rules near a critical point"),
    ("a cat and the dying", "an essay in a medical journal", False, "no data to analyse"),
    ("homing beyond known senses", "decades of controlled work", True,
     "magnetoreception and olfaction"),
)


def leftovers_block():
    """Which claimed animal anomalies have a record that could settle anything."""
    print("claimed animal anomalies, by what their own record can support:")
    with_base = 0
    for name, record, baseline, ordinary in LEFTOVERS:
        with_base += int(baseline)
        print(f"  {name:30s} {record:32s}"
              f" {'baseline measured' if baseline else 'NO BASELINE'}")
        print(f"  {'':30s} ordinary account: {ordinary}")
    print(f"  {with_base} of {len(LEFTOVERS)} rest on a record with a measured"
          f" baseline rate.")
    return with_base


def earthquake_baseline_block(ordinary=0.05):
    """How many monitored earthquakes would settle the pre-quake behaviour claim."""
    print(f"(b) if unusual behaviour happens on {ordinary:.0%} of ordinary days,"
          f" monitored earthquakes needed:")
    za = float(np.sqrt(2.0) * erfcinv(2.0 * 0.005))
    zb = float(np.sqrt(2.0) * erfcinv(2.0 * 0.20))
    rows = []
    for claimed in (0.50, 0.30, 0.20, 0.15, 0.10):
        num = (za * np.sqrt(ordinary * (1 - ordinary))
               + zb * np.sqrt(claimed * (1 - claimed)))
        need = int(np.ceil((num / (claimed - ordinary)) ** 2))
        rows.append((claimed, need))
        print(f"    claimed on {claimed:.0%} of pre-quake days: {need:>4} earthquakes")
    print("    Those are the normal approximation, which is optimistic at counts this")
    print("    small, so each row is checked against the exact binomial test:")
    for claimed, need in rows:
        k = next(j for j in range(need + 2)
                 if binom.sf(j - 1, need, ordinary) <= 0.005)
        power = binom.sf(k - 1, need, claimed)
        exact = next(m for m in range(2, 400)
                     if binom.sf(next(j for j in range(m + 2)
                                      if binom.sf(j - 1, m, ordinary) <= 0.005) - 1,
                                 m, claimed) >= 0.80)
        print(f"      claimed on {claimed:.0%}: at {need} earthquakes the exact test"
              f" rejects at {k} or more and has power {power:.2f}, and {exact}"
              f" earthquakes reach 0.80")
    print("    The review holds 160 earthquakes and 729 reports, of which 14 are time")
    print("    series, and 217 of the 729 came from one earthquake in New Zealand.")
    print(f"    So the record never lacked earthquakes. It lacked the {ordinary:.0%}.")
    return rows


# --- reliability: what the audit costs once the raters are not even ---------
#
# The audit is sized from Cohen's kappa against a chance agreement of one third,
# which is a property of the raters, not of the scale. Expected agreement is the
# sum over levels of the two raters' marginal proportions multiplied together,
# and it reaches one third only when both spread their marks evenly. These
# marginals are illustrative: no audit of this kind has been run, so there are
# none to take from one.

KAPPA_FLOOR = 0.40
KAPPA_ALPHA = 0.005
KAPPA_POWER = 0.80
MARGINALS = [
    ("even across the three levels", (1 / 3, 1 / 3, 1 / 3)),
    ("mildly uneven, 50/30/20", (0.50, 0.30, 0.20)),
    ("uneven, 60/25/15", (0.60, 0.25, 0.15)),
    ("heavily skewed, 80/10/10", (0.80, 0.10, 0.10)),
]


def normal_quantile(p):
    return float(np.sqrt(2) * erfcinv(2 * (1 - p)))


def chance_agreement(p, q=None):
    """Expected agreement for two raters with marginals p and q."""
    q = p if q is None else q
    return float(sum(pi * qi for pi, qi in zip(p, q)))


def kappa_items(p_e, kappa=KAPPA_FLOOR, alpha=KAPPA_ALPHA, power=KAPPA_POWER):
    """Items needed to tell kappa from chance, on the approximation used above."""
    p_1 = p_e + kappa * (1 - p_e)
    num = (normal_quantile(1 - alpha) * np.sqrt(p_e * (1 - p_e))
           + normal_quantile(power) * np.sqrt(p_1 * (1 - p_1)))
    return int(np.ceil((num / (p_1 - p_e)) ** 2))


def kappa_marginals_block():
    rows = []
    print(f"reliability: items to clear kappa = {KAPPA_FLOOR:.2f} at one-sided "
          f"alpha = {KAPPA_ALPHA:.3f} and {round(KAPPA_POWER * 100)} % power")
    print(f"  {'both raters mark':<32s}{'chance agreement':<20s}items")
    for label, p in MARGINALS:
        p_e = chance_agreement(p)
        n = kappa_items(p_e)
        rows.append((label, p_e, n))
        print(f"  {label:<32s}{p_e:<20.3f}{n}")
    base, worst = rows[0][2], rows[-1][2]
    print(f"  the even case is the {base} the section states; the skewed case needs "
          f"{worst}, {worst / base:.1f} times as many")
    print("  the three-level scale fixes none of this: the raters' marginals do")


def main(quick=False):
    assert all(len(v) == len(INDICATORS) for v in SYSTEMS.values())
    counting_block()
    cross_species_block()
    kappa_marginals_block()
    sc = theory_scores()
    ths = list(THEORIES)
    short = [t.split(" (")[0] for t in ths]
    print("per-theory scores (0 to 1), never pooled:")
    for s, d in sc.items():
        print(f"  {s:34s}: " + ", ".join(f"{sh} {d[t]:.2f}" for sh, t in zip(short, ths)))
    M = np.array([[sc[s][t] for t in ths] for s in SYSTEMS])
    fig, ax = plt.subplots(figsize=(8, 4))
    im = ax.imshow(M, cmap="viridis", vmin=0, vmax=1)
    ax.set_xticks(range(len(ths))); ax.set_xticklabels(short, rotation=35, ha="right", fontsize=7)
    ax.set_yticks(range(len(SYSTEMS))); ax.set_yticklabels(list(SYSTEMS), fontsize=7)
    fig.colorbar(im, ax=ax, label="share of the theory's indicators present")
    ax.set_title("Indicator scores per theory (illustrative values)")
    fig.tight_layout()
    savefig(fig, __file__)
    print()
    with_base = leftovers_block()
    rows = earthquake_baseline_block()
    print()
    print(f"[figure] {with_base} of {len(LEFTOVERS)} animal anomalies have a measured baseline rate,")
    print("         and 21 monitored earthquakes would settle the pre-quake claim by the exact test")


if __name__ == "__main__":
    main(quick=quick_flag())
