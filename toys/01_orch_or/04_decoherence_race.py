"""Level 4 - the race between objective reduction and environmental decoherence.
Status: [Speculative] (labels as in the README's label table).

A superposition reaches Orch OR only if it survives decoherence for tau_OR.
With exponential decoherence of mean tau_D the survival chance is
exp(-tau_OR / tau_D). The plot sweeps tau_D across the published estimates:
Tegmark (2000) 1e-20..1e-13 s and Hagan, Hameroff & Tuszynski (2002) 1e-5..1e-4 s,
and checks the formula with a Monte Carlo run.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def main(quick=False):
    gen = rng(2)
    tau_or = 0.025
    tau_d = np.logspace(-21, 1, 200)
    p = np.exp(-tau_or / tau_d)
    n = 2000 if quick else 20000
    for td in [1e-13, 1e-4, 1e-2, 1.0]:
        mc = (gen.exponential(td, n) > tau_or).mean()
        print(f"tau_D = {td:7.0e} s: P(OR first) = {np.exp(-tau_or/td):.3e} (Monte Carlo {mc:.3e})")
    print("Even at Hagan et al.'s 1e-4 s, P(OR first) = exp(-250): an isolated 25 ms OR needs"
          " protection mechanisms the toy does not have, or many parallel attempts.")
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.semilogx(tau_d, p, color="k")
    ax.axvspan(1e-20, 1e-13, color="tab:red", alpha=0.2, label="Tegmark 2000")
    ax.axvspan(1e-5, 1e-4, color="tab:green", alpha=0.25, label="Hagan et al. 2002")
    ax.axvline(tau_or, ls="--", color="gray", label="tau_OR = 25 ms")
    ax.set(xlabel="decoherence time tau_D (s)", ylabel="P(reduction before decoherence)",
           title="Orch OR vs decoherence")
    ax.legend(loc="center left")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
