"""Level 1 - Sperling's partial report, the experiment behind "overflow".
Status: [Established] (labels as in the README's label table).

A 3 x 4 array of letters is flashed. Asked to report all of them, people get
about 4.5. Cued by a tone to report one row, they get about 3 of 4 when the
cue comes immediately, which implies about 9 of 12 letters were available
for a moment (Sperling 1960). The toy models an iconic store that decays
(tau = 0.3 s) feeding a limited reporting stage (capacity 4.5 items) and
reproduces the partial-report advantage and its loss with cue delay. Block
(2007) reads the gap as phenomenal consciousness overflowing access.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def trial(delay, partial, gen, tau=0.3, cap=4.5, n_rows=3, per_row=4):
    avail = gen.random((n_rows, per_row)) < (0.8 * np.exp(-delay / tau) + 0.375 * (1 - np.exp(-delay / tau)))
    if partial:
        row = gen.integers(n_rows)
        return min(avail[row].sum(), cap) * n_rows          # Sperling's estimate of available letters
    k = int(cap) + (gen.random() < cap - int(cap))
    return min(avail.sum(), k)


def main(quick=False):
    gen = rng(61)
    n = 500 if quick else 5000
    delays = [0.0, 0.15, 0.3, 0.5, 1.0]
    whole = np.mean([trial(0.0, False, gen) for _ in range(n)])
    print(f"whole report: {whole:.1f} letters of 12")
    est = []
    for d in delays:
        est.append(np.mean([trial(d, True, gen) for _ in range(n)]))
        print(f"partial report, cue delay {d:.2f} s: about {est[-1]:.1f} letters available")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(delays, est, "o-", label="partial report (estimated available)")
    ax.axhline(whole, color="r", ls="--", label="whole report")
    ax.set(xlabel="cue delay (s)", ylabel="letters", ylim=(0, 12), title="Iconic memory and overflow")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
