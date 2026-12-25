"""Level 4 - local recurrence versus global ignition: where RPT and GNW part company.
Status: [Contested] (labels as in the README's label table).

A local sensory loop with recurrent weight w_l = 0.6 amplifies its input in a
graded way: L = s / (1 - w_l). It feeds section 5's workspace unit,
tau dx/dt = -x + S(x + a L - 0.5), S(z) = 1/(1 + exp(-z/0.08)), which is bistable
and ignites only when its input passes the fold at +0.225. Recurrent
processing theory says local recurrence above a modest level is enough for
phenomenal experience; GNW says only ignition makes a content conscious.
The toy finds the band of stimulus strengths where the local loop is
strongly active but the workspace has not ignited: the cases on which the
two theories give opposite verdicts, and which no-report designs target.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def S(z, T=0.08):
    return 1 / (1 + np.exp(-z / T))


def local(s, wl=0.6):
    return s / (1 - wl)


def ignites(Lv, a=0.3, steps=4000, dt=0.05):
    x = 0.0
    for _ in range(steps):
        x += dt * (-x + S(x + a * Lv - 0.5))
    return x


def main(quick=False):
    ss = np.linspace(0, 1.2, 61 if quick else 241)
    L = local(ss)
    X = np.array([ignites(v) for v in L])
    local_thr = 0.5                         # RPT: "substantial local recurrence"
    rpt = L > local_thr
    gnw = X > 0.5
    band = ss[rpt & ~gnw]
    print(f"local loop gain 1/(1 - w_l) = {1 / (1 - 0.6):.1f}")
    print(f"RPT verdict 'conscious' from s = {ss[np.argmax(rpt)]:.3f}; GNW ignition from s = {ss[np.argmax(gnw)]:.3f}")
    print(f"the theories disagree for {band.min():.3f} <= s <= {band.max():.3f}, "
          f"{100 * len(band) / len(ss):.0f} % of the stimulus range shown")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(ss, L / L.max(), label="local recurrent activity (normalised)")
    ax.plot(ss, X, label="workspace x (ignited near 1)")
    ax.axvspan(band.min(), band.max(), color="tab:orange", alpha=0.2, label="RPT yes, GNW no")
    ax.set(xlabel="stimulus strength s", ylabel="activity", title="Graded local loop, all-or-none workspace")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
