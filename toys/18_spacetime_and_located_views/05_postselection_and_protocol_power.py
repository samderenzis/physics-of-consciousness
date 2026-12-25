"""Level 5 - what a later choice can and cannot do, and how big a fair test must be.
Status: [Established] (labels as in the README's label table).

Three parts, all ESTABLISHED statistics or quantum mechanics, applied to
mechanisms M5 and M6 of section 18 and to the blind protocol it proposes.

(a) Two-state vector / weak values (Aharonov, Albert & Vaidman 1988).
    Weak value of A between a pre-selected |psi> and a post-selected |phi>:
        A_w = <phi|A|psi> / <phi|psi>,
    which can lie far outside A's eigenvalues when |phi> is nearly
    orthogonal to |psi>. But averaged over ALL outcomes of any later
    measurement basis {phi_k},
        sum_k |<phi_k|psi>|^2 Re A_w(phi_k) = <psi|A|psi>,
    whichever basis is chosen later: the future choice shapes only the
    post-selected subsets, never the unconditioned record (no signalling).
    The same arithmetic makes keeping only the later "successes" look
    like knowledge of the future.

(b) Vague statements and how they are judged (Forer 1949; Marks &
    Kammann 1978). Random targets carry features with different base
    rates. A reading made of common features "matches" most targets when
    each target is judged alone, but ranking it blind against decoys puts
    it at chance.

(c) Exact binomial power for a four-choice blind ranking (chance 1/4):
    the fewest sessions n with one-sided alpha = 0.01 and power 0.8.

(e) DERIVED HERE: what the blind mediumship null of 2005 could have caught.
    O'Keeffe & Wiseman (2005) had five mediums give five one-hour readings
    each, one per sitter, so 25 readings, and the sitters then rated the
    statements blind. The measure is whether a reading's own sitter rates
    it above the other four, so chance is one in five. Two secondary
    summaries of the paper (the British Psychological Society's research
    digest and a paper database) report that the intended sitter came top
    for 1 of the 25 readings; the paper itself is paywalled, so that count
    is second hand and open check 34 records it. The design itself is
    published and is what this part prices.

(d) Power of the arm contrasts (M1: target reference versus code only; M5:
    feedback versus none). The two arms are randomised independently, so a
    design of 20 sessions has 10 per arm level and 40 has 20. Each contrast
    is a one-sided Fisher exact test at alpha 0.05, with the favoured level at
    the hit rate shown and the other level at chance.
"""
import os
import sys
from math import comb

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, rng  # noqa: E402

# O'Keeffe & Wiseman (2005), design as published; the hit count is second hand.
MEDIUM_MEDIUMS = 5
MEDIUM_ALTERNATIVES = 5          # sitters rating each reading, so chance is one in five
MEDIUM_READINGS = 25
MEDIUM_REPORTED_HITS = 1
GANZFELD_TRIALS = 1198           # Milton & Wiseman (1999), for the size comparison


def weak_values():
    A = np.array([[1, 0], [0, -1]], complex)                       # sigma_z, eigenvalues +-1
    th = np.radians(80)
    psi = np.array([np.cos(th / 2), np.sin(th / 2)], complex)
    print(f"(a) pre-selected state: <sigma_z> = {np.real(psi.conj() @ A @ psi):+.4f}")
    for later in (0.0, 45.0, 120.0, 160.0):
        a = np.radians(later)
        b0 = np.array([np.cos(a / 2), np.sin(a / 2)], complex)
        b1 = np.array([-np.sin(a / 2), np.cos(a / 2)], complex)
        tot, parts = 0.0, []
        for phi in (b0, b1):
            p = abs(phi.conj() @ psi) ** 2
            Aw = (phi.conj() @ A @ psi) / (phi.conj() @ psi)
            tot += p * Aw.real
            parts.append(f"P={p:.3f}, A_w={Aw.real:+7.3f}")
        print(f"    later basis at {later:5.1f} deg: {parts[0]}; {parts[1]}; average {tot:+.4f}")
    # an extreme post-selection
    phi = np.array([np.cos(np.radians(-95) / 2), np.sin(np.radians(-95) / 2)], complex)
    Aw = (phi.conj() @ A @ psi) / (phi.conj() @ psi)
    print(f"    nearly orthogonal post-selection: P = {abs(phi.conj() @ psi) ** 2:.4f}, A_w = {Aw.real:+.1f} (outside +-1)")


