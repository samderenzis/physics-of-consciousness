"""Level 2 - REBUS: relaxed high-level priors let evidence revise a stuck belief.
Status: [Contested] (labels as in the README's label table).

Carhart-Harris and Friston (2019) propose that psychedelics reduce the
precision (confidence) of high-level priors ("relaxed beliefs under
psychedelics", REBUS). In a Gaussian update the posterior mean is
mu_post = (pi_prior * mu_prior + pi_data * x) / (pi_prior + pi_data),
so lowering pi_prior lets the same evidence move the belief further. Here a
prior belief sits at 0 while the evidence keeps saying 3; after each trial the
long-term prior moves a fraction eta of the way toward that trial's
posterior. The toy counts trials until the prior has revised halfway during
a 40-trial session at a given prior precision, then restores normal
precision (8) for 40 more trials. Nothing pulls the belief back, so what
changed in the session stays, and slow learning carries on from there. That
is the therapeutic claim in miniature: the drug's effect on precision is
temporary, the belief it lets change is not. Whether real beliefs behave
this way is the open question.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

ETA, PI_DATA, TRUTH = 0.05, 1.0, 3.0


def run(pi_prior_session, n_session=40, n_after=40, g=None):
    g = g if g is not None else rng(2902)
    mu = 0.0
    trace = []
    for t in range(n_session + n_after):
        pi_p = pi_prior_session if t < n_session else 8.0      # precision restored afterwards
        x = TRUTH + g.normal(0, 1)
        post = (pi_p * mu + PI_DATA * x) / (pi_p + PI_DATA)
        mu += ETA * (post - mu)
        trace.append(mu)
    return np.array(trace)


def main(quick=False):
    rows = []
    for pi in [8.0, 2.0, 0.5, 0.125]:
        tr = run(pi)
        half = np.argmax(tr >= TRUTH / 2)
        half = int(half) + 1 if tr.max() >= TRUTH / 2 else None
        rows.append((pi, tr))
        print(f"prior precision {pi:5.3f}: prior after the 40-trial session {tr[39]:.2f}, "
              f"halfway after {half if half else 'more than 80'} trials, "
              f"40 trials after precision is restored {tr[-1]:.2f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    for pi, tr in rows:
        ax.plot(tr, label=f"prior precision {pi:g}")
    ax.axvline(40, color="k", lw=0.5)
    ax.axhline(TRUTH, color="k", ls=":", lw=0.8)
    ax.set(xlabel="trial (precision restored after trial 40)", ylabel="long-term belief",
           title="Lower prior precision lets evidence revise the belief")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
