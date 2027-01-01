"""Level 4 - could this method have seen a slowing if one were there?
Status: [Proposed here], a check on the measure and not on the brain.

A miss is worth nothing unless the method could have found the thing. Two checks, both on made-up
series of the same length, window size and sampling rate as the recordings: one whose time
constant really does rise threefold along the descent, and one that is flat throughout. The first
has to be caught and the second has to be left alone. The flat ones also give the share of
patients who "rise" when nothing rises, which is the null the fixed test should have been read
against, and it is not a half.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from _common import quick_flag, np, plt, savefig, toy_title, rng  # noqa: E402

FS = 128
AWAKE_S = 130.0
PRE_S = 60.0
RUNS = 200
MEASURED_SHARE = 0.565      # what the 504 real patients gave (toy 97.1)
MEASURED_CHANGE = 0.04


def series(generator, seconds, tau_start, tau_end=None):
    """An AR(1) series at 128 Hz whose time constant runs from one value to another."""
    n = int(seconds * FS)
    taus = np.full(n, tau_start) if tau_end is None else np.linspace(tau_start, tau_end, n)
    phi = np.exp(-1.0 / (taus * FS))
    noise = generator.normal(size=n)
    x = np.zeros(n)
    for i in range(1, n):
        x[i] = phi[i] * x[i - 1] + noise[i] * np.sqrt(1 - phi[i] ** 2)
    return x * 20.0


def tau_of(x, win=20.0, step=10.0, maxlag=128):
    """Median over windows of the lag where the autocorrelation first falls to 1/e, in ms."""
    w, s = int(win * FS), int(step * FS)
    out = []
    for i in range(0, len(x) - w + 1, s):
        seg = x[i:i + w] - x[i:i + w].mean()
        denom = (seg * seg).sum()
        if denom <= 0:
            continue
        size = 1 << int(np.ceil(np.log2(2 * len(seg))))
        spec = np.fft.rfft(seg, size)
        ac = np.fft.irfft(spec * np.conj(spec), size)[:maxlag + 1] / denom
        below = np.where(ac < np.exp(-1.0))[0]
        if not len(below) or below[0] == 0:
            continue
        k = below[0]
        a, b = ac[k - 1], ac[k]
        out.append(1000.0 * (k - 1 + (a - np.exp(-1.0)) / max(a - b, 1e-12)) / FS)
    return float(np.median(out)) if out else np.nan


def run(runs, rising):
    """Share of runs where the minute before 'the crossing' reads higher than the baseline."""
    shares, changes = [], []
    for i in range(runs):
        generator = rng(9600 + i + (0 if rising else 5000))
        awake = tau_of(series(generator, AWAKE_S, 0.020))
        pre = tau_of(series(generator, PRE_S, 0.060 if rising else 0.020))
        shares.append(pre > awake)
        changes.append((pre - awake) / awake)
    return float(np.mean(shares)), float(np.median(changes)), np.array(changes)


def main(quick=False):
    runs = RUNS if not quick else 30
    print(toy_title(__file__))
    up_share, up_change, up_all = run(runs, rising=True)
    flat_share, flat_change, flat_all = run(runs, rising=False)
    print(f"  {runs} runs each, 20 s windows, exactly the rules of the fixed test")
    print(f"    a real threefold slowing (20 -> 60 ms):  reads higher in {up_share * 100:3.0f} % of runs,"
          f" median change {up_change * 100:+5.0f} %")
    print(f"    nothing slowing at all (20 ms throughout): reads higher in {flat_share * 100:3.0f} % of runs,"
          f" median change {flat_change * 100:+5.0f} %")
    caught = up_share > 0.9 and up_change > 0.3
    quiet = abs(flat_change) < 0.05
    print(f"    the method {'can' if caught else 'CANNOT'} see a real slowing, and"
          f" {'leaves a flat series alone' if quiet else 'MOVES ON A FLAT SERIES'}")
    print("  what that makes of the measured result")
    print(f"    real patients: higher in {MEASURED_SHARE * 100:.0f} %, median change {MEASURED_CHANGE * 100:+.0f} %")
    print(f"    no-slowing null from these runs: {flat_share * 100:.0f} %, so the share says"
          f" {'something' if MEASURED_SHARE - flat_share > 0.1 else 'nothing much'};"
          f" the size is {up_change / max(MEASURED_CHANGE, 1e-9):.0f} times smaller than a threefold slowing")
    band = float(np.percentile(np.abs(flat_all), 95))
    print(f"    one patient's reading wanders by {band * 100:.0f} % either way with nothing happening,"
          f" which is why a patient count and not a single recording decides this")

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.8))
    ax.hist(flat_all * 100, bins=24, alpha=0.75, color="#455a64", label="nothing slowing")
    ax.hist(up_all * 100, bins=24, alpha=0.75, color="#b71c1c", label="a real threefold slowing")
    ax.axvline(MEASURED_CHANGE * 100, color="#1565c0", lw=2, label="what the patients gave")
    ax.axvline(20, color="#b71c1c", ls="--", lw=1, label="pass mark")
    ax.set_xlabel("change in the measure, %")
    ax.set_ylabel("runs")
    ax.set_title("The patients sit on top of the no-slowing runs", fontsize=10)
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)

    generator = rng(4242)
    for label, colour, end in (("flat, 20 ms", "#455a64", None), ("rising to 60 ms", "#b71c1c", 0.060)):
        x = series(generator, 60.0, 0.020, end)
        ax2.plot(np.arange(len(x)) / FS, x, color=colour, lw=0.5, alpha=0.8, label=label)
    ax2.set_xlabel("seconds")
    ax2.set_ylabel("made-up signal, uV")
    ax2.set_title("What the two made-up series look like", fontsize=10)
    ax2.legend(fontsize=8)
    ax2.grid(alpha=0.3)
    savefig(fig, __file__)
    return {"caught": caught, "flat_share": flat_share, "rise_change": up_change}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  verdict: a real slowing shows as {result['rise_change'] * 100:+.0f} %,"
          f" and the no-slowing share is {result['flat_share'] * 100:.0f} %, not 50 %"
          f" ({'method fit for the test' if result['caught'] else 'method not fit'})")