def selective_keeping(g, n_people=2000, n_trials=20):
    hits = g.binomial(n_trials, 0.25, size=n_people)
    p_vals = np.array([sum(comb(n_trials, k) * 0.25 ** k * 0.75 ** (n_trials - k) for k in range(h, n_trials + 1))
                       for h in hits])
    kept = hits[p_vals < 0.05]
    print(f"    {n_people} people with no ability, {n_trials} four-choice trials each: overall hit rate {hits.mean() / n_trials:.3f}")
    print(f"    keep only those with p < 0.05 afterwards: {kept.size} people, their hit rate {kept.mean() / n_trials:.3f}")
    return hits / n_trials, kept / n_trials


def barnum(g, n_targets=4000, n_feat=40):
    base = np.sort(g.uniform(0.02, 0.9, n_feat))[::-1]            # feature base rates, common first
    targets = g.random((n_targets, n_feat)) < base
    vague = np.arange(8)                                            # a reading built from the 8 commonest features
    specific = np.arange(n_feat - 8, n_feat)                        # 8 rare, specific features
    out = {}
    for name, idx in (("vague", vague), ("specific", specific)):
        frac = targets[:, idx].mean(axis=1)
        alone = (frac >= 0.5).mean()                                 # judged alone: "at least half the statements fit"
        scores = targets[:, idx].sum(axis=1)
        sets = scores[: (n_targets // 4) * 4].reshape(-1, 4)         # target = column 0, three decoys
        first = (sets[:, 0] > sets[:, 1:].max(axis=1)) + 0.25 * 0     # strict win
        ties = (sets[:, 0] == sets.max(axis=1)) & ~first.astype(bool)
        n_tied = (sets == sets.max(axis=1, keepdims=True)).sum(axis=1)
        rank1 = first + ties / n_tied                                # ties split fairly
        out[name] = (alone, rank1.mean())
        print(f"(b) {name:8s} reading (8 statements): judged alone 'fits' {alone:.1%} of random targets; "
              f"ranked blind against 3 decoys, first place {rank1.mean():.1%}")
    return out


def power_table():
    print("(c) sessions needed for a four-choice blind ranking, one-sided alpha 0.01, power 0.80:")
    res = []
    for p1 in (0.30, 0.33, 0.35, 0.40, 0.50, 0.75, 0.90):
        for n in range(5, 3000):
            tail0 = np.cumsum([comb(n, k) * 0.25 ** k * 0.75 ** (n - k) for k in range(n, -1, -1)])[::-1]
            crit = next(k for k in range(n + 1) if tail0[k] <= 0.01)
            pw = sum(comb(n, k) * p1 ** k * (1 - p1) ** (n - k) for k in range(crit, n + 1))
            if pw >= 0.8:
                break
        res.append((p1, n, crit))
        print(f"    true hit rate {p1:.2f}: n = {n:4d} sessions, significant at >= {crit} hits ({crit / n:.1%})")
    return res


def fisher_one_sided(a, n1, b, n2):
    """P(at least a hits in group 1 | a + b hits in all), hypergeometric."""
    k, n = a + b, n1 + n2
    return sum(comb(n1, x) * comb(n2, k - x) for x in range(a, min(n1, k) + 1)) / comb(n, k)


def contrast_power(p1, p0, n, alpha=0.05):
    reject = [[fisher_one_sided(a, n, b, n) <= alpha for b in range(n + 1)] for a in range(n + 1)]
    pa = [comb(n, a) * p1 ** a * (1 - p1) ** (n - a) for a in range(n + 1)]
    pb = [comb(n, b) * p0 ** b * (1 - p0) ** (n - b) for b in range(n + 1)]
    return sum(pa[a] * pb[b] for a in range(n + 1) for b in range(n + 1) if reject[a][b])


def arm_power_table():
    print("(d) power of one arm contrast (M1 or M5), one-sided Fisher exact test, alpha 0.05;")
    print("    favoured arm level at the hit rate shown, the other at chance 0.25:")
    for p1 in (0.90, 0.75, 0.50):
        row = ", ".join(f"{n} per level ({2 * n} sessions) {contrast_power(p1, 0.25, n):.2f}" for n in (10, 20))
        need = next(n for n in range(4, 400) if contrast_power(p1, 0.25, n) >= 0.8)
        print(f"    {p1:.2f} vs 0.25: power {row}; 80 % power needs {need} per level")


def tail_ge(k, n, p):
    return sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))


def tail_le(k, n, p):
    return sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(0, k + 1))


