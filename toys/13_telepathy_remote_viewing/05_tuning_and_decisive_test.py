"""Level 5 - taking "tuning into a frequency" literally, and designing the decisive test.
Status: [Speculative] (labels as in the README's label table).

Hypothesis (as framed for this study): a receiver can pick up a sender's mental
state, in real time and at any distance, by tuning to its "frequency".
Model the receiver as a tuned detector with resonance width sigma: the hit
rate on a four-choice task is
    h(df) = 0.25 + 0.75 * eta * exp(-df^2 / (2 sigma^2)),
with df the mismatch between sender and receiver frequency and eta the
coupling efficiency. The toy computes the information per trial,
    I = log2 4 + h log2 h + (1 - h) log2((1 - h) / 3) bits,
as a function of tuning, then designs a sequential probability ratio test
(Wald SPRT) between h = 0.25 and h = 0.32 with 1 % error rates, and
simulates the number of trials it needs under each hypothesis. A
preregistered SPRT with distance and timing manipulated (sender shielded
in a Faraday cage, receiver far away, target drawn by a quantum random number
once the two are apart and opened after the answer is locked) is the experiment
that would settle the claim.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def info(h):
    h = np.clip(h, 1e-12, 1 - 1e-12)
    return 2 + h * np.log2(h) + (1 - h) * np.log2((1 - h) / 3)


def sprt(h_true, gen, h0=0.25, h1=0.32, a=0.01, b=0.01, nmax=20000):
    upper, lower = np.log((1 - b) / a), np.log(b / (1 - a))
    llr, n = 0.0, 0
    win, lose = np.log(h1 / h0), np.log((1 - h1) / (1 - h0))
    while lower < llr < upper and n < nmax:
        llr += win if gen.random() < h_true else lose
        n += 1
    return n, llr >= upper



# The remote-viewing programmes' own protocol choices, written as what each
# one does to the data, and what it costs. Pool size sets the alphabet; rank
# scoring throws away everything the transcript says beyond which target it
# best matches.
POOLS = (2, 4, 6, 10, 20)
FEATURE_SETS = (10, 20, 40)
MEASURED_RATE = 0.0178     # bits a trial at the positive reviews' 32 per cent
EVIDENCE_WANTED = 20.0     # bits, a decisive amount for one question


def protocol_gaps_block():
    """What the protocols cap the data at, and what closing each gap buys."""
    print()
    print("the protocols' own choices, priced as what they cap the data at")
    for k in POOLS:
        print(f"    a pool of {k:>2} targets caps a ranked trial at {np.log2(k):.2f} bits")
    print(f"    at the positive reviews' rate the four-choice pool yields "
          f"{MEASURED_RATE:.4f} bits a trial, which is "
          f"{MEASURED_RATE / np.log2(4) * 100:.2f} per cent of what the pool allows")
    print("    scoring the transcript instead of ranking it lifts the ceiling:")
    for feats in FEATURE_SETS:
        print(f"        {feats} content features scored blind: up to {feats} bits a trial, "
              f"{feats / np.log2(4):.0f} times a four-choice rank")
    print(f"    to accumulate {EVIDENCE_WANTED:.0f} bits of evidence on one question:")
    for mult in (1, 10, 20):
        rate = MEASURED_RATE * mult
        label = "as measured" if mult == 1 else f"{mult} times that"
        print(f"        at {rate:.4f} bits a trial ({label}): "
              f"{EVIDENCE_WANTED / rate:,.0f} trials")
    print("    so the largest single gain available is in the scoring, not the sample size")
    return MEASURED_RATE / np.log2(4)


# Which conclusions survive if the thing being studied runs on physics we do
# not have. A conclusion that only counts rates, timings and conditions holds
# whatever the mechanism; one that prices a carrier assumes known physics.
WHATEVER_THE_MECHANISM = (
    "the pool size caps the bits a ranked trial can carry",
    "rank scoring discards what the transcript says beyond the ranking",
    "a measured rate fixes how many trials an answer costs",
    "an untracked trial order leaves a priming confound in the record",
    "an unvaried feedback schedule leaves the feedback claim untested",
    "no instrument at the target site leaves the distance and shielding arms as reports",
)
ONLY_IF_KNOWN_PHYSICS = (
    "a field falling as one over distance cubed reaches the thermal floor at 0.74 m",
    "a light-speed carrier cannot meet a 42.5 ms latency across the Earth",
    "an extra dimension under 30 micrometres puts its first mode far above any brain rhythm",
    "the Landauer cost of reading molecular state prices a matter-moving coupling",
)


def mechanism_independence_block():
    """Separate what holds whatever the mechanism from what assumes known physics."""
    print()
    print("which conclusions survive an unknown physics, as the author asked")
    print(f"    holding whatever the mechanism ({len(WHATEVER_THE_MECHANISM)}):")
    for line in WHATEVER_THE_MECHANISM:
        print(f"        {line}")
    print(f"    holding only if known physics applies ({len(ONLY_IF_KNOWN_PHYSICS)}):")
    for line in ONLY_IF_KNOWN_PHYSICS:
        print(f"        {line}")
    share = len(WHATEVER_THE_MECHANISM) / (
        len(WHATEVER_THE_MECHANISM) + len(ONLY_IF_KNOWN_PHYSICS))
    print(f"    so {share:.0%} of these conclusions are about the data rather than the carrier,")
    print("    and those are the ones an unknown physics cannot touch")
    return share


def main(quick=False):
    gen = rng(95)
    df = np.linspace(-3, 3, 121)
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    for eta in [0.1, 0.3, 1.0]:
        h = 0.25 + 0.75 * eta * np.exp(-df**2 / 2)
        ax[0].plot(df, info(h), label=f"eta = {eta}")
        print(f"eta = {eta}: perfect tuning hit rate {h[60]:.2f}, information {info(h[60]):.3f} bits/trial")
    ax[0].set(xlabel="frequency mismatch (units of sigma)", ylabel="bits per trial", title="Tuned-receiver model")
    ax[0].legend()
    print(f"meta-analytic 32% corresponds to {info(0.32):.4f} bits per trial")
    reps = 200 if quick else 2000
    for h_true in [0.25, 0.32]:
        runs = [sprt(h_true, gen) for _ in range(reps)]
        n = np.array([r[0] for r in runs])
        acc = np.mean([r[1] for r in runs])
        print(f"SPRT with true h = {h_true}: median {np.median(n):.0f} trials (95th pct {np.percentile(n, 95):.0f}), "
              f"accepts 'psi' {acc*100:.1f}% of the time")
        ax[1].hist(n, bins=40, alpha=0.6, label=f"true h = {h_true}")
    ax[1].set(xlabel="trials to a decision", title="Sequential test, 1% error rates")
    ax[1].legend()
    protocol_gaps_block()
    share = mechanism_independence_block()
    print(f"    so {share:.0%} of them stand whatever the mechanism turns out to be")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
