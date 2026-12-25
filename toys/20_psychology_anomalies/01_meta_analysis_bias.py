"""Level 1 - how a literature with no true effect can show one, and then decline.
Status: [Established] (labels as in the README's label table).

ESTABLISHED METASCIENCE (Simmons, Nelson & Simonsohn 2011, "false-positive
psychology"; Open Science Collaboration 2015; Schooler 2011 on the decline
effect). Each simulated study compares a group with chance (a one-sample
test of a standardised score, true effect d = 0). Three practices are
switched on one at a time:
  * flexible analysis: two outcome measures and an optional outlier rule,
    report whichever gives the smallest p;
  * optional stopping: test after every 10 participants, stop at p < 0.05;
  * publication bias: significant studies always published, others with
    probability 0.1.
The published studies are pooled (fixed-effect, inverse variance), with
Egger's regression test for small-study asymmetry. Then a run of large
preregistered replications is added: the pooled effect "declines" toward
zero, which is what a decline effect looks like when the effect was never
there. For scale: Bem (2011) reported d of about 0.22 over nine
experiments; the 2015 meta-analysis of 90 experiments gave g = 0.09.
"""
import os
import sys
from math import comb, erf, sqrt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, rng  # noqa: E402


# The same question asked of a single small study: the reported genetic marker for psychic
# ability (Wahbeh, Radin, Yount, Woodley of Menie, Sarraf & Karpuj 2021, Explore 18(3),
# 264-271). Thirteen cases, ten controls of whom nine passed quality control, whole-exome
# sequencing, and one intronic variant found in 7 of 9 controls and no case.
GENE_CASES = 13
GENE_CONTROLS = 9
GENE_CONTROLS_WITH = 7
EXOME_GENE_THRESHOLD = 0.05 / 20000.0   # the gene-level exome-wide convention
GENOME_VARIANT_THRESHOLD = 5e-8         # the usual genome-wide variant threshold


def fisher_one_sided(a, b, c, d):
    """One-sided Fisher exact p for the 2x2 table [[a, b], [c, d]], margins fixed."""
    n = a + b + c + d
    row1, col1 = a + b, a + c
    total = comb(n, col1)
    out = 0.0
    k = a
    while k <= min(row1, col1):
        out += comb(row1, k) * comb(n - row1, col1 - k) / total
        k += 1
    return out


def smallest_possible_p(cases=GENE_CASES, controls=GENE_CONTROLS):
    """The best p these group sizes allow: one of the two perfectly separated tables."""
    return 1.0 / comb(cases + controls, controls)


