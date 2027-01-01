"""Level 4 - could this method have seen a slowing if one were there?
Status: [Proposed here], a check on the measure and not on the brain.

A miss is worth nothing unless the method could have found the thing. This puts made-up signals
through the rules of the fixed test, filter included: an awake stretch of 130 s, then the minute
before the crossing. In some of them the recovery really slows, a little at a time, as it would on
the way to a threshold. In others it slows at once, or not at all, or something else moves that
only looks like slowing. Each kind is run 200 times, and the kind where nothing happens 4,000 times,
because a share near a half needs that many to be known to a point.

Until version 1.17.1 this toy compared a steady 20 ms with a steady 60 ms, left the 1 to 45 Hz
filter out, and called that a slowing along the descent. The steady pair is kept as the second row. It
also gave 52 % as the share that reads higher when nothing slows. That was the luck of 200 runs: it is 50 %.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scipy.signal import lfilter  # noqa: E402
from _common import quick_flag, np, plt, savefig, toy_title, rng  # noqa: E402

FS = 128
AWAKE_S, PRE_S = 130, 60
RUNS = 200
BATCHES = 20              # of 200 runs each, for the kind where nothing happens
SLOW, MARK = 0.020, 0.20    # seconds, and the pass mark fixed beforehand
MEASURED_SHARE = 285 / 504      # what the 504 real patients gave (toy 97.1)
MEASURED_CHANGE = 0.04


def fading(generator, runs, tau, fs=FS):
    """Signals with a recovery time and no rhythm (AR(1)), one row a run. tau is the time at every sample."""
    phi = np.exp(-1.0 / (tau * fs))
    if np.ptp(tau) == 0:                        # a steady time: the same rule, run by a compiled filter
        kick = generator.normal(size=(runs, len(tau))) * np.sqrt(1 - phi[0] ** 2)
        kick[:, 0] /= np.sqrt(1 - phi[0] ** 2)
        return lfilter([1.0], [1.0, -phi[0]], kick)
    kick = generator.normal(size=(len(tau), runs)) * np.sqrt(1 - phi ** 2)[:, None]
    x = np.zeros((len(tau), runs))
    x[0] = generator.normal(size=runs)
    for i in range(1, len(tau)):
        x[i] = phi[i] * x[i - 1] + kick[i]
    return x.T


def rhythm(generator, runs, hz, fade, fs=FS):
    """A rhythm kept going by chance kicks. hz is its pace and fade how long one beat of it lasts, at every sample."""
    step = np.exp(-1.0 / (fade * fs) + 2j * np.pi * hz / fs)
    size = np.sqrt((1 - np.abs(step) ** 2) / 2)[:, None]
    kick = (generator.normal(size=(len(hz), runs)) + 1j * generator.normal(size=(len(hz), runs))) * size
    z = np.zeros((len(hz), runs), complex)
    z[0] = (generator.normal(size=runs) + 1j * generator.normal(size=runs)) / np.sqrt(2)
    for i in range(1, len(hz)):
        z[i] = step[i] * z[i - 1] + kick[i]
    return z.real.T


def window_times(x, win=20.0, step=10.0, fs=FS, band=(1.0, 45.0)):
    """In each window, the lag in ms where the autocorrelation first falls to 1/e. One row a run."""
    w, s = int(win * fs), int(step * fs)
    out = []
    for i in range(0, x.shape[1] - w + 1, s):
        seg = x[:, i:i + w] - x[:, i:i + w].mean(axis=1, keepdims=True)
        if band:
            hz = np.fft.rfftfreq(w, 1 / fs)
            spec = np.fft.rfft(seg)
            spec[:, (hz < band[0]) | (hz > band[1])] = 0
            seg = np.fft.irfft(spec, w)
        ac = np.fft.irfft(np.abs(np.fft.rfft(seg, 2 * w)) ** 2, 2 * w)[:, :fs + 1]
        ac = ac / ac[:, :1]
        k = np.argmax(ac < np.exp(-1.0), axis=1)
        row = np.arange(len(ac))
        a, b = ac[row, k - 1], ac[row, k]
        out.append(np.where(k > 0, 1000.0 * (k - 1 + (a - np.exp(-1.0)) / np.maximum(a - b, 1e-12)) / fs, np.nan))
    return np.array(out).T


def ramp(first, last, fs=FS, seconds=PRE_S):
    return np.linspace(first, last, int(seconds * fs))


def even(value, seconds, fs=FS):
    return np.full(int(seconds * fs), float(value))


def own_law(fs=FS):
    """The study's own formula for a fold, over the last minute of a three-minute induction."""
    return SLOW * np.maximum(1 - ramp(2 / 3, 1, fs), 0.02) ** -0.5


