"""Level 5 - three telepathies with the same 32 %, and the scoring that tells them apart.
Status: [Proposed here] (the channel formulas are Established; the comparison is proposed here).

Four-choice tests report one number, the share of hits. Very different links
give the same number:

  thin and steady   every trial is a little better than luck
  rare and clear    most trials are nothing, a few are complete, and the
                    person can tell which (a channel with erasures)
  rare, unmarked    the same, but the person cannot tell which
  two-key           neither receiver alone beats luck, but the two answers
                    combined give the target (secret sharing)

The toy prices the information in each, and the cheapest test of each. It
also prices the oldest strong test: many receivers, one target, majority
vote. A real channel must pass that at some size; a match with no message
cannot, at any size.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402
from scipy.stats import binom  # noqa: E402

K, HIT = 4, 0.32
ALPHA, POWER = 0.005, 0.80


def steady_bits(h, k=K):
    """Bits a trial of a symmetric channel (section 13's formula)."""
    return np.log2(k) + h * np.log2(h) + (1 - h) * np.log2((1 - h) / (k - 1))


def open_fraction(h, k=K):
    """Share of fully open trials that gives overall hit rate h."""
    return (h - 1 / k) / (1 - 1 / k)


def trials_needed(p0, p1, alpha=ALPHA, power=POWER):
    """Smallest n whose exact one-sided binomial test has this power."""
    n = 1
    while True:
        crit = int(binom.isf(alpha, n, p0)) + 1
        if crit <= n and binom.sf(crit - 1, n, p1) >= power:
            return n
        n += 1


def sessions_when_sure(f, alpha=ALPHA, power=POWER, k=K):
    """Sessions so that enough 'I am sure' answers arrive for an unbroken run to be decisive."""
    run = int(np.ceil(np.log(alpha) / np.log(1 / k)))
    n = run
    while binom.sf(run - 1, n, f) < power:
        n += 1
    return n, run


def two_key(n, h, gen, k=K):
    """Hit rates of receiver 1, receiver 2 and their sum, when only the sum carries the target."""
    target = gen.integers(k, size=n)
    one = gen.integers(k, size=n)
    good = gen.random(n) < open_fraction(h, k)
    two = np.where(good, (target - one) % k, gen.integers(k, size=n))
    return np.mean(one == target), np.mean(two == target), np.mean((one + two) % k == target)


def majority(n_receivers, h, reps, gen, k=K):
    """How often the most popular answer is the target, with labels reshuffled per receiver."""
    p = [h] + [(1 - h) / (k - 1)] * (k - 1)
    votes = gen.multinomial(n_receivers, p, size=reps) + gen.random((reps, k)) * 0.5
    return float(np.mean(np.argmax(votes, axis=1) == 0))


def main(quick=False):
    gen = rng(5)
    f = open_fraction(HIT)
    thin, clear = steady_bits(HIT), f * np.log2(K)
    print(f"the same {HIT:.0%} hit rate, read three ways")
    print(f"  thin and steady: {thin:.4f} bits a trial")
    print(f"  rare and clear:  {f:.1%} of trials fully open, {clear:.3f} bits a trial, {clear / thin:.1f} times more")
    print("  rare, unmarked:  the same information as thin and steady, because nobody knows which to trust")

    n_plain = trials_needed(1 / K, HIT)
    n_sure, run = sessions_when_sure(f)
    print("\ncheapest tests (one-sided, 0.5 % false alarms, 80 % power)")
    print(f"  count every trial:                       {n_plain} sessions")
    print(f"  let people say 'I am sure' or pass:      {n_sure} sessions, all of the first {run} sure answers right")
    sims = gen.random((4000, n_sure)) < f
    print(f"  simulation: a rare-and-clear link passes {np.mean(sims.sum(1) >= run):.0%} of the time,"
          f" luck {(1 / K) ** run:.2%} once {run} sure answers are given")

    m = 20000 if quick else 400000
    one, two, both = two_key(m, HIT, gen)
    print(f"\ntwo-key link over {m:,d} simulated trials: receiver one {one:.1%}, receiver two {two:.1%}, together {both:.1%}")
    print(f"  the usual scoring calls this a failure. Scoring the pair needs {n_plain} sessions,")
    print("  and none at all where two people already guessed the same target in old data")
    assert abs(one - 0.25) < 0.012 and abs(two - 0.25) < 0.012 and both > 0.30

    print("\nmajority vote on one of four targets, each person at 32 %")
    ns = [1, 25, 50, 100, 200, 300, 400, 600]
    acc = [majority(n, HIT, 4000 if quick else 40000, gen) for n in ns]
    for n, a in zip(ns, acc):
        print(f"  {n:4d} people: {a:.1%} right")
    lo = [majority(n, 0.28, 4000 if quick else 40000, gen) for n in ns]
    need = next(n for n, a in zip(ns, acc) if a >= 0.95)
    print(f"  so about {need} guesses a digit give 95 % accuracy, if there is a message at all")
    print("  five four-choice digits right in a row is one chance in 1,024")

    fig, ax = plt.subplots(1, 3, figsize=(14, 4.4))
    ax[0].bar([0, 1], [thin, clear], color=["0.6", "#1f5fa8"], width=0.55)
    ax[0].set_xticks([0, 1], ["thin and\nsteady", "rare and clear,\nand you can tell"])
    for i, v in enumerate((thin, clear)):
        ax[0].text(i, v + 0.004, f"{v:.3f}", ha="center", fontsize=9)
    ax[0].set(ylabel="bits a trial", ylim=(0, 0.22))
    ax[0].set_title("Same 32 % hits, ten times the message", fontsize=10)
    ax[1].bar([0, 1, 2], [100 * one, 100 * two, 100 * both], color=["0.6", "0.6", "#1f5fa8"], width=0.6)
    ax[1].axhline(25, color="#c2571a", lw=1, label="luck")
    ax[1].legend(fontsize=8, loc="upper left")
    for i, v in enumerate((one, two, both)):
        ax[1].text(i, 100 * v + 0.35, f"{100 * v:.1f}", ha="center", fontsize=9)
    ax[1].set_xticks([0, 1, 2], ["receiver\none", "receiver\ntwo", "their answers\ncombined"])
    ax[1].set(ylabel="hit rate (%)", ylim=(20, 36))
    ax[1].set_title("A link that ordinary scoring cannot see", fontsize=10)
    ax[2].plot(ns, [100 * a for a in acc], "o-", color="#1f5fa8", label="each person at 32 %")
    ax[2].plot(ns, [100 * a for a in lo], "s--", color="0.5", label="each person at 28 %")
    ax[2].axhline(25, color="#c2571a", lw=1, label="a match with no message")
    ax[2].set(xlabel="people guessing the same target", ylabel="majority is right (%)", ylim=(0, 102))
    ax[2].legend(fontsize=8, loc="center right")
    ax[2].set_title("A real channel must get here in the end", fontsize=10)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