def critical_count(n, p0, alpha=0.05):
    """Fewest hits that would be significant, or None if no count would be."""
    ks = [k for k in range(n + 1) if tail_ge(k, n, p0) <= alpha]
    return min(ks) if ks else None


def rate_at_power(n, p0, alpha=0.05, target=0.8):
    crit = critical_count(n, p0, alpha)
    lo, hi = p0, 1.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if tail_ge(crit, n, mid) < target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def readings_for(p1, p0, alpha=0.05, target=0.8):
    n = 1
    while True:
        crit = critical_count(n, p0, alpha)
        if crit is not None and tail_ge(crit, n, p1) >= target:
            return n
        n += 1


def cp_upper(k, n, alpha=0.05):
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if tail_le(k, n, mid) > alpha:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def mediumship_null_block():
    n, p0, hits = MEDIUM_READINGS, 1.0 / MEDIUM_ALTERNATIVES, MEDIUM_REPORTED_HITS
    crit = critical_count(n, p0)
    p80 = rate_at_power(n, p0)
    print("(e) what the 2005 blind mediumship null could have caught:")
    print(f"    design: {MEDIUM_MEDIUMS} mediums x {MEDIUM_ALTERNATIVES} sitters = {n} readings, "
          f"chance 1 in {MEDIUM_ALTERNATIVES} = {p0:.0%}, so {n * p0:.0f} hits expected")
    print(f"    nothing below {crit} of {n} hits ({crit / n:.1%}, {(crit / n) / p0:.2f}x chance) "
          f"would have been significant at one-sided alpha 0.05")
    for p1 in (0.32, crit / n, p80):
        print(f"      power against a true rate of {p1:.1%}: {tail_ge(crit, n, p1):.1%}")
    print(f"    smallest rate it could catch at 80 % power: {p80:.2%}, {p80 / p0:.2f}x chance")
    for p1 in (0.32, 0.28):
        need = readings_for(p1, p0)
        print(f"    80 % power against {p1:.0%} needs {need} readings, {need / n:.1f}x this study")
    up = cp_upper(hits, n)
    print(f"    the reported outcome, {hits} of {n} = {hits / n:.1%}, bounds the true rate at "
          f"{up:.2%} one-sided at 95 %, which is below chance")
    print(f"    and the chance of {hits} hit or fewer, if there were no ability at all, is "
          f"{tail_le(hits, n, p0):.4f}, so the result sits "
          f"below chance at p = {tail_le(hits, n, p0):.3f} one-tailed, not at it")
    print(f"    the field's two most-cited nulls differ in size by {GANZFELD_TRIALS / n:.0f}x "
          f"({GANZFELD_TRIALS} ganzfeld trials against {n} readings)")
    return crit, p80, up


def main(quick=False):
    g = rng(18)
    weak_values()
    all_rate, kept_rate = selective_keeping(g, n_people=500 if quick else 2000)
    barnum(g)
    res = power_table()
    arm_power_table()
    mediumship_null_block()
    fig, ax = plt.subplots(1, 3, figsize=(16, 4))
    ax[0].hist(all_rate, bins=np.arange(0, 0.8, 0.05), alpha=0.6, label="everyone")
    ax[0].hist(kept_rate, bins=np.arange(0, 0.8, 0.05), alpha=0.8, label="kept afterwards (p < 0.05)")
    ax[0].axvline(0.25, color="k", ls=":")
    ax[0].set(xlabel="hit rate", ylabel="people", title="No ability, chosen afterwards")
    ax[0].legend()
    ax[1].plot([r[0] for r in res], [r[1] for r in res], "o-")
    ax[1].set(yscale="log", xlabel="true hit rate (chance 0.25)", ylabel="sessions needed",
              title="Blind four-choice test: alpha 0.01, power 0.8")
    p0 = 1.0 / MEDIUM_ALTERNATIVES
    rates = np.linspace(p0, 0.75, 60)
    for n_read, style in ((MEDIUM_READINGS, "-"), (85, "--"), (177, ":")):
        crit = critical_count(n_read, p0)
        ax[2].plot(100 * rates, [100 * tail_ge(crit, n_read, r) for r in rates], style,
                   label=f"{n_read} readings")
    ax[2].axhline(80, color="k", ls=":", lw=0.8)
    ax[2].axvline(100 * rate_at_power(MEDIUM_READINGS, p0), color="r", ls="--", lw=0.8,
                  label="what 25 readings could catch")
    ax[2].set(xlabel="true hit rate, % (chance 20 %)", ylabel="power, %",
              title="Blind mediumship test, five alternatives")
    ax[2].legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