def participants_for(threshold):
    """Even participants needed before a perfect split could clear a threshold."""
    n = 4
    while 1.0 / comb(n, n // 2) >= threshold:
        n += 2
    return n


def gene_block():
    """What the reported psychic-ability marker can and cannot establish."""
    print("A single small study, asked the same question")
    print(f"  The design: {GENE_CASES} cases and {GENE_CONTROLS} analysed controls, whole-exome")
    print("  sequencing, two blind analyses. No protein-coding difference was found. One")
    print(f"  intronic variant appeared in {GENE_CONTROLS_WITH} of {GENE_CONTROLS} controls and in"
          f" no case, so the marker")
    print("  is the absence of something common, not the presence of something rare.")

    obs = fisher_one_sided(GENE_CONTROLS_WITH, GENE_CONTROLS - GENE_CONTROLS_WITH,
                           0, GENE_CASES)
    best = smallest_possible_p()
    print(f"\n  observed table, one-sided Fisher exact p        {obs:.3g}")
    print(f"  the most extreme table these sizes allow        {best:.3g}"
          f"  (1 in {comb(GENE_CASES + GENE_CONTROLS, GENE_CONTROLS):,d})")
    print(f"  gene-level exome-wide threshold                 {EXOME_GENE_THRESHOLD:.3g}")
    print(f"  genome-wide variant threshold                   {GENOME_VARIANT_THRESHOLD:.3g}")
    print(f"\n  The observed result is {obs / EXOME_GENE_THRESHOLD:.0f} times short of even the"
          f" looser threshold.")
    print(f"  A perfect split would clear that one, but miss the variant threshold by")
    print(f"  {best / GENOME_VARIANT_THRESHOLD:.0f} times. So at the level the finding was"
          f" actually made, a variant in")
    print("  one intron, this design could not have established it however the data fell.")
    assert obs > EXOME_GENE_THRESHOLD, "the observed table must miss the looser threshold"
    assert best > GENOME_VARIANT_THRESHOLD, "even perfect separation must miss the variant one"

    for name, thr in (("gene-level exome", EXOME_GENE_THRESHOLD),
                      ("genome-wide variant", GENOME_VARIANT_THRESHOLD)):
        print(f"  a perfect split first clears the {name:20s} threshold at"
              f" {participants_for(thr):3d} participants")
    print("  The authors' own most conservative reading is random population sampling, and")
    print("  the arithmetic agrees with them. The pooling below is the same lesson at scale.")
    return obs, best


def p_one_sided(z):
    return 0.5 * (1 - erf(z / sqrt(2)))


def one_study(g, n, flexible, stopping):
    """Returns (d, se, p) reported by one study under a null effect."""
    def test(x):
        d = x.mean() / x.std(ddof=1)
        se = 1 / np.sqrt(len(x))
        return d, se, p_one_sided(d / se)
    nmax = n
    if stopping:
        x = g.normal(size=(nmax, 2))
        for k in range(10, nmax + 1, 10):
            r = test(x[:k, 0])
            if r[2] < 0.05:
                return r
        return test(x[:, 0])
    x = g.normal(size=(n, 2))
    opts = [test(x[:, 0])]
    if flexible:
        opts.append(test(x[:, 1]))
        opts.append(test((x[:, 0] + x[:, 1]) / np.sqrt(2)))
        for col in (0, 1):
            keep = np.abs(x[:, col] - x[:, col].mean()) < 2 * x[:, col].std()
            opts.append(test(x[keep, col]))
    return min(opts, key=lambda r: r[2])


def literature(g, k, flexible, stopping, pub_bias, n_range=(20, 100)):
    out = []
    while len(out) < k:
        n = int(g.integers(*n_range))
        d, se, p = one_study(g, n, flexible, stopping)
        if not pub_bias or p < 0.05 or g.random() < 0.1:
            out.append((d, se, p))
    return np.array(out)


def pool(studies):
    d, se = studies[:, 0], studies[:, 1]
    w = 1 / se ** 2
    est = np.sum(w * d) / w.sum()
    z = est * np.sqrt(w.sum())
    eg = np.polyfit(1 / se, d / se, 1)[1]                # Egger intercept
    return est, z, eg


def main(quick=False):
    gene_block()
    print()
    g = rng(2011)
    k = 40 if quick else 90
    cases = [("honest, all studies published", False, False, False),
             ("publication bias only", False, False, True),
             ("flexible analysis only", True, False, False),
             ("optional stopping only", False, True, False),
             ("all three together", True, True, True)]
    reps_n = 5 if quick else 20
    print(f"{k} published studies per literature, true effect d = 0; averages over {reps_n} literatures")
    print(f"{'practice':34s} {'pooled d':>9s} {'z':>6s} {'% sig':>6s} {'Egger':>6s} {'z > 3':>6s}")
    lits = {}
    for name, fl, st, pb in cases:
        res = []
        for r in range(reps_n):
            lit = literature(g, k, fl, st, pb)
            res.append(pool(lit) + (np.mean(lit[:, 2] < 0.05),))
        lits[name] = lit
        res = np.array(res)
        m = res.mean(0)
        print(f"{name:34s} {m[0]:9.3f} {m[1]:6.1f} {m[3]:6.0%} {m[2]:6.2f} {np.mean(res[:, 1] > 3):6.0%}")
    biased = lits["all three together"]
    reps = literature(g, 10, False, False, False, n_range=(400, 800))
    traj = [pool(np.vstack([biased, reps[:j]]))[0] for j in range(0, 11)]
    print("decline, for one of these literatures: pooled d as large preregistered replications (n 400 to 800) are added: " +
          ", ".join(f"{t:.3f}" for t in traj[::2]))
    print(f"the replications on their own: pooled d = {pool(reps)[0]:.3f}")
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    for name, lit in lits.items():
        ax[0].scatter(lit[:, 0], 1 / lit[:, 1], s=10, label=name)
    ax[0].axvline(0, color="k", lw=0.8)
    ax[0].set(xlabel="reported effect d", ylabel="precision 1/se", title="Funnel plots, true effect zero")
    ax[0].legend(fontsize=7)
    ax[1].plot(range(11), traj, "o-")
    ax[1].axhline(0, color="k", lw=0.8)
    ax[1].set(xlabel="large replications added", ylabel="pooled d", title="A decline effect from a null")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
