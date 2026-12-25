"""Level 2 - backward masking cuts recurrence, not the feedforward sweep.
Status: [Contested] (labels as in the README's label table).

A 20 ms target drives a V1 target channel; a mask arriving at onset
asynchrony SOA drives a mask channel that inhibits the target channel.
A higher area receives the target channel 10 ms later and feeds it back,
building a recurrent loop (feedback gain 1.6, saturating V1 rate,
higher-area time constant 30 ms; chosen, not fitted). The feedforward peak of the target channel is
reached before any mask arrives, so it hardly changes with SOA. The loop,
which needs the target channel to stay active, is cut when the mask lands
inside the recurrent window. Visibility is read from the peak of the
recurrent loop through a sigmoid. Fahrenfort, Scholte & Lamme (2007) found
this pattern in human EEG: masked, unseen targets kept their early
feedforward signals and lost the later recurrent ones. That masking acts
only this way is Contested; lateral inhibition accounts exist.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

DT = 0.5


def trial(soa, t_end=400.0, tau=10.0, d=10.0, g=1.6, k_mask=4.0, tau_h=30.0):
    n = int(t_end / DT)
    t = np.arange(n) * DT
    tg, mk, hi = np.zeros(n), np.zeros(n), np.zeros(n)
    kd = int(d / DT)
    for i in range(1, n):
        it = 1.0 if 0 <= t[i] < 20 else 0.0
        im = 1.0 if (soa is not None and soa <= t[i] < soa + 60) else 0.0
        fb = hi[i - kd] if i >= kd else 0.0
        ff = tg[i - kd] if i >= kd else 0.0
        drive = it + g * fb - k_mask * mk[i - 1]
        tg[i] = tg[i - 1] + DT / tau * (-tg[i - 1] + np.tanh(max(0.0, drive)))
        mk[i] = mk[i - 1] + DT / tau * (-mk[i - 1] + im)
        hi[i] = hi[i - 1] + DT / tau_h * (-hi[i - 1] + ff)
    early = tg[t < 40].max()
    return early, hi.max(), t, tg, hi


def visibility(loop_peak, theta=0.45, s=0.05):
    return 1 / (1 + np.exp(-(loop_peak - theta) / s))


def main(quick=False):
    soas = np.arange(20, 161, 10 if quick else 5)
    _, base_loop, *_ = trial(None)
    early, vis = [], []
    for s in soas:
        e, lp, *_ = trial(float(s))
        early.append(e)
        vis.append(visibility(lp))
    early, vis = np.array(early), np.array(vis)
    print(f"no mask: recurrent loop peak {base_loop:.2f}, visibility {visibility(base_loop):.2f}")
    for s in [20, 40, 60, 80, 100, 140]:
        j = np.argmin(abs(soas - s))
        print(f"SOA {s:3d} ms: feedforward peak {early[j]:.3f}, visibility {vis[j]:.2f}")
    half = soas[np.argmax(vis > 0.5)]
    print(f"visibility crosses 50 % at SOA = {half} ms; the feedforward peak varies by "
          f"{100 * (early.max() - early.min()) / early.max():.1f} % over the whole range")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(soas, early / early.max(), "o-", label="feedforward peak (normalised)")
    ax.plot(soas, vis, "s-", label="visibility (recurrent loop)")
    ax.set(xlabel="mask onset asynchrony SOA (ms)", ylabel="relative value",
           title="Masking removes recurrence, leaves the sweep")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
