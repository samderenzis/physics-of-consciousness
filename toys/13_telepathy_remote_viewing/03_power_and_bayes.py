"""Level 3 - how much data a 32 % versus 25 % effect needs, and what the data say.
Status: [Established] (labels as in the README's label table).

Four-choice ganzfeld trials have a 25 % chance hit rate. Meta-analyses
report about 32 % (e.g. Storm, Tressoldi & Di Risio 2010). The toy computes:
  * trials needed for 80 % and 95 % power at one-sided alpha = 0.005;
  * the Bayes factor BF10 for k hits in n trials with a uniform prior on
    the hit rate over [0.25, 1] (H1) versus exactly 0.25 (H0);
  * BF01 for the Transparent Psi Project's 37,836 two-choice trials at
    49.89 % (Kekecs et al. 2023), using a uniform prior on [0.5, 1].
Large real datasets settle questions that small ones cannot.

DERIVED HERE (what the best-known ganzfeld null excludes):
  Milton & Wiseman (1999) analysed 30 studies, 1,198 trials, and reported
  Stouffer z = 0.70 (p = .24, one-tailed) with a mean effect size of 0.013.
  They gave no confidence interval and no power calculation, so the paper
  says what was not found and not what is ruled out. Both are computable:
  * the two figures imply slightly different hit rates, 25.88 % from the
    Stouffer z and 25.56 % from the mean effect size, 0.31 points apart;
  * the one-sided 95 % upper bound on the true rate is 27.93 %, so any
    rate above about 28 % is excluded;
  * against the 32 % the positive meta-analyses report, 1,198 trials carry
    99.99 % power, so this null does refute the claimed effect;
  * but the smallest rate it could catch with 80 % power is 28.15 %, three
    points above chance, and reaching 80 % power against 28 % needs 1,321
    trials. A real effect of three points or less would have been missed;
  * the hits themselves, 327 of the 1,198 (Utts, reported in Tressoldi & Storm
    2024), give 27.30 % and not 25.88 %, because a Stouffer z counts a small
    study as heavily as a large one. Counted that way the result is just above
    chance (exact p = 0.037) and the upper bound rises to 29.49 %. The 32 % is
    refuted on either reading; a rate between 25 and 29 % is not.
"""
import os
import sys
from math import lgamma

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def log_binom_pmf(k, n, p):
    return lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1) + k * np.log(p) + (n - k) * np.log(1 - p)


def bf10(k, n, p0, grid=4000):
    ps = np.linspace(p0, 1 - 1e-9, grid)[1:]
    logl = np.array([log_binom_pmf(k, n, p) for p in ps])
    m = logl.max()
    marg = m + np.log(np.mean(np.exp(logl - m)))
    return np.exp(marg - log_binom_pmf(k, n, p0))


def z_for_alpha(alpha):
    """One-sided normal critical value, by bisection on erf so no scipy is needed."""
    from math import erf

    lo, hi = 0.0, 10.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if 0.5 * (1 - erf(mid / np.sqrt(2))) > alpha:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def power(n, p1, p0=0.25, alpha=0.005):
    """Power of a one-sided test of p0 against a true rate p1, normal approximation.

    Before this round alpha was accepted and ignored: the critical value was
    fixed at 2.5758, the value for alpha = 0.005, so every call reported the
    power of a 0.005 test whatever alpha said. It now follows alpha, and the
    default reproduces the earlier numbers exactly.
    """
    z_a = z_for_alpha(alpha)
    se0 = np.sqrt(p0 * (1 - p0) / n)
    crit = p0 + z_a * se0
    se1 = np.sqrt(p1 * (1 - p1) / n)
    from math import erf
    return 0.5 * (1 - erf((crit - p1) / (se1 * np.sqrt(2))))


Z_POWER = {0.8: 0.841621, 0.95: 1.644854}

