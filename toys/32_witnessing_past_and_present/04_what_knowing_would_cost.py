"""Level 4 - the information budget: addressing a target, and filling a scene.
Status: [Established] for the information measures, [Derived here] for the budget.

Section 22 settled that energy is no obstacle to a mind-to-mind channel: at the
effect size the controlled literature reports, a trial carries hundredths of a
bit, and erasing a bit at body temperature costs 2.967e-21 J. Witnessing is a
larger claim than messaging, so the budget is worth redoing for it. Three
quantities.

Addressing. To name a cell of side s anywhere in the observable universe and a
moment to a precision dt anywhere in its history costs

    bits = 3 log2(2 R / s) + log2(T_universe / dt).

Filling. A scene reported as a sketch and a list of descriptors carries tens of
bits. A scene experienced the way sight delivers one carries of order a million.
The gap between those two is the whole question, because the first is what
experiments score and the second is what "as if witnessing" describes.

Transmitting. For a forced choice among N targets with hit rate h, the
information a trial carries is

    I = log2(N) - H,   H = -[h log2 h + (N-1) q log2 q],  q = (1-h)/(N-1),

which for the ganzfeld's reported hit rate is the 0.0178 bits section 22 uses.
Dividing the scene by the trial gives how long the measured channel would take
to deliver one glimpse.

Checking. The pool a protocol draws its target from supplies most of that
addressing, which gives a prediction: as the pool grows, a fixed-capacity
channel loses lift and a pool-sized selection does not. Two meta-analyses have
tested that relation and disagreed, both using the z score, which carries the
trial count in it. This toy redoes it on the one pair of published hit rates
that differ in pool size inside one protocol, and prices what it would take to
settle. The answer is that the two readings cross at four choices, which is
where almost every study sits, so no reanalysis can do it.

Scoring. The same quantity is cut at the other end too. Five minutes of
description is at most a few thousand bits at the measured rate of report, and
rank-order judging among four targets keeps two of them. The discard is what
makes a result checkable rather than a flaw in it, but it means a rich channel
cannot be both measured and scored strictly with the protocols in use.

Reporting. The gap has two owners, which earlier versions of this toy charged
to one. Human behavioural throughput is about 10 bits a second, so a half-hour
session can deliver about ten thousand bits however rich the experience behind
it, and a remembered cityscape measured the same way comes to the same order.
Nearly two of the eight orders therefore belong to any human report of any
scene and would stand even if witnessing were real. The experiment owes the
other six.

The conclusion is not that the claim is impossible on energy grounds. It is
that addressing is cheap, filling is expensive, and the measured channel is
about six orders of magnitude thinner than anything a person could report. That
is a statement about the gap between the claim and the evidence, not about
physics forbidding it, and the section says so in those terms.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.special import erfc, erfcinv  # noqa: E402
from _common import np, plt, savefig, quick_flag, KB  # noqa: E402

T_BODY = 310.0              # K
KT_LN2 = KB * T_BODY * np.log(2.0)      # joule per bit erased
R_UNIVERSE = 4.40e26        # m, comoving radius of the observable universe
T_UNIVERSE = 13.787e9 * 3.15576e7       # s, age of the universe (Planck 2018)
CELL = 1.0e-3               # m, the side of a cell to be named
DT = 1.0                    # s, the moment to be named
GANZFELD_N = 4              # targets in a forced choice
GANZFELD_H = 0.32           # hit rate the meta-analyses report, against 0.25 chance
TRIAL_SECONDS = 1800.0      # half an hour a trial, generous
BRAIN_WATTS = 20.0

# What a person can get out, which is measured and is not the same as what a scene holds.
# Zheng & Meister (2025) Neuron 113(2) 192-204 put human behavioural throughput at about
# 10 bits/s across eleven tasks, and give a worked example: an artist who flies over a city
# for 45 minutes and then draws it from memory has acquired about 1e4 bits, at about 4 bits/s.
REPORT_RATE = 10.0          # bits/s, behavioural throughput, Zheng & Meister (2025)
CITYSCAPE_BITS = 1.0e4      # bits, their worked example of a whole remembered scene
CITYSCAPE_SECONDS = 2700.0  # s, the 45-minute flight it was acquired in

# what a report of a scene is worth, in bits
REPORTS = [
    ("rank-order judging among 4 targets", np.log2(4.0)),
    ("a 20-item descriptor checklist", 20.0),
    # 200 words spoken or written takes a few minutes, and at the measured 10 bits/s
    # of report that is of order a thousand bits however the words are counted.
    ("a detailed written description, 200 words", 200 * 10.0),
    ("a scene as sight delivers it, conservatively", 1.0e6),
    ("a scene at the retina's output rate, 1 s", 1.0e7),
]


def address_bits(R=R_UNIVERSE, s=CELL, T=T_UNIVERSE, dt=DT):
    """Bits to name a place to within s and a moment to within dt."""
    place = 3.0 * np.log2(2.0 * R / s)
    when = np.log2(T / dt)
    return place, when


def trial_bits(N=GANZFELD_N, h=GANZFELD_H):
    """Information a forced-choice trial carries at hit rate h."""
    q = (1.0 - h) / (N - 1)
    H = -(h * np.log2(h) + (N - 1) * q * np.log2(q))
    return np.log2(N) - H


def hit_rate_at(N, I):
    """The hit rate that makes a forced choice among N targets carry I bits."""
    lo, hi = 1.0 / N, 1.0 - 1e-9
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if trial_bits(N, mid) < I:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


# The two subsets of the dream-ESP meta-analysis that differ in pool size, as
# printed in Storm, Sherwood, Roe, Tressoldi, Rock & Di Risio (2017), section 3.1.
DREAM_K2 = (787, 438)   # trials, hits, two-choice studies
DREAM_K4 = (867, 247)   # trials, hits, four-choice studies
DREAM_Z2, DREAM_Z4 = 3.44, 2.33   # the z scores the paper prints for them


def z_of(hits, n, p0, continuity=True):
    """One-sample z for a hit count against chance p0."""
    sd = np.sqrt(n * p0 * (1.0 - p0))
    gap = abs(hits - n * p0)
    if continuity:
        gap = max(0.0, gap - 0.5)
    return gap / sd


def n_to_separate(p0, p1, za=2.575829, zb=0.841621):
    """Trials needed to tell hit rate p1 from p0, one-sided alpha 0.005, power 0.8."""
    num = za * np.sqrt(p0 * (1 - p0)) + zb * np.sqrt(p1 * (1 - p1))
    return int(np.ceil((num / (p1 - p0)) ** 2))


def published_block():
    """The one published comparison of hit rate across pool sizes."""
    n2, k2 = DREAM_K2
    n4, k4 = DREAM_K4
    h2, h4 = k2 / n2, k4 / n4
    bits2 = trial_bits(2, h2)
    cap = hit_rate_at(4, bits2)
    lift = 0.25 + (h2 - 0.5)
    print("\nThe one published comparison across pool sizes")
    print("  Storm et al. (2017) pooled their dream studies by pool size. Those two")
    print("  subsets are the only published hit rates that differ in pool size inside")
    print("  one protocol, so they are the only existing test of the reading above.")
    print(f"  two-choice studies   {k2:>4} hits in {n2:>4} trials   hit rate {h2:.4f}"
          f"   lift {h2 - 0.5:+.4f}")
    print(f"  four-choice studies  {k4:>4} hits in {n4:>4} trials   hit rate {h4:.4f}"
          f"   lift {h4 - 0.25:+.4f}")
    print(f"  bits a two-choice trial carries at that rate   {bits2:.5f}")
    print("  what each reading then predicts for the four-choice subset")
    print(f"    a fixed capacity predicts hit rate   {cap:.4f}  (lift {cap - 0.25:+.4f})")
    print(f"    a fixed lift predicts hit rate       {lift:.4f}  (lift {lift - 0.25:+.4f})")
    print(f"    what was seen                        {h4:.4f}  (lift {h4 - 0.25:+.4f})")
    se = np.sqrt(0.25 * 0.75 / n4)
    print(f"    standard error of the four-choice rate   {se:.4f}")
    print(f"    the seen rate sits {(h4 - cap) / se:+.2f} standard errors from the first")
    print(f"    and {(h4 - lift) / se:+.2f} from the second, so it excludes neither.")
    assert abs((h4 - cap) / se) < 2.0 and abs((h4 - lift) / se) < 2.0, \
        "neither reading should be excluded by this comparison"

    print("\n  Checking the paper's own z scores against the counts it prints")
    for label, (n, hits), p0, zpub in (("two-choice ", DREAM_K2, 0.5, DREAM_Z2),
                                       ("four-choice", DREAM_K4, 0.25, DREAM_Z4)):
        zc = z_of(hits, n, p0)
        need = n * p0 + zpub * np.sqrt(n * p0 * (1 - p0))
        print(f"    {label}  printed {zpub:.2f}   recomputed {zc:.2f}"
              f"   hits that would give the printed value {need:.1f} against {hits}")
    assert abs(z_of(DREAM_K4[1], DREAM_K4[0], 0.25) - DREAM_Z4) < 0.01, \
        "the four-choice z should reproduce exactly with a continuity correction"


def separation_block():
    """Where the two readings part company, and what that costs in trials."""
    base = trial_bits(GANZFELD_N, GANZFELD_H)
    print("\nWhere the two readings part company")
    print("  Anchored on the ganzfeld's own four-choice rate, so they agree there by")
    print("  construction. The question is how far apart they get as the pool grows.")
    print(f"  {'pool':>5} {'chance':>8} {'capacity':>9} {'lift':>8} {'ratio':>7} {'trials to tell apart':>22}")
    rows = []
    for N in (2, 3, 4, 5, 6, 8, 16, 26, 32, 64):
        hc = hit_rate_at(N, base)
        hl = 1.0 / N + (GANZFELD_H - 1.0 / GANZFELD_N)
        if N == GANZFELD_N:
            cell = "they agree here"
        elif hl > hc:
            cell = f"{n_to_separate(hc, hl):,}"
        else:
            cell = f"{n_to_separate(hl, hc):,}"
        print(f"  {N:>5} {1.0 / N:>8.4f} {hc:>9.4f} {hl:>8.4f} {hl / hc:>7.2f} {cell:>22}")
        rows.append((N, hc, hl))
    print("  The two curves cross at four choices, and every published protocol sits")
    print("  between two and six, where the predicted hit rates differ by no more than")
    print("  four per cent and a test would take tens of thousands of trials. The whole")
    print("  literature therefore sits in the one place where the readings agree. That")
    print("  is not a complaint about the work: the design was never chosen to answer")
    print("  this question.")
    n64 = n_to_separate(hit_rate_at(64, base), 1.0 / 64 + (GANZFELD_H - 0.25))
    print(f"  A sixty-four-choice arm settles it in {n64:,} trials, which at half an hour")
    print(f"  a trial is {n64 / 2.0:,.0f} hours of sessions.")
    assert 200 < n64 < 300, "the high-pool arm should cost a few hundred trials"
    assert n_to_separate(*sorted((hit_rate_at(6, base),
                                  1.0 / 6 + (GANZFELD_H - 0.25)))) > 10000, \
        "a six-choice arm should be hopeless"
    return rows


def pool_block():
    """What a target pool does to the addressing requirement."""
    total = sum(address_bits())
    print("\nWhat the laboratory's target pool hides")
    print("  Every published protocol picks the target from a small pool agreed in")
    print("  advance. The pool, not the mechanism, does almost all of the addressing.")
    print(f"    bits the mechanism must supply, pool of 4        {np.log2(4.0):.0f}")
    print(f"    bits the pool supplies                           {total - 2:.0f}")
    print(f"    bits a field claim with no pool must supply      {total:.0f}")
    print(f"    ratio of the two selection tasks                 2^{total - 2:.0f}")
    print("  So no published experiment has tested the addressing requirement at all.")
    print("  The laboratory tests a 2-bit selection; a claim about finding something")
    print("  nobody knew about asserts a 357-bit one. They are not the same mechanism,")
    print("  and the evidence for one is not evidence for the other.")

    print("\n  That gives a correlation anyone can check against the existing record:")
    print("  hit rate against pool size. Two readings predict different curves.")
    I = trial_bits()
    lift = GANZFELD_H - 1.0 / GANZFELD_N
    print("    pool   chance   fixed capacity        fixed lift")
    print("                      hit    lift          hit    lift")
    for N in (4, 8, 16, 32, 64):
        h_cap = hit_rate_at(N, I)
        h_lift = 1.0 / N + lift
        print(f"    {N:4d}   {1.0 / N:6.3f}   {h_cap:6.3f}  {h_cap - 1.0 / N:6.3f}"
              f"       {h_lift:6.3f}  {lift:6.3f}")
    print("  Fixed capacity says the channel carries 0.0178 bits however many targets")
    print("  there are, so as the pool grows the lift above chance has to shrink: from")
    print(f"  {lift:.3f} at four targets to {hit_rate_at(64, I) - 1.0 / 64:.3f} at"
          " sixty-four. Fixed lift says the mechanism picks")
    print("  one of the pool and the lift stays at 0.070 whatever the pool size, which")
    print("  is what a pool-sized selection would give. The two differ by a factor of")
    print(f"  {(1.0 / 64 + lift) / hit_rate_at(64, I):.1f} in hit rate at sixty-four"
          " targets, and the published database has pool")
    print("  sizes from four upwards to compare, so this is checkable without new data.")
    assert hit_rate_at(64, I) > 1.0 / 64, "the capacity reading must beat chance"
    assert abs(hit_rate_at(4, I) - GANZFELD_H) < 0.01, "it must return the input at N = 4"
    return I


def reporting_ceiling_block(scene=1.0e6, session=TRIAL_SECONDS):
    """The gap has two owners, and only one of them is the experiment."""
    I = trial_bits()
    ceiling = REPORT_RATE * session
    print("\nWhat a person could report even if the channel were perfect")
    print(f"  behavioural throughput                   {REPORT_RATE:.0f} bits/s")
    print(f"  a {session / 60:.0f}-minute session therefore holds at most"
          f"      {ceiling:.3g} bits")
    print(f"  their worked example, a city drawn from memory  {CITYSCAPE_BITS:.0g} bits"
          f" at {CITYSCAPE_BITS / CITYSCAPE_SECONDS:.1f} bits/s")
    print("  two routes to the same order, sharing no assumptions, so the ceiling on what")
    print("  any session can deliver is about ten thousand bits, whatever carries it")
    print(f"  a scene is {scene / ceiling:.0f} times that ceiling, so a perfect witnessing")
    print(f"  channel would still arrive as {100.0 * ceiling / scene:.1f} % of a scene")

    owed_reporter = np.log10(scene / ceiling)
    owed_experiment = np.log10(ceiling / I)
    print("\n  splitting the gap between a scene and a measured trial:")
    print(f"    scene to the reporting ceiling           {owed_reporter:.2f} orders,"
          " owned by the reporter")
    print(f"    reporting ceiling to one trial           {owed_experiment:.2f} orders,"
          " owned by the experiment")
    print(f"    total                                    {owed_reporter + owed_experiment:.2f}"
          " orders")
    print("  so almost two of the orders were charged to the claim and belong to any human")
    print("  report of any scene. The experiment still owes six, which is the real gap.")

    trials = ceiling / I
    print(f"\n  trials to fill the reporting ceiling     {trials:.3g}")
    print(f"  at {session / 60:.0f} minutes a trial"
          f"                   {trials * session / 3.15576e7:.0f} years")
    print("  which is the honest version of the 3,200-year figure: still out of reach, and")
    print("  smaller by the two orders the reporter owns.")
    print("  The reading: the thin-impression defence is not optional. Nobody can report a")
    print("  scene at the richness of sight, so witnessing cannot be shown at that richness")
    print("  by anyone, with any mechanism. What a test can reach is a thin channel.")


GIST_FEATURES = 10          # binary categorical features: water or not, indoors or not, and so on
MILTON_WISEMAN_N = 1198     # trials in the 1999 ganzfeld meta-analysis (section 13's null)


def trials_for_bits(bits, per_trial=None):
    """Trials needed to deliver this many bits at the measured rate."""
    return bits / (trial_bits() if per_trial is None else per_trial)


def construction_block(scene=1.0e6, session=TRIAL_SECONDS):
    """What the channel has to carry if the viewer's own machinery fills the scene.

    The reporting-ceiling block above prices witnessing. This one prices the other
    reading, on which the channel delivers only the gist and the brain's own
    generative machinery supplies the scene, as it does in dreams and in voluntary
    imagery. The two readings differ by five orders in what the channel must carry,
    and the published database sits between them.
    """
    print("\nIf the viewer's own machinery fills in the scene, what must the channel carry?")
    ceiling = REPORT_RATE * session
    ladder = [
        ("the target's identity in a four-choice pool", np.log2(GANZFELD_N)),
        (f"a gist: {GIST_FEATURES} categorical features", float(GIST_FEATURES)),
        ("everything a half-hour session could report", ceiling),
        ("a scene as sight", scene),
    ]
    print(f"{'what the channel delivers':46s} {'bits':>12s} {'trials at the measured rate':>28s}"
          f" {'vs the 1999 database':>21s}")
    for name, bits in ladder:
        n = trials_for_bits(bits)
        ratio = MILTON_WISEMAN_N / n
        verdict = f"{ratio:9.3g} times over" if ratio >= 1.0 else f"{1.0 / ratio:9.3g} times short"
        print(f"{name:46s} {bits:12.4g} {n:28.4g} {verdict:>21s}")

    gist_n = trials_for_bits(float(GIST_FEATURES))
    scene_n = trials_for_bits(scene)
    assert gist_n < MILTON_WISEMAN_N, "the published database already covers a gist channel"
    assert scene_n > 1e3 * MILTON_WISEMAN_N, "and is nowhere near a witnessing channel"
    print(f"\nSo the gap the block above calls six orders is not one claim's problem but two claims'")
    print(f"difference. A gist channel needs {gist_n:.0f} trials and the 1999 database holds"
          f" {MILTON_WISEMAN_N}, which is")
    print(f"{MILTON_WISEMAN_N / gist_n:.1f} times over; a witnessing channel needs {scene_n:.3g} and the"
          " same database is")
    print(f"{scene_n / MILTON_WISEMAN_N:.3g} times short. The existing record is therefore the right size"
          " to test one reading")
    print("and hopeless for the other, which is why which one is being claimed has to be settled")
    print("before any more trials are run rather than after.")
    print("What the construction reading costs is the evidence. If the detail comes from the viewer's")
    print("own generative model, no detail in the report can count toward the claim, however vivid or")
    print("however right it feels, and only features the viewer could not have supplied are evidence.")
    print("The vividness and the gap cannot both be used: keep the vividness and the detail stops")
    print("being evidence, keep the detail as evidence and the six orders are owed in full.")
    # and the third reading, the one that claims near-perfect accuracy
    run = 10
    p_run = (1.0 / GANZFELD_N) ** run
    assert abs(1.0 / p_run - 4.0 ** run) < 1e-6, "ten four-choice trials is 4^10 to one"
    print(f"\nA third reading claims the channel is basically always right. The bandwidth argument")
    print(f"does not apply to it: a channel that is always right delivers the scene by definition, so")
    print(f"the orders above are not its cost but a statement about the measured effect size, which")
    print(f"such a claim simply denies. What it owes instead is almost nothing. {run} four-choice trials")
    print(f"in a row sit at 1 chance in {1.0 / p_run:,.0f}, which is {run * np.log2(GANZFELD_N):.0f} bits"
          " and an afternoon's work.")
    print("So the two readings are tested in opposite directions: the gist reading needs hundreds of")
    print("trials and the record already holds them, and the full-accuracy reading needs ten and the")
    print("record holds none. Nothing in physics forbids the second one. The record is what bears on it.")
    return gist_n, scene_n


def scoring_discard_block(describe_seconds=300.0):
    """The pool hides the addressing going in; the scoring discards the content coming out."""
    produced = REPORT_RATE * describe_seconds
    kept = np.log2(float(GANZFELD_N))
    print("\nWhat the scoring keeps of what the viewer said")
    print(f"  describing a target for                  {describe_seconds / 60:.0f} minutes")
    print(f"  at the measured rate that is at most     {produced:.0f} bits of description")
    print(f"  rank-order judging among {GANZFELD_N} targets keeps"
          f"    {kept:.0f} bits")
    print(f"  so the scoring discards                  {100.0 * (1 - kept / produced):.2f} %"
          " of it")
    print("  The pool hides the addressing on the way in and the scoring discards the")
    print("  content on the way out, so both ends of the protocol make the channel look")
    print("  thinner than the claim. The discard is not a flaw: it is what makes the result")
    print("  checkable, because scoring that kept the content would be the generous scoring")
    print("  the section's own criticism warns about. The consequence is the awkward one.")
    print("  With the protocols in use, a rich channel cannot be both measured and scored")
    print("  strictly, and no published programme has faced that trade directly.")


# Utts's 1995 evaluation for the American Institutes for Research, table 3 and its
# text on the selected viewers. Effect size there is z per session, so a single
# session carries a z equal to the effect size itself.
AIR = (
    ("all remote viewing at SRI", 0.209, 770),
    ("all remote viewing at SAIC", 0.230, 455),
    ("the six selected SRI viewers", 0.385, 196),
    ("SAIC experiment 1", 0.124, 200),
    ("SAIC experiment 10", 0.550, 90),
)


def sessions_for(effect, z=3.0):
    """Sessions needed to reach a given z at this per-session effect size."""
    return (z / effect) ** 2


def vagueness_block():
    """Why twenty years of it stayed vague: the instrument against its use."""
    print("(e) what the programme's own measured effect sizes mean per session:")
    for name, effect, had in AIR:
        print(f"    {name:30s} {effect:.3f} per session,"
              f" {sessions_for(effect):>4.0f} sessions for z = 3,"
              f" {sessions_for(effect, 1.645):>4.0f} for one 95 % call, {had} run")
    sri = dict((n, (e, h)) for n, e, h in AIR)["all remote viewing at SRI"][0]
    one_call = sessions_for(sri, 1.645)
    print(f"    An operational session is one session, so at {sri:.3f} it falls"
          f" {1.645 / sri:.1f} times short of a single 95 % call,")
    print(f"    and {one_call:.0f} sessions would be needed for one. The method was used"
          f" at about one {one_call:.0f}th of the sample its own effect size asks for.")
    selected = dict((n, (e, h)) for n, e, h in AIR)["the six selected SRI viewers"][0]
    print(f"    Selecting viewers cuts the sessions for z = 3 from"
          f" {sessions_for(sri):.0f} to {sessions_for(selected):.0f},"
          f" a factor of {sessions_for(sri) / sessions_for(selected):.2f}.")
    return one_call, sessions_for(sri) / sessions_for(selected)


def two_proportion_power(p1, p2, n1, n2, alpha=0.05):
    """Power of a two-sided test between two proportions."""
    pbar = (p1 * n1 + p2 * n2) / (n1 + n2)
    se0 = np.sqrt(pbar * (1 - pbar) * (1 / n1 + 1 / n2))
    se1 = np.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    za = float(np.sqrt(2.0) * erfcinv(alpha))
    lam = abs(p1 - p2) / se1
    return float(1.0 - 0.5 * erfc((lam - za * se0 / se1) / np.sqrt(2.0)))


def anchor_block():
    """What Bem and Honorton's own friend-versus-stranger test could have missed."""
    print("(f) the anchor idea, tested in the data that is usually cited for it:")
    n_friend, n_other = 197, 132
    print(f"    {n_friend} friend sessions hit 35 % against {n_other} other sessions"
          f" at 29 %, Fisher's exact p = .28,")
    print("    while the 28 earlier studies gave 44 % against 26 %, p = .025, with no")
    print("    record of how many participants in those studies brought a friend.")
    caught = []
    for gap in (0.18, 0.16, 0.14, 0.11, 0.06):
        power = two_proportion_power(0.26 + gap, 0.26, n_friend, n_other)
        caught.append((gap, power))
        print(f"    power against a {gap * 100:>2.0f}-point gap: {power:.2f}")
    big = [p for g, p in caught if abs(g - 0.18) < 1e-9][0]
    print(f"    So the null had {big:.0%} power against the large version and refutes it,")
    print("    and is close to silent about anything under about eleven points.")
    return caught


