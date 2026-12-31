"""Level 5 - What it would take to check one piece of conveyed information.

Status: [Speculative] for the claim; [Derived here] for the sample sizes. The
only thing that would settle whether anything is conveyed is content the person
could not have known, recorded before anyone checked. This toy prices that
study, and the price is lower than one would guess.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402

ALPHA, POWER = 0.005, 0.80
FLOOR = 0.001                   # the rate a blind scorer would hit by luck
ARRESTS_PER_HOSPITAL = 100      # cardiac arrests a year at a large hospital
SURVIVE_TO_INTERVIEW = 0.15
NDE_RATE = 0.17                 # of survivors, the middle of the reported range
NETWORK = 25                    # hospitals in a study like AWARE-II

# What the two studies that really tried got: arrests, people interviewed in full, and
# experiencers among them (Parnia et al. 2014, 9 % of 101; Parnia et al. 2023, 6 of 28).
REAL_STUDIES = (
    ("AWARE", 2060, 101, 9),
    ("AWARE II", 567, 28, 6),
)


def z_for(tail):
    """Normal deviate for a one-sided tail, by bisection on erfc."""
    import math
    lo, hi = 0.0, 10.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if 0.5 * math.erfc(mid / math.sqrt(2.0)) > tail:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def binom_tail(k, n, p):
    """P(X >= k) for X ~ Binomial(n, p), from the exact pmf recurrence.

    The lower tail is the short one here (k is 2 to 4), so it is the one summed.
    """
    if k <= 0:
        return 1.0
    pmf = (1.0 - p) ** n
    lower = 0.0
    for i in range(min(k, n + 1)):
        lower += pmf
        pmf *= (n - i) / (i + 1.0) * p / (1.0 - p)
    return max(0.0, 1.0 - lower)


def critical_count(n, p0=FLOOR, alpha=ALPHA):
    """Fewest hits whose chance under the floor alone is at or under alpha."""
    k = 1
    while k <= n and binom_tail(k, n, p0) > alpha:
        k += 1
    return k


def n_for(p1, p0=FLOOR, alpha=ALPHA, power=POWER):
    """Experiencers needed to beat a fixed floor, by the exact binomial test.

    The floor is a known rate, not a second sampled arm, so this is a one-sample
    test and the two-proportion formula does not apply. Nor does the one-sample
    normal approximation: at p0 = 0.001 it returns 12 for p1 = 0.10, where the
    exact test has 34 per cent power, because a handful of hits is not normal.
    So the rejection count and the power are both computed exactly.
    """
    for n in range(2, 20000):
        k = critical_count(n, p0, alpha)
        if k <= n and binom_tail(k, n, p1) >= power:
            return n
    raise ValueError("no sample size reaches that power below 20,000")


def protocol_block():
    """What the protocol is."""
    print("The protocol")
    print()
    steps = (
        "a target fact is placed where nobody present at the resuscitation knows it",
        "it is changed at random intervals, and logged with a timestamp",
        "any survivor who reports being told something is interviewed before "
        "anyone compares the report with the target",
        "the words are recorded separately from the interpretation, and the "
        "interview asks whether the message came in words at all",
        "scoring is by people blind to the target and to the condition",
    )
    for i, step in enumerate(steps, 1):
        print(f"  {i}. {step}")
    print()
    print("  This is the AWARE design with one change: the target is a fact to be")
    print("  told rather than an image to be seen. The change matters, because a")
    print("  visual target tests whether the person perceived the room and a told")
    print("  fact tests whether anything was conveyed, which is the claim here.")
    return len(steps)


def sizing_block():
    """What it would cost."""
    print()
    print("What it would cost")
    print()
    per_hospital = ARRESTS_PER_HOSPITAL * SURVIVE_TO_INTERVIEW * NDE_RATE
    print(f"  a large hospital sees about {ARRESTS_PER_HOSPITAL} arrests a year,")
    print(f"  of which about {SURVIVE_TO_INTERVIEW:.0%} survive to interview,")
    print(f"  of whom about {NDE_RATE:.0%} report an experience,")
    print(f"  so about {per_hospital:.1f} experiencers a hospital a year")
    print()
    rows = []
    for p1, label in ((0.10, "one in ten experiencers reports the fact"),
                      (0.05, "one in twenty"),
                      (0.02, "one in fifty"),
                      (0.01, "one in a hundred")):
        n = n_for(p1)
        years = n / per_hospital / NETWORK
        rows.append((p1, n, years))
        print(f"  {label:38s} {n:6d} experiencers"
              f"   {years:5.1f} years across {NETWORK} hospitals")
    print()
    best = rows[0]
    print(f"  The headline is the first row: {best[1]} experiencers, which is"
          f" {best[2]:.1f} years")
    print(f"  across a {NETWORK}-hospital network, on those textbook rates.")
    print()
    print("  What the studies that really tried got:")
    for name, arrests, talked, found in REAL_STUDIES:
        need = best[1] * arrests / found
        print(f"    {name:9s} {arrests:5d} arrests, {talked:3d} interviewed,"
              f" {found} experiencers: {100.0 * found / arrests:.2f} per 100 arrests"
              f" against {per_hospital:.2f} assumed")
        print(f"              at that yield {best[1]} experiencers takes"
              f" {need:,.0f} arrests, {need / ARRESTS_PER_HOSPITAL / NETWORK:.1f}"
              " years of every arrest in the network")
    print("  So the sample size is a large part of the cost after all. The other")
    print("  part is that nobody has placed a target fact.")
    return per_hospital, rows


def what_would_count_block(rows):
    """What each outcome would mean."""
    print()
    print("What each outcome would mean")
    print()
    outcomes = (
        ("a hit rate above the floor, blind-scored",
         "the first evidence in this field that anything is conveyed, and the "
         "only result that would move the interface table's quantum-gap row"),
        ("a hit rate at the floor, with reports of being told things",
         "the messages are generated rather than received, which is what the "
         "ordinary account predicts and what illusionism predicts too"),
        ("no reports of being told anything at all",
         "the feature is rarer than the literature suggests, and the composite "
         "built from pooled accounts was overcounting it"),
    )
    for outcome, meaning in outcomes:
        print(f"  {outcome}")
        print(f"    {meaning}")
    print()
    cheapest = min(rows, key=lambda r: r[1])
    print(f"  The second outcome is the likely one and is worth having. A measured")
    print(f"  null at {cheapest[1]} experiencers would bound the rate below"
          f" {cheapest[0]:.0%},")
    print("  which no published work does, and the field has no such bound now.")
    return len(outcomes)


def main(quick=False):
    print(toy_title(__file__))
    print()
    steps = protocol_block()
    per_hospital, rows = sizing_block()
    outcomes = what_would_count_block(rows)

    rates = np.logspace(np.log10(0.005), np.log10(0.3), 200 if not quick else 40)
    needed = np.array([n_for(float(p)) for p in rates])
    years = needed / per_hospital / NETWORK

    fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.4, 4.2))
    ax.loglog(rates * 100, needed, lw=2)
    for p, n, _ in rows:
        ax.scatter([p * 100], [n], s=34, color="0.2", zorder=3)
    ax.set_xlabel("fraction of experiencers who report the fact (per cent)")
    ax.set_ylabel("experiencers needed")
    ax.set_title("How many experiencers the test would need")
    ax.grid(alpha=0.3, which="both")

    bx.loglog(rates * 100, years, lw=2, color="0.35")
    bx.axhline(5.0, ls="--", lw=1.4, color="0.5", label="five years")
    bx.set_xlabel("fraction of experiencers who report the fact (per cent)")
    bx.set_ylabel(f"years across {NETWORK} hospitals")
    bx.set_title("And how long that would take")
    bx.legend(fontsize=8)
    bx.grid(alpha=0.3, which="both")
    savefig(fig, __file__)

    reach = float(rates[np.argmax(years < 5.0)]) if (years < 5.0).any() else 0.0
    print()
    print(f"[figure] {steps} steps, {outcomes} outcomes, and within five years a"
          f" {NETWORK}-hospital network")
    print(f"         could catch a rate as low as {reach * 100:.1f} per cent, which"
          f" nothing published does")
    return steps, per_hospital, rows, outcomes, reach


if __name__ == "__main__":
    main(quick=quick_flag())
