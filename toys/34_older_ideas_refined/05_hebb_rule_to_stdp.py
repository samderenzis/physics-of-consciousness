"""Level 5 - Hebb's rule, refined by the window that was measured fifty years later.
Status: [Established] for the measured timing window; [Proposed here] for the simulation and
the reach it implies.

Donald Hebb proposed in 1949 that when one cell repeatedly takes part in firing
another, the connection between them strengthens. It is the most successful
guess in the history of the subject, and as written it cannot work. The order of
firing is only implied, by the words about taking part, and the usual reading
counts any near-coincidence the same; and it has no way down, so connections
can only grow. A network built from it saturates.

What fixed it was a measurement. Bi and Poo reported in 1998 that in cultured
hippocampal neurons the sign depends on order: potentiation when the
postsynaptic cell spikes within about 20 ms after the presynaptic one,
depression when it spikes within about 20 ms before. They also found that
potentiation appeared only at synapses of relatively low initial strength, and
concluded that "Hebb's rule may need to incorporate a quantitative
consideration of spike timing that reflects the narrow and asymmetric window".

This toy runs Hebb's rule as he wrote it against the rule as it was measured,
on the same spike trains, and then takes the 20 ms seriously as a physical
number: a window that narrow, crossed at a nerve's own speed, sets a distance.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402

WINDOW = 0.020             # s, the measured half-window either side of coincidence
TAU = 0.020                # s, the exponential constant of that window
A_PLUS = 0.0045            # potentiation step at a weak synapse
A_MINUS = 0.0045           # depression step at a strong one
POST_RATE = 10.0           # Hz, the postsynaptic cell, held fixed to isolate the rule
PRE_RATE = 10.0            # Hz, each input
DURATION = 200.0           # s of simulated time
LAG = 0.005                # s, the lead a correlated input takes over the post spike
W_START = 0.35             # starting weight, as a fraction of the maximum
BRAIN_LENGTH = 0.17        # m, front to back, the usual order
SLOW_V = 1.31              # m/s, the slowest measured conduction velocity (section 5)
FAST_V = 12.92             # m/s, the fastest measured conduction velocity (section 5)


def trains(correlation, duration, post_times):
    """Pre-synaptic spikes, a given fraction of them locked ahead of the post cell."""
    n_total = int(PRE_RATE * duration)
    n_locked = int(round(correlation * n_total))
    n_locked = min(n_locked, len(post_times))
    # Offsets keep these draws independent of the postsynaptic train, which uses rng().
    locked = post_times[rng(1).choice(len(post_times), n_locked, replace=False)] - LAG
    free = rng(2).uniform(0.0, duration, n_total - n_locked)
    return np.sort(np.concatenate([locked, free]))


def pair_offsets(pre, post):
    """Every pre-post offset inside the window, as post time minus pre time."""
    out = []
    lo = np.searchsorted(pre, post - WINDOW, side="left")
    hi = np.searchsorted(pre, post + WINDOW, side="right")
    for t, a, b in zip(post, lo, hi):
        if b > a:
            out.append(t - pre[a:b])
    return np.concatenate(out) if out else np.zeros(0)


def hebb_as_written(offsets):
    """Any near-coincidence strengthens, whatever the order, with no ceiling."""
    return W_START + A_PLUS * len(offsets)


def hebb_as_measured(offsets):
    """The measured window: sign from the order, size from the current strength."""
    w = W_START
    for dt in offsets:
        if dt > 0:
            w += A_PLUS * np.exp(-dt / TAU) * (1.0 - w)
        else:
            w -= A_MINUS * np.exp(dt / TAU) * w
    return w


def run_block(duration):
    post = np.sort(rng().uniform(0.0, duration, int(POST_RATE * duration)))
    cors = np.array([0.0, 0.05, 0.1, 0.2, 0.4, 0.8])
    print(f"the same spike trains under both rules, {duration:.0f} s at {PRE_RATE:.0f} Hz")
    print(f"{'input locked to post':>21s} {'as Hebb wrote it':>18s} {'as measured':>13s}")
    written, measured = [], []
    for c in cors:
        pre = trains(c, duration, post)
        off = pair_offsets(pre, post)
        w1, w2 = hebb_as_written(off), hebb_as_measured(off)
        written.append(w1)
        measured.append(w2)
        print(f"{f'{c * 100:.0f} per cent':>21s} {w1:18.2f} {w2:13.3f}")
    print(f"  Hebb's rule as written grows even at nothing locked, because an unordered")
    print(f"  coincidence counts as much as an ordered one and nothing pulls back:"
          f" it reaches {written[0]:.2f}")
    print(f"  the measured rule drifts from its starting weight of {W_START:.2f} to"
          f" {measured[0]:.3f} when nothing")
    print(f"  is locked, and climbs with the locked fraction to {measured[-1]:.3f},"
          f" and it cannot pass 1")
    assert written[0] - W_START > 5 * abs(measured[0] - W_START), "the unrefined rule should grow without correlation"
    assert measured[-1] < 1.0, "the measured rule should stay bounded"
    assert measured[-1] > measured[0], "the measured rule should still learn correlation"
    return cors, np.array(written), np.array(measured)


def no_fixed_point(duration):
    """Double the running time and see which rule notices."""
    print(f"\nthe same test run for twice as long, {duration:.0f} s against"
          f" {duration * 2:.0f} s, at nothing locked")
    vals = {}
    for d in (duration, duration * 2):
        post = np.sort(rng().uniform(0.0, d, int(POST_RATE * d)))
        off = pair_offsets(trains(0.0, d, post), post)
        vals[d] = (hebb_as_written(off), hebb_as_measured(off))
        print(f"  {d:5.0f} s   as written {vals[d][0]:8.2f}   as measured {vals[d][1]:.3f}")
    r_w = (vals[duration * 2][0] - W_START) / max(vals[duration][0] - W_START, 1e-12)
    print(f"  the written rule's gain doubles with the time, a factor of {r_w:.2f}, so it has")
    per_s = (vals[duration * 2][0] - W_START) / (duration * 2)
    print(f"  no fixed point: run it for an hour and it is near {per_s * 3600:.0f}, for a day near"
          f" {round(per_s * 86400, -2):,.0f},")
    print("  and every synapse in the network ends up at the ceiling together")
    r_m = vals[duration * 2][1] / vals[duration][1]
    print(f"  the measured rule does not grow with the time at all: a factor of {r_m:.2f}"
          f" against")
    print(f"  the written rule's {r_w:.2f}, so it has a fixed point and the written rule has none.")
    print("  On uncorrelated spikes its two halves cancel at half strength, so weights drift")
    print("  there and stay, which is the stability Hebb's version lacked")
    assert r_m < 1.2, r_m
    assert 1.6 < r_w < 2.4, "the written rule's gain should scale with the running time"
    assert abs(vals[duration * 2][1] - vals[duration][1]) < 0.15
    return vals


def reach_block():
    """What a 20 ms window means as a distance, at measured conduction speeds."""
    print(f"\nwhat the {WINDOW * 1e3:.0f} ms window is worth as a distance")
    print(f"{'fibre':>22s} {'speed':>9s} {'reach':>10s} {'of a brain':>12s}")
    for name, v in (("slowest measured", SLOW_V), ("fastest measured", FAST_V)):
        d = v * WINDOW
        print(f"{name:>22s} {f'{v:.2f} m/s':>9s} {f'{d * 100:.1f} cm':>10s}"
              f" {d / BRAIN_LENGTH * 100:11.0f} %")
    print(f"  so on the slowest fibres a Hebbian pair has to sit within"
          f" {SLOW_V * WINDOW * 100:.1f} cm of each other,")
    print(f"  and on the fastest it can span {FAST_V * WINDOW / BRAIN_LENGTH:.1f} brain lengths")
    print("  that is a prediction, not an assumption: which pairs of regions can learn by")
    print("  timing at all is set by how fast the axon between them conducts, and the two")
    print("  measured extremes differ by a factor of ten in reach")
    print("  it also says what long-range association needs. A connection longer than the")
    print("  reach of its own fibre cannot be learned this way, so either the fibre is fast")
    print("  and myelinated or the learning is not Hebbian, and which it is can be looked at")
    assert SLOW_V * WINDOW < BRAIN_LENGTH < FAST_V * WINDOW
    return SLOW_V * WINDOW, FAST_V * WINDOW


def main(quick=False):
    print(toy_title(__file__))
    dur = 40.0 if quick else DURATION
    cors, written, measured = run_block(dur)
    no_fixed_point(dur)
    reach_block()

    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.0, 4.2))
    ax.plot(cors * 100, written, "o-", color="indianred", label="as Hebb wrote it")
    ax.plot(cors * 100, measured, "o-", color="steelblue", label="as Bi and Poo measured it")
    ax.axhline(1.0, color="grey", lw=0.8, ls=":", label="the measured ceiling")
    ax.set(yscale="log", xlabel="per cent of input locked ahead of the post cell",
           ylabel="weight after the run",
           title="One rule saturates, the other learns")
    ax.legend(fontsize=8)

    dts = np.linspace(-3 * TAU, 3 * TAU, 200 if quick else 800)
    curve = np.where(dts > 0, A_PLUS * np.exp(-dts / TAU), -A_MINUS * np.exp(dts / TAU))
    bx.plot(dts * 1e3, curve, color="seagreen")
    bx.axhline(0.0, color="black", lw=0.8)
    bx.axvspan(-WINDOW * 1e3, 0, color="indianred", alpha=0.12, label="post leads: weaker")
    bx.axvspan(0, WINDOW * 1e3, color="steelblue", alpha=0.12, label="post follows: stronger")
    bx.set(xlabel="post spike minus pre spike (ms)", ylabel="change in weight",
           title="The window that fixed the rule")
    bx.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