def main(quick=False):
    place, when = address_bits()
    total = place + when
    print("Naming the target")
    print(f"  a cell of side                           {CELL * 1e3:.0f} mm")
    print(f"  anywhere within                          {R_UNIVERSE:.2e} m")
    print(f"  bits for the place                       {place:.0f}")
    print(f"  a moment to within                       {DT:.0f} s")
    print(f"  anywhere in                              {T_UNIVERSE / 3.15576e7:.3g} years")
    print(f"  bits for the time                        {when:.0f}")
    print(f"  bits to name any event in the universe's history   {total:.0f}")
    print(f"  Landauer cost of writing that address    {total * KT_LN2:.2e} J")
    print(f"  which the brain spends in                {total * KT_LN2 / BRAIN_WATTS:.1e} s")
    assert 300 < total < 400, "the address should cost a few hundred bits"

    print("\nIf the address were not given but searched for, among 2^%d possibilities:"
          % round(total))
    print(f"  exhaustive search                        2^{total:.0f} tries")
    print(f"  a Grover-style square-root search        2^{total / 2:.0f} tries")
    print("  so a channel cannot find a target by searching. It has to be pointed, which")
    print("  means any mechanism needs two couplings, not one: to the target, and to the")
    print("  intention that picks it. Section 22's candidates are all single-coupling")
    print("  proposals, and none of them says how the target is selected.")

    print("\nFilling the scene")
    print("  what the report is                                      bits        joules")
    for label, bits in REPORTS:
        print(f"  {label:52s} {bits:10.3g}  {bits * KT_LN2:12.2e}")
    print(f"\n  Even the largest of these costs less energy than the brain spends in"
          f" {REPORTS[-1][1] * KT_LN2 / BRAIN_WATTS:.0e} s,")
    print("  so energy is not the obstacle here any more than it was in section 22.")

    I = trial_bits()
    print(f"\nWhat the measured channel delivers")
    print(f"  forced choice among                      {GANZFELD_N} targets")
    print(f"  reported hit rate                        {GANZFELD_H:.2f} against"
          f" {1.0 / GANZFELD_N:.2f} chance")
    print(f"  information a trial carries              {I:.4f} bits")
    assert abs(I - 0.0178) < 0.002, "this must reproduce section 22's figure"
    print("  which is section 22's figure, recomputed here")

    scene = 1.0e6
    trials = scene / I
    years = trials * TRIAL_SECONDS / 3.15576e7
    print(f"\n  trials to deliver one {scene:.0g}-bit scene          {trials:.2e}")
    print(f"  at {TRIAL_SECONDS / 60:.0f} minutes a trial                   {years:.0f} years")
    print(f"  the gap between the claim and the evidence  {scene / I / 1e0:.1e} trials,"
          f" or about 10^{np.log10(scene / (I * 1)):.0f}")

    reporting_ceiling_block()
    construction_block()
    scoring_discard_block()
    pool_block()
    published_block()
    separation_block()

    print("\nHow to read that. It does not show the reports are false. It shows that the")
    print("quantity being claimed and the quantity being measured are not the same")
    print("quantity, and differ by about six orders of magnitude once the reporting ceiling")
    print("is taken out. A channel that")
    print("delivers a scene would be overwhelming in a forced-choice test, scoring near")
    print("ceiling rather than at 32 %. A channel that scores 32 % cannot deliver a scene")
    print("in a lifetime of sittings. Any account of witnessing has to say which of those")
    print("two it is claiming, and the section asks that question of each framework.")

    print("\nFalsifier. A forced-choice protocol in which a viewer who reports witnessing")
    print("scores near ceiling, replicated, would settle it in favour of the large")
    print("channel and make this whole budget moot. Ceiling scores are what the claim")
    print("predicts and are not what the literature reports.")

    fig, ax = plt.subplots(figsize=(8.2, 4.4))
    labels = [r[0] for r in REPORTS]
    bits = [r[1] for r in REPORTS]
    y = np.arange(len(REPORTS))
    ax.barh(y, bits, color=["0.6"] * 3 + ["tab:red"] * 2)
    ax.axvline(I, color="tab:blue", ls="--", lw=1.5,
               label=f"one measured trial, {I:.4f} bits")
    ax.axvline(total, color="tab:green", ls=":", lw=1.5,
               label=f"naming any event ever, {total:.0f} bits")
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8)
    ax.set_xscale("log")
    ax.set_xlabel("bits")
    ax.set_title("What a trial carries, what an address costs, what a scene needs")
    ax.legend(fontsize=8, loc="lower right")
    ax.grid(True, axis="x", which="both", alpha=0.3)
    savefig(fig, __file__)
    print()
    one_call, gain = vagueness_block()
    caught = anchor_block()
    print()
    print(f"[figure] one 95 % call needs {one_call:.0f} sessions and operations"
          f" used one; selecting viewers is worth {gain:.2f} in sessions,")
    print(f"         and the friend-versus-stranger null had"
          f" {caught[0][1]:.0%} power against the large claim")


if __name__ == "__main__":
    main(quick=quick_flag())