# Milton & Wiseman (1999), as published.
MW_STUDIES = 30
MW_TRIALS = 1198
MW_STOUFFER_Z = 0.70
MW_HITS = 327            # the count behind the paper, given by Tressoldi & Storm (2024)
MW_MEAN_ES = 0.013
CHANCE_4 = 0.25
CLAIMED_RATE = 0.32


def closed_form(p1, p0, z_a, z_b):
    """The one-sample proportion formula, as the standard texts write it.

    Section 32's toy 5 uses this same form, so the two sections must agree.
    """
    num = z_a * np.sqrt(p0 * (1 - p0)) + z_b * np.sqrt(p1 * (1 - p1))
    return num ** 2 / (p1 - p0) ** 2


def rate_bound(z_obs, n, p0=CHANCE_4, z_crit=Z_POWER[0.95]):
    """Observed rate and a one-sided upper bound on the true rate, from a z score."""
    se0 = np.sqrt(p0 * (1 - p0) / n)
    return p0 + z_obs * se0, p0 + (z_obs + z_crit) * se0


def binom_cdf(k, n, p):
    """P(X <= k) for a binomial count."""
    return float(sum(np.exp(log_binom_pmf(i, n, p)) for i in range(k + 1)))


def count_bound(hits=None, n=None, p0=CHANCE_4):
    """Hit rate, exact one-tailed p against chance and exact 95 % upper bound, from the count."""
    hits = MW_HITS if hits is None else hits
    n = MW_TRIALS if n is None else n
    lo, hi = hits / n, 0.6
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if binom_cdf(hits, n, mid) > 0.05:
            lo = mid
        else:
            hi = mid
    return hits / n, 1.0 - binom_cdf(hits - 1, n, p0), 0.5 * (lo + hi)


def smallest_detectable(n, p0=CHANCE_4, alpha=0.05, target=0.8):
    """The smallest true rate this many trials would catch with the given power."""
    lo, hi = p0, 0.5
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if power(n, mid, p0=p0, alpha=alpha) < target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def trials_for(p1, p0=CHANCE_4, alpha=0.05, target=0.8):
    """Trials needed to reach the given power against a true rate p1."""
    n = 1
    while power(n, p1, p0=p0, alpha=alpha) < target:
        n += 1
    return n


def ganzfeld_null_block():
    """Price the Milton & Wiseman null: what it excludes, and what it cannot see."""
    print()
    print(f"The 1999 ganzfeld null priced ({MW_STUDIES} studies, {MW_TRIALS:,} trials, "
          f"chance {CHANCE_4 * 100:.0f} %)")
    z_from_es = MW_MEAN_ES * np.sqrt(MW_TRIALS)
    for z, lab in ((MW_STOUFFER_Z, f"Stouffer z = {MW_STOUFFER_Z}"),
                   (z_from_es, f"mean ES {MW_MEAN_ES} x sqrt(N) = {z_from_es:.3f}")):
        obs, up = rate_bound(z, MW_TRIALS)
        print(f"  {lab:34s} -> observed {obs * 100:.2f} %, upper bound {up * 100:.2f} %")
    obs_z, up_z = rate_bound(MW_STOUFFER_Z, MW_TRIALS)
    obs_e, _ = rate_bound(z_from_es, MW_TRIALS)
    print(f"  the paper's two figures disagree by {abs(obs_z - obs_e) * 100:.2f} points")
    pw = power(MW_TRIALS, CLAIMED_RATE, alpha=0.05)
    print(f"  power against the claimed {CLAIMED_RATE * 100:.0f} %: {pw * 100:.3f} %, "
          f"so the null does refute it")
    sd = smallest_detectable(MW_TRIALS)
    print(f"  smallest rate it could catch at 80 % power: {sd * 100:.2f} %, "
          f"{(sd - CHANCE_4) * 100:.2f} points above chance")
    need = trials_for(0.28)
    print(f"  trials for 80 % power against 28 %: {need:,}, "
          f"{need / MW_TRIALS:.2f} times this database")
    # The section states the gap between those two rates and subtracted them in the
    # prose, which put the one figure the sentence turns on outside any toy.
    band = sd - up_z
    print(f"  so between what it excludes ({up_z * 100:.2f} %) and what it could")
    print(f"  reliably have seen ({sd * 100:.2f} %) lies a band of {band * 100:.2f}"
          f" points,")
    print("  and any true rate inside that band is one this database can neither rule")
    print("  out nor be trusted to have found: the null is silent exactly there.")
    assert 0.0 < band < 0.01, "the band must be a fraction of a point wide"
    rate, tail, up_n = count_bound()
    print(f"  but the count itself, {MW_HITS} hits, is {rate * 100:.2f} %, with an exact p of"
          f" {tail:.3f} against chance")
    print(f"  and an exact 95 % upper bound of {up_n * 100:.2f} %. The z of {MW_STOUFFER_Z} gives every study")
    print("  the same weight whatever its size. The 32 % is out on either reading, and a rate")
    print("  between 25 and 29 % is not.")
    return up_z, sd, need, band


