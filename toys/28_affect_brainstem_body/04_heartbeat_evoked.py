"""Level 4 - the heartbeat-evoked response and whether it predicts seeing.
Status: [Contested] (labels as in the README's label table).

Park et al. (2014) reported that the brain's response to each heartbeat
(the heartbeat-evoked response, HER), measured just before a faint grating,
was larger on trials where the grating was then detected. The toy simulates
EEG epochs time-locked to heartbeats: a small HER (amplitude a, here 0.5
microvolts against 10 microvolts of background noise) that is larger by a
fraction delta on hit trials. Averaging N trials shrinks the noise as
1/sqrt(N). It reports how many trials a single participant needs for 80 % power
to detect the hit-minus-miss difference, which is why
such effects are usually tested across a group rather than one person.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

FS = 250
T = np.arange(-0.1, 0.6, 1 / FS)
A, NOISE = 0.5, 10.0


def her_shape():
    return np.exp(-((T - 0.3) ** 2) / (2 * 0.05**2))


def epochs(n, delta, g):
    return (A * (1 + delta)) * her_shape() + g.normal(0, NOISE, (n, T.size))


def trials_needed(delta, z=2.8):  # 1.96 + 0.84: two-sided 5 %, 80 % power
    # difference of window means; window 0.25-0.35 s has about 25 samples, noise averaged within it
    w = (T > 0.25) & (T < 0.35)
    sig = A * delta * her_shape()[w].mean()
    se_one = NOISE / np.sqrt(w.sum())
    # two groups of n/2 each: se of difference = se_one * sqrt(2/(n/2)) = 2 se_one / sqrt(n)
    return int(np.ceil((z * 2 * se_one / sig) ** 2))


def main(quick=False):
    g = rng(2804)
    w = (T > 0.25) & (T < 0.35)
    for delta in [0.2, 0.5, 1.0]:
        n = trials_needed(delta)
        sims = 50 if quick else 400
        hits = 0
        for _ in range(sims):
            a = epochs(n // 2, delta, g)[:, w].mean()
            b = epochs(n // 2, 0.0, g)[:, w].mean()
            se = NOISE / np.sqrt(w.sum()) * np.sqrt(4 / n)
            hits += (a - b) / se > 1.96
        print(f"HER larger by {delta:.0%} on hit trials: about {n} trials in one person for 80 % power; "
              f"simulated power {hits / sims:.2f}")
    avg = epochs(400, 0.0, g).mean(0)
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(T * 1000, avg, color="tab:gray", label="average of 400 epochs")
    ax.plot(T * 1000, A * her_shape(), "k", label="true HER")
    ax.set(xlabel="ms after the R-peak", ylabel="microvolts", title="A heartbeat-evoked response under noise")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
