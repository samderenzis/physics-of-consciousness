"""Level 2 - a hidden property either leaves a trace or makes no difference.
Status: [Established] (labels as in the README's label table).

Suppose behaviour y depends on the observed state x (what brain recordings
and self-reports capture) and possibly on a hidden property h:
y = f(x) + eps * h + noise. If eps = 0 the hidden property is
observationally idle: no experiment can find it, and no experiment can show
it is absent. If eps > 0 it leaves a trace: after removing everything x
explains, the residuals carry a component that a second measurement of the
same hidden property can pick up.

The toy simulates two behaviours y1, y2 that share the hidden h but are
otherwise independent given x, removes the part x explains, and tests the
correlation of the residuals. It prints the sample size needed to detect a
hidden coupling eps at 5 % false alarm with 80 % power, which grows as
1/eps^4 for a shared trace (the residual correlation is about eps^2), and
checks that with eps = 0 the false-alarm rate stays at 5 %.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402
from math import sqrt  # noqa: E402

Z_ALPHA = 1.959964
Z_BETA = 0.841621


def simulate(n, eps, g):
    x = g.normal(size=n)
    h = g.normal(size=n)
    y1 = np.tanh(x) + eps * h + g.normal(size=n)
    y2 = 0.5 * x + eps * h + g.normal(size=n)
    # remove what x explains (here the true f; in practice a fitted model)
    r1 = y1 - np.tanh(x)
    r2 = y2 - 0.5 * x
    return np.corrcoef(r1, r2)[0, 1]


def detects(n, eps, g):
    r = simulate(n, eps, g)
    z = np.arctanh(r) * sqrt(n - 3)
    return abs(z) > Z_ALPHA


def n_needed(eps):
    rho = eps**2 / (1 + eps**2)
    return int(np.ceil(((Z_ALPHA + Z_BETA) / np.arctanh(rho)) ** 2 + 3))


def main(quick=False):
    g = rng(2402)
    reps = 200 if quick else 1000
    print(f"{'eps':>6s} {'residual corr':>14s} {'n for 80% power':>16s} {'simulated power at that n':>27s}")
    for eps in (0.5, 0.3, 0.2, 0.1):
        n = n_needed(eps)
        power = np.mean([detects(n, eps, g) for _ in range(reps if n < 20000 else reps // 4)])
        print(f"{eps:6.2f} {eps**2 / (1 + eps**2):14.4f} {n:16d} {power:27.2f}")
    fa = np.mean([detects(2000, 0.0, g) for _ in range(reps)])
    print(f"eps = 0 (hidden property with no effect): false-alarm rate {fa:.3f} at n = 2000; "
          "no sample size ever finds it")
    print(f"Detecting eps = 0.05 would need about {n_needed(0.05):,} paired measurements")

    fig, ax = plt.subplots(figsize=(6, 4))
    eps = np.logspace(-2, 0, 100)
    ax.loglog(eps, [n_needed(e) for e in eps])
    ax.set(xlabel="hidden coupling eps", ylabel="paired measurements needed",
           title="The fainter the trace, the bigger the study (~1/eps^4)")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