def cases():
    """Name, the minute before the crossing, and the awake stretch, each as a maker of signals."""
    flat = lambda g, r: fading(g, r, even(SLOW, AWAKE_S))                                    # noqa: E731
    beat = lambda g, r: rhythm(g, r, even(10, AWAKE_S), even(0.1, AWAKE_S))                  # noqa: E731
    half = np.r_[even(SLOW, PRE_S / 2), even(0.060, PRE_S / 2)]
    noisy = lambda x, g: x + 0.5 * g.normal(size=x.shape)                                    # noqa: E731
    return [
        ("nothing slows, 20 ms throughout", lambda g, r: fading(g, r, even(SLOW, PRE_S)), flat),
        ("a steady 60 ms against a steady 20", lambda g, r: fading(g, r, even(0.060, PRE_S)), flat),
        ("slows bit by bit, 20 to 60 ms", lambda g, r: fading(g, r, ramp(SLOW, 0.060)), flat),
        ("slows bit by bit, 20 to 30 ms", lambda g, r: fading(g, r, ramp(SLOW, 0.030)), flat),
        ("slows bit by bit, 20 to 24 ms", lambda g, r: fading(g, r, ramp(SLOW, 0.024)), flat),
        ("jumps from 20 to 60 ms half way", lambda g, r: fading(g, r, half), flat),
        ("the study's own law for a fold", lambda g, r: fading(g, r, own_law()), flat),
        ("20 to 60 ms under added noise", lambda g, r: noisy(fading(g, r, ramp(SLOW, 0.060)), g),
         lambda g, r: noisy(flat(g, r), g)),
        ("FALSE ALARM: a rhythm drifts, 10 to 6 Hz", lambda g, r: rhythm(g, r, ramp(10, 6), even(0.1, PRE_S)), beat),
        ("BLIND: a 10 Hz rhythm lasts 3 times longer", lambda g, r: rhythm(g, r, even(10, PRE_S), ramp(0.1, 0.3)), beat),
    ]


def change(before, awake):
    """Each run's change from its awake median to its median in the minute before the crossing."""
    a, b = np.nanmedian(window_times(awake), axis=1), np.nanmedian(window_times(before), axis=1)
    return (b - a) / a


