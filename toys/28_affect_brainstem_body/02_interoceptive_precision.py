"""Level 2 - where attention goes: precision on body signals versus world signals.
Status: [Contested] (labels as in the README's label table).

Seth (2013) casts feeling as precision-weighted interoceptive prediction
error. In a predictive coder the weight given to a channel is its Kalman
gain K = P / (P + R), where R is the channel's sensory noise and the prior
variance P settles at P = (Q + sqrt(Q^2 + 4 Q R)) / 2 for a random-walk
signal with drift variance Q. Here two channels compete: a heartbeat-like
interoceptive signal and an exteroceptive visual signal. When the body's
state becomes volatile (Q_intero rises, as in exertion, fear or illness)
the gain, and so the share of updating that goes to the body, rises.
The prediction is that felt bodily intensity should rise with interoceptive
volatility even when the external scene is unchanged.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402


def steady_gain(Q, R):
    P = (Q + np.sqrt(Q**2 + 4 * Q * R)) / 2
    return P / (P + R)


def simulate_gain(Q, R, steps, g):
    """Run a scalar Kalman filter and return the mean gain after burn-in (a check on the formula)."""
    P, ks = 1.0, []
    x, est = 0.0, 0.0
    for t in range(steps):
        x += g.normal(0, np.sqrt(Q))
        P += Q
        K = P / (P + R)
        est += K * (x + g.normal(0, np.sqrt(R)) - est)
        P *= 1 - K
        ks.append(K)
    return float(np.mean(ks[50:]))


def main(quick=False):
    R_int, R_ext, Q_ext = 1.0, 0.25, 0.05
    g = rng(2802)
    k_check = simulate_gain(0.2, R_int, 300 if quick else 2000, g)
    print(f"check: simulated gain {k_check:.4f}, formula {steady_gain(0.2, R_int):.4f} (Q 0.2, R 1)")
    Qs = np.array([0.01, 0.05, 0.2, 0.5, 1.0, 2.0])
    for Q in Qs:
        ki, ke = steady_gain(Q, R_int), steady_gain(Q_ext, R_ext)
        share = ki / (ki + ke)
        print(f"interoceptive volatility Q = {Q:4.2f}: gain on body {ki:.2f}, on world {ke:.2f}, "
              f"share of updating on the body {share:.0%}")
    qq = np.logspace(-2.5, 0.7, 200)
    share = steady_gain(qq, R_int) / (steady_gain(qq, R_int) + steady_gain(Q_ext, R_ext))
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.semilogx(qq, share)
    ax.axhline(0.5, color="k", lw=0.5)
    ax.set(xlabel="interoceptive volatility Q", ylabel="share of updating on body signals",
           title="Precision moves to the body when the body becomes unpredictable")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
