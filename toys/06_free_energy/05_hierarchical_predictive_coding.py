"""Level 5 - two-level predictive coding tracking a world that changes.
Status: [Contested] (labels as in the README's label table).

Level 1 estimates a hidden signal x_t from noisy samples; level 2 estimates
the volatility (how fast x drifts), which sets level 1's learning rate.
This is a minimal hierarchical Gaussian filter in the spirit of Mathys et
al. 2011: a jump in the world raises prediction errors, level 2 raises its
volatility estimate, level 1 learns faster, and both relax once the world
is stable. Prediction-error size is printed before and after change points.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def main(quick=False):
    gen = rng(24)
    n = 400 if quick else 1200
    x = np.zeros(n)
    jumps = np.arange(n // 4, n, n // 4)
    for k in range(1, n):
        x[k] = x[k - 1] + (3.0 * gen.choice([-1, 1]) if k in jumps else 0.0)
    obs = x + gen.normal(0, 0.5, size=n)
    mu1, s1, mu2 = 0.0, 1.0, np.log(0.01)
    noise_var, kappa = 0.25, 0.5
    m1, m2, pe = [], [], []
    for o in obs:
        s1_pred = s1 + np.exp(mu2)            # predicted variance includes volatility
        k_gain = s1_pred / (s1_pred + noise_var)
        delta = o - mu1
        mu1 += k_gain * delta
        s1 = (1 - k_gain) * s1_pred
        vol_pe = (delta**2) / (s1_pred + noise_var) - 1    # volatility prediction error
        mu2 += kappa * 0.1 * vol_pe
        mu2 = np.clip(mu2, np.log(1e-4), np.log(10))
        m1.append(mu1)
        m2.append(mu2)
        pe.append(abs(delta))
    pe = np.array(pe)
    for j in jumps:
        print(f"change at t={j:4d}: |PE| before {pe[j-20:j].mean():.2f}, just after {pe[j:j+5].mean():.2f}, "
              f"volatility estimate rises to {np.exp(max(m2[j:j+20])):.3f}")
    fig, ax = plt.subplots(2, 1, figsize=(8, 5), sharex=True)
    ax[0].plot(obs, ".", ms=2, alpha=0.4, label="observations")
    ax[0].plot(x, "k", label="true signal")
    ax[0].plot(m1, "r", label="level-1 estimate")
    ax[0].legend(fontsize=8)
    ax[1].plot(np.exp(m2))
    ax[1].set(xlabel="time step", ylabel="volatility estimate")
    ax[0].set(title="Hierarchical predictive coding")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