def main(quick=False):
    runs = RUNS if not quick else 30
    print(toy_title(__file__))
    print(f"  {runs} runs each ({runs * (1 if quick else BATCHES):,} of the first), 20 s windows, the 1 to 45 Hz filter and the medians of the fixed test")
    print("  the minute before the crossing                change   95 % of runs     reads higher   over the 20 % mark")
    got = {}
    for k, (name, before, awake) in enumerate(cases()):
        g = rng(9600 + k)
        d = np.concatenate([change(before(g, runs), awake(g, runs)) for _ in range(BATCHES if k == 0 and not quick else 1)])
        got[name] = d
        lo, hi = np.percentile(d, [2.5, 97.5])
        print(f"    {name:43s} {np.median(d) * 100:+5.0f} %  {lo * 100:+5.0f} to {hi * 100:+4.0f} %"
              f"      {np.mean(d > 0) * 100:3.0f} %            {np.mean(d > MARK) * 100:3.0f} %")
    names = list(got)
    flat, gradual = got[names[0]], got[names[2]]
    print(f"  real patients (toy 97.1): {MEASURED_CHANGE * 100:+.0f} %, reading higher in {MEASURED_SHARE * 100:.0f} %."
          f" With nothing slowing {np.mean(flat > 0) * 100:.0f} % read higher, give or take {50 / np.sqrt(len(flat)):.1f}")
    print("  so the miss rules out a steady climb by a half or more, in a signal with no rhythm. It doesn't rule out a smaller")
    print("  one, or one in how long a rhythm lasts, and a rhythm that drifts would have passed for slowing")
    print("  what the measure makes of a true time, steady for 20 s windows (ms):")
    for k, true in enumerate((0.010, 0.020, 0.040, 0.060, 0.100)):
        x = fading(rng(9640 + k), runs, even(true, 60))
        print(f"    true {true * 1000:3.0f}   read {np.nanmean(window_times(x, band=None)):5.1f} without the filter,"
              f" {np.nanmean(window_times(x)):5.1f} with it")
    print("  does the choice of window matter? 20 to 60 ms bit by bit, the same runs cut in other ways:")
    g = rng(9650)
    b, a = fading(g, runs, ramp(SLOW, 0.060)), fading(g, runs, even(SLOW, AWAKE_S))
    for win, step, word in ((10, 5, "10 s, half overlapping"), (20, 10, "20 s, half overlapping"), (20, 20, "20 s, no overlap"),
                            (30, 15, "30 s, half overlapping")):
        q = np.nanmedian(window_times(b, win, step), axis=1) / np.nanmedian(window_times(a, win, step), axis=1) - 1
        print(f"    {word:24s} {np.median(q) * 100:+4.0f} %, runs scatter by {np.std(q) * 100:.0f} points")
    fast = 512
    g = rng(9651)
    q = (np.nanmedian(window_times(fading(g, runs // 2, ramp(SLOW, 0.060, fast), fast), fs=fast), axis=1)
         / np.nanmedian(window_times(fading(g, runs // 2, even(SLOW, AWAKE_S, fast), fast), fs=fast), axis=1) - 1)
    print(f"    {'20 s at 512 samples a s':24s} {np.median(q) * 100:+4.0f} %, runs scatter by {np.std(q) * 100:.0f} points")

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(12.5, 5.2), gridspec_kw={"width_ratios": (1.25, 1)})
    for y, name in enumerate(names):
        lo, mid, hi = np.percentile(got[name] * 100, [2.5, 50, 97.5])
        colour = "#455a64" if y == 0 else "#ef6c00" if y >= len(names) - 2 else "#b71c1c"
        ax.plot([lo, hi], [-y, -y], color=colour, lw=3, alpha=0.55)
        ax.plot(mid, -y, "o", color=colour, ms=7)
    ax.axvline(MEASURED_CHANGE * 100, color="#1565c0", lw=2, label="what the patients gave, +4 %")
    ax.axvline(MARK * 100, color="k", ls="--", lw=1, label="pass mark, +20 %")
    ax.set_yticks([-y for y in range(len(names))])
    ax.set_yticklabels(names, fontsize=8)
    ax.set_xlabel("change in the measure, % (dot: middle run; bar: 95 % of runs)")
    ax.set_title("What the fixed test makes of ten made-up brains", fontsize=10)
    ax.legend(fontsize=8, loc="lower right")
    ax.grid(axis="x", alpha=0.3)

    length = 180
    true = np.r_[even(SLOW, 60), ramp(SLOW, 0.060, seconds=length - 60)]
    when = np.arange(len(true)) / FS
    read = window_times(fading(rng(9660), runs, true))
    mid_s = 10 + 10 * np.arange(read.shape[1])
    lo, mid, hi = np.nanpercentile(read, [2.5, 50, 97.5], axis=0)
    ax2.plot(when, 1000 * true, color="k", lw=1.5, ls="--", label="true recovery time")
    ax2.fill_between(mid_s, lo, hi, color="#b71c1c", alpha=0.2, lw=0)
    ax2.plot(mid_s, mid, "o-", color="#b71c1c", ms=4, label="what the measure reads (95 % of runs)")
    ax2.set_xlabel("seconds")
    ax2.set_ylabel("ms")
    ax2.set_ylim(0, None)
    ax2.set_title("It follows a gradual slowing, and reads it low", fontsize=10)
    ax2.legend(fontsize=8, loc="upper left")
    ax2.grid(alpha=0.3)
    savefig(fig, __file__)
    return {"flat_share": float(np.mean(flat > 0)), "gradual": float(np.median(gradual)),
            "caught": float(np.mean(gradual > MARK)), "all": {n: float(np.median(v)) for n, v in got.items()}}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  verdict: a gradual threefold slowing shows as {result['gradual'] * 100:+.0f} % and is caught in"
          f" {result['caught'] * 100:.0f} % of runs; with nothing slowing {result['flat_share'] * 100:.0f} % read higher")
