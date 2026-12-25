"""Level 4 - the attentional blink from a workspace that holds one thing at a time.
Status: [Contested] (labels as in the README's label table).

Two coalitions compete for the workspace through mutual inhibition. T1
ignites coalition 1, which holds the workspace until T1 has been processed
(a variable episode, median about 330 ms), then releases it. T2 (50 ms, then masked)
can only ignite coalition 2 if the workspace is free when it arrives, so T2
is missed at short lags and seen again at long lags. The rising curve is the
attentional blink, which GNW explains by serial access to a single
workspace. (Real data also show "lag-1 sparing"; this minimal toy omits it.)

A second block asks what in this model actually produces the curve, and the
answer is: not the architecture. The inhibition needed to keep T2 below its
own fold has a closed form, and the value used here is nearly five times it,
so mutual inhibition is saturated and its strength changes nothing. The
recovery limb turns out to be the cumulative distribution of the release time
that was put in by hand, and the floor is set by the noise. Two free
parameters fix the two features of the curve, which means the toy displays
its own assumptions rather than explaining the blink. That is worth stating
plainly, and it points at the test the story actually needs.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def S(z, T=0.08):
    return 1 / (1 + np.exp(-z / T))


def p_t2_seen(lag_ms, gen, n, dt=1e-3, tau=0.02, sig=0.2, inhib=0.6):
    x = np.zeros((n, 2))
    release = 100 + gen.gamma(6.0, 60.0, size=n)      # when T1's episode ends (ms)
    for k in range(1600):
        I1 = np.where(100 <= k < 150, 0.3, 0.0) + np.where((k >= release) & (k < release + 50), -0.6, 0.0)
        I2 = 0.35 if 100 + lag_ms <= k < 150 + lag_ms else 0.0
        z1 = x[:, 0] - inhib * x[:, 1] + I1 - 0.5
        z2 = x[:, 1] - inhib * x[:, 0] + I2 - 0.5
        x[:, 0] += dt / tau * (-x[:, 0] + S(z1))
        x[:, 1] += dt / tau * (-x[:, 1] + S(z2))
        x += sig * np.sqrt(dt) * gen.normal(size=(n, 2))
    return (x[:, 1] > 0.5).mean(), np.median(release) - 100


I_FOLD = 0.22493624185709687      # upper fold of the same unit, closed form in toy 5.1
I_T2 = 0.35                       # drive T2 gets in this toy
RELEASE_SHAPE, RELEASE_SCALE = 6.0, 60.0


def critical_inhibition(i_t2=I_T2, x1=1.0):
    """Inhibition at which T2's effective drive falls to its own fold.

    T2 sees i_t2 - inhib * x1, and it can only ignite while that stays above
    the fold, so the architecture stops mattering above i_t2 - I_FOLD.
    """
    return (i_t2 - I_FOLD) / x1


def mechanism_block(lags, ps, n, quick=False):
    i_crit = critical_inhibition()
    print(f"T2's drive is {I_T2}; the fold is {I_FOLD:.5f}, so inhibition above "
          f"{i_crit:.4f} already keeps an ignited T1 from letting T2 through. "
          f"This toy uses 0.6, which is {0.6 / i_crit:.1f} times that.")
    for inhib in ((0.05, 0.15, 0.60) if quick else (0.05, 0.10, 0.125, 0.20, 0.60)):
        p, _ = p_t2_seen(200, rng(14), n, inhib=inhib)
        print(f"  inhibition {inhib:.3f}: P(T2 seen) at a 200 ms lag = {p:.2f}")

    # Is the recovery limb anything but the release time read back out?
    rel = 100 + rng(99).gamma(RELEASE_SHAPE, RELEASE_SCALE, size=40000 if quick else 200000)
    late = [(lag, p, float(np.mean(rel < 100 + lag))) for lag, p in zip(lags, ps) if lag >= 400]
    gap = max(abs(p - c) for _, p, c in late)
    print(f"From a 400 ms lag on, P(T2 seen) matches P(release < 100 + lag) to within {gap:.2f}: "
          f"the recovery limb is the release-time distribution this toy was given, not a result.")
    assert gap < 0.12, "the recovery limb should track the release distribution"

    for sig in ((0.05, 0.20) if quick else (0.05, 0.10, 0.20, 0.30)):
        p, _ = p_t2_seen(175, rng(14), n, sig=sig)
        print(f"  dynamical noise {sig:.2f}: blink floor at a 175 ms lag = {p:.2f}")
    print("So the floor is set by the noise and the recovery by the release time, both chosen, and "
          "the inhibition that is supposed to do the explaining is saturated. The serial-workspace "
          "claim is testable all the same, and this is the test it needs: the recovery limb should "
          "be the distribution of T1's own processing time, measurable as T1's reaction times in the "
          "same subjects.")
    return i_crit


def main(quick=False):
    gen = rng(14)
    n = 200 if quick else 800
    lags = np.arange(100, 1001, 150 if quick else 75)
    ps = []
    for lag in lags:
        p, med = p_t2_seen(lag, gen, n)
        ps.append(p)
        print(f"lag {lag:4d} ms: P(T2 seen) = {p:.2f}")
    print(f"median T1 episode = {med:.0f} ms; the blink recovers around that lag, which is "
          f"circular: that lag was put in as a parameter.")
    mechanism_block(lags, ps, n, quick=quick)
    rel = 100 + rng(99).gamma(RELEASE_SHAPE, RELEASE_SCALE, size=200000)
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4))
    ax.plot(lags, ps, "o-")
    ax.set(xlabel="T1-T2 lag (ms)", ylabel="P(T2 seen)", ylim=(0, 1.05), title="Attentional blink")
    bx.plot(lags, ps, "o-", label="P(T2 seen)")
    bx.plot(lags, [np.mean(rel < 100 + l) for l in lags], "--", label="P(release < 100 + lag)")
    bx.set(xlabel="T1-T2 lag (ms)", ylabel="probability", ylim=(0, 1.05),
           title="The recovery limb is the release time put in")
    bx.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
