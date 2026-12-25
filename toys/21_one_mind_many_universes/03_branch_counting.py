"""Level 3 - if one consciousness is received equally by every Everett branch, what would we see?
Status: [Speculative] (labels as in the README's label table).

A biased quantum coin (probability p = 0.2 of "up") is measured N times. In
the Everett picture every sequence of outcomes is a branch. Two ways a single
fundamental consciousness could be "received" across branches:

  * equally, once per branch (branch counting): a typical experience is a
    uniformly chosen branch;
  * in proportion to the Born weight p^k (1 - p)^(N - k) of the branch.

The toy computes, for each rule, the chance that an experience records a
frequency of "up" within 0.03 of 0.2 (what laboratories see) and within 0.03
of 0.5. Branch counting predicts that almost every experience sees about
50 %, which every quantum experiment contradicts. A reception rule must
weight branches by the Born measure, as Albert and Loewer's many-minds view
(1988) already assumed. That is a constraint the hypothesis has to accept,
not a prediction it makes.
"""
import os
import sys
from math import lgamma, log

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

P = 0.2


def log_binom(n, k):
    return lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)


def window_prob(N, centre, half, rule):
    ks = [k for k in range(N + 1) if abs(k / N - centre) <= half]
    if rule == "count":
        logs = [log_binom(N, k) - N * log(2) for k in ks]
    else:
        logs = [log_binom(N, k) + k * log(P) + (N - k) * log(1 - P) for k in ks]
    if not logs:
        return 0.0
    m = max(logs)
    return float(np.exp(m) * np.exp(np.array(logs) - m).sum())


def main(quick=False):
    Ns = [10, 100, 1000] if quick else [10, 30, 100, 300, 1000, 3000]
    print(f"{'N':>5s} {'count: near 0.2':>16s} {'count: near 0.5':>16s} {'Born: near 0.2':>15s} {'Born: near 0.5':>15s}")
    rows = []
    for N in Ns:
        r = [window_prob(N, 0.2, 0.03, "count"), window_prob(N, 0.5, 0.03, "count"),
             window_prob(N, 0.2, 0.03, "born"), window_prob(N, 0.5, 0.03, "born")]
        rows.append(r)
        print(f"{N:5d} {r[0]:16.3g} {r[1]:16.3g} {r[2]:15.3g} {r[3]:15.3g}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    N = 1000
    k = np.arange(N + 1)
    lb = np.array([log_binom(N, int(i)) for i in k])
    ax.plot(k / N, np.exp(lb - N * np.log(2)) * N, label="equal reception per branch")
    ax.plot(k / N, np.exp(lb + k * np.log(P) + (N - k) * np.log(1 - P)) * N, label="Born-weighted reception")
    ax.axvline(P, color="k", lw=0.6, ls="--")
    ax.set(xlabel="frequency of 'up' recorded in an experience (N = 1000)", ylabel="density",
           title="Only Born-weighted reception matches experiments")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
