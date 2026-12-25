"""Level 5 - the readiness potential from noise: Libet's anomaly and Schurger's model.
Status: [Contested] (labels as in the README's label table).

ESTABLISHED NEUROSCIENCE, reinterpreted. Libet et al. (1983) found that
the readiness potential (RP), a slow negative ramp in scalp EEG, starts
about half a second or more before a self-paced movement, while people
report the urge to move (W) only about 200 ms before it. Soon et al.
(2008) decoded a left/right choice from brain activity seconds earlier,
at about 60 % accuracy. This was read as the brain deciding before the
mind. Schurger, Sitt & Dehaene (2012, PNAS 109, E2904) proposed instead
that a leaky stochastic accumulator
    dx = (I - k x) dt + c dW,     movement when x first crosses theta,
produces the ramp only because trials are AVERAGED BACKWARD from the
crossing: the noise that happened to push x up is what the average shows.
The toy
  * simulates the accumulator (parameters illustrative, in the range
    Schurger used) and back-averages it from each crossing: a ramp appears
    with no decision before the crossing;
  * runs a two-choice version (two accumulators, first to cross wins) and
    measures how well the choice can be predicted from the accumulators'
    difference at each time before the movement.
No physics anomaly is involved. It matters here because the readiness
potential is often cited as consciousness lagging behind or being
outside physical causation, and it is not evidence of either.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, rng  # noqa: E402

DT, I, K, C, THETA = 0.001, 0.11, 0.5, 0.1, 0.235


def simulate(g, trials, tmax=30.0, n_acc=1):
    """Vectorised over trials; keeps a ring buffer of the last 3 s for each trial."""
    steps = int(tmax / DT)
    win = int(3.0 / DT)
    x = np.zeros((trials, n_acc))
    ring = np.zeros((win + 1, trials, n_acc))
    alive = np.ones(trials, bool)
    segs, choice, wait = [], [], []
    for s in range(steps):
        x[alive] += (I - K * x[alive]) * DT + C * np.sqrt(DT) * g.normal(size=(alive.sum(), n_acc))
        ring[s % (win + 1)] = x
        hit = alive & (x.max(1) >= THETA)
        if hit.any():
            for tr in np.nonzero(hit)[0]:
                if s >= win:
                    order = [(s - win + q) % (win + 1) for q in range(win + 1)]
                    segs.append(ring[order, tr, :])
                    choice.append(int(np.argmax(x[tr])))
                    wait.append(s * DT)
            alive &= ~hit
        if not alive.any():
            break
    return np.array(segs), np.array(choice), np.array(wait)


def main(quick=False):
    g = rng(1983)
    segs, _, wait = simulate(g, 150 if quick else 600)
    ramp = segs[:, :, 0].mean(0)
    t = np.arange(-len(ramp) + 1, 1) * DT
    base = ramp[: int(0.5 / DT)].mean()
    rel = (ramp - base) / (ramp[-1] - base)
    onset = t[np.argmax(rel > 0.1)]
    print(f"single accumulator: {len(segs)} movements, median wait {np.median(wait):.1f} s")
    print(f"back-averaged trace rises from baseline {base:.3f} to threshold {THETA}; "
          f"it reaches 10 % of the rise {-onset * 1000:.0f} ms before movement")
    print("the slow ramp is produced by back-averaging noise to a threshold; no earlier decision is in the model")
    segs2, ch, _ = simulate(g, 200 if quick else 800, n_acc=2)
    diff = segs2[:, :, 1] - segs2[:, :, 0]
    acc = []
    for lead in (2.0, 1.0, 0.5, 0.2, 0.05):
        i = len(t) - 1 - int(lead / DT)
        pred = (diff[:, i] > 0).astype(int)
        acc.append((lead, np.mean(pred == ch)))
    print("two-choice version, predicting the choice from which accumulator is ahead:")
    print("  " + ", ".join(f"{l:.2f} s before: {a:.0%}" for l, a in acc))
    print("prediction well above chance seconds ahead, from noise alone; Soon et al. reported about 60 %")
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    for s in segs[:15, :, 0]:
        ax[0].plot(t, s, lw=0.5, alpha=0.5)
    ax[0].plot(t, ramp, "k", lw=2, label="back-averaged ('readiness potential')")
    ax[0].axhline(THETA, color="r", ls=":", label="threshold")
    ax[0].set(xlabel="time before movement (s)", ylabel="accumulator x", title="A ramp from noise")
    ax[0].legend(fontsize=8)
    ax[1].plot([a[0] for a in acc], [a[1] for a in acc], "o-")
    ax[1].axhline(0.5, color="k", lw=0.8)
    ax[1].invert_xaxis()
    ax[1].set(xlabel="seconds before movement", ylabel="choice predicted correctly",
              title="Early 'decoding' without an early decision")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
