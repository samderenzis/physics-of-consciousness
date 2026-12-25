"""Level 1 - the feedforward sweep and the recurrent modulation that follows it.
Status: [Established] (labels as in the README's label table).

Two rate units stand for a patch of V1 and a higher visual area. A stimulus
reaches V1 at 40 ms. The higher area responds more to a texture "figure"
than to background, and feeds back to V1 with gain g. Conduction takes
10 ms each way (typical cortico-cortical delays, chosen, not fitted).
With feedback off (g = 0) V1 answers figure and background alike: the
feedforward sweep. With feedback on, the V1 response to the figure grows
after a delay: the figure-ground modulation Lamme (1995) recorded in macaque
V1, 30 to 40 ms after the response began. The physiology is Established;
that this late, recurrent part is what experience needs is section 26's
Contested claim.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

DT = 0.5  # ms


def run(g, figure, t_end=300.0, tau=10.0, d_ff=10.0, d_fb=10.0, onset=40.0):
    n = int(t_end / DT)
    t = np.arange(n) * DT
    v1, hi = np.zeros(n), np.zeros(n)
    w_hi = 1.0 if figure else 0.4          # the higher area prefers the figure
    kff, kfb = int(d_ff / DT), int(d_fb / DT)
    for i in range(1, n):
        inp = 1.0 if t[i] >= onset else 0.0
        fb = hi[i - kfb] if i >= kfb else 0.0
        ff = v1[i - kff] if i >= kff else 0.0
        v1[i] = v1[i - 1] + DT / tau * (-v1[i - 1] + inp + g * fb)
        hi[i] = hi[i - 1] + DT / tau * (-hi[i - 1] + w_hi * ff)
    return t, v1, hi


def onset_time(t, y, frac=0.1):
    idx = np.argmax(y > frac * y.max())
    return t[idx]


def main(quick=False):
    fig, ax = plt.subplots(figsize=(7, 4))
    for g, st in [(0.0, ":"), (0.6, "-")]:
        t, vf, _ = run(g, True)
        _, vg, _ = run(g, False)
        ax.plot(t, vf, st, color="tab:red", label=f"figure, feedback g = {g}")
        ax.plot(t, vg, st, color="tab:blue", label=f"background, g = {g}")
        mod = vf - vg
        r_on = onset_time(t, vf)
        if mod.max() > 1e-6:
            m_on = onset_time(t, mod)
            print(f"g = {g}: V1 response onset {r_on:.1f} ms; figure-ground modulation onset {m_on:.1f} ms "
                  f"({m_on - r_on:.1f} ms later); modulation {100 * mod[-1] / vg[-1]:.0f} % at 300 ms")
        else:
            print(f"g = {g}: V1 response onset {r_on:.1f} ms; no figure-ground modulation (feedforward only)")
    ax.set(xlabel="time (ms)", ylabel="V1 rate (arbitrary units)",
           title="Feedforward sweep, then recurrent figure-ground modulation")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