def main(quick=False):
    ns = np.arange(50, 3000, 1)
    pw = np.array([power(n, 0.32) for n in ns])
    for target in (0.8, 0.95):
        n_found = ns[np.argmax(pw >= target)]
        n_closed = closed_form(0.32, 0.25, 2.5758, Z_POWER[target])
        print(f"trials for {int(target*100)}% power (32% vs 25%, alpha 0.005): {n_found}"
              f" (closed form {n_closed:.0f})")
        assert abs(n_found - n_closed) <= 1.0, "the search and the closed form must agree"
    for n in [100, 500, 2000]:
        k = int(round(0.32 * n))
        print(f"{k}/{n} hits (32%): BF10 = {bf10(k, n, 0.25):.3g}")
    n_tp, k_tp = 37836, int(round(0.4989 * 37836))
    print(f"Transparent Psi: {k_tp}/{n_tp} = 49.89%: BF01 = {1 / bf10(k_tp, n_tp, 0.5):.3g} in favour of chance")
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.6, 4))
    ax.plot(ns, pw)
    ax.axhline(0.8, color="k", ls=":")
    ax.axvline(MW_TRIALS, color="tab:red", ls="--", lw=0.9,
               label=f"the 1999 null: {MW_TRIALS:,} trials")
    ax.set(xlabel="number of trials", ylabel="power", title="How much data it needs")
    ax.legend(fontsize=8)

    # what the data say: evidence accumulating if the 32 % rate were real
    bf_ns = np.unique(np.logspace(np.log10(50), np.log10(3000),
                                  12 if quick else 30).astype(int))
    bfs = [bf10(int(round(0.32 * n)), int(n), 0.25) for n in bf_ns]
    bx.loglog(bf_ns, bfs, "o-", color="tab:blue", ms=4, label="a sustained 32 % rate")
    bx.axhline(1, color="0.5", ls=":", lw=0.9)
    bx.text(bf_ns[-1], 1.6, "no evidence either way", fontsize=7, color="0.4", ha="right")
    bf01_tp = 1 / bf10(k_tp, n_tp, 0.5)
    bx.axhline(1 / bf01_tp, color="tab:red", ls="--", lw=1.1,
               label=f"Transparent Psi, {n_tp:,} trials:\nBF01 = {bf01_tp:.3g} for chance")
    bx.set(xlabel="number of trials", ylabel="Bayes factor BF10 (for an effect)",
           title="What the data say")
    bx.legend(fontsize=7, loc="upper left")
    savefig(fig, __file__)
    _bound, _smallest, _need, band = ganzfeld_null_block()
    print(f"[figure] the null is silent across a band of {band * 100:.2f} points")


if __name__ == "__main__":
    main(quick=quick_flag())
