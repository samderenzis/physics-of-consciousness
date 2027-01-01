"""Level 2 - can an autocorrelation time tell a slow recovery from a slow rhythm?
Status: [Proposed here] from the recordings, as a limit on the study's own test.

The study's test asks for "the autocorrelation time of cortical signals". For a pure rhythm of
frequency f the autocorrelation is cos(2 pi f t), which first falls to 1/e at

    arccos(1/e) / (2 pi f) = 0.190 / f ,

whatever the recovery time is. This puts the measured time of 3,096 single windows from the surgeries
beside that number. Then it does the same with made-up signals that have a recovery time and no rhythm
at all. They follow the spectrum just as closely, and they have to: an autocorrelation is the spectrum
written another way (the Wiener-Khinchin theorem). So the time can't say which of the two has changed.

Until version 1.17.1 this toy used a quarter of a period, 0.25 / f, and read the match as proof of a
rhythm. The number was wrong and the match proves nothing either way. The measured data are unchanged.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scipy.signal import lfilter  # noqa: E402
from _common import quick_flag, np, plt, savefig, toy_title, rng  # noqa: E402
import _surgery as sg  # noqa: E402

QUINTILES = 5
FS, WINDOW_S = 128, 20
BANDS = ((1, 4, 2.5), (4, 8, 6.0), (8, 14, 11.0), (14, 30, 22.0), (30, 45, 37.5))    # Hz, and each band's middle
ONE_RHYTHM = 1000 * np.arccos(np.exp(-1)) / (2 * np.pi)      # ms times Hz, 190.0


def spearman(x, y):
    """Rank correlation, with no other library."""
    rx = np.argsort(np.argsort(x)).astype(float)
    ry = np.argsort(np.argsort(y)).astype(float)
    return float(np.corrcoef(rx, ry)[0, 1])


def by_frequency(centre, tau, parts=QUINTILES):
    """Median measured time in each band of centre frequency, with what one rhythm there would give."""
    edges = np.quantile(centre, np.linspace(0, 1, parts + 1))
    out = []
    for i in range(parts):
        sel = (centre >= edges[i]) & (centre <= edges[i + 1])
        f0 = float(np.median(centre[sel]))
        out.append((f0, float(np.median(tau[sel])), ONE_RHYTHM / f0, int(sel.sum())))
    return out


def no_rhythm(count):
    """Signals with a recovery time and nothing else, measured as the recordings were: time in ms and centre in Hz."""
    g, n = rng(9720), FS * WINDOW_S
    true = np.exp(g.uniform(np.log(0.008), np.log(0.120), count))
    x = np.array([lfilter([1.0], [1.0, -np.exp(-1 / (t * FS))], g.normal(size=n + 2 * FS))[2 * FS:] for t in true])
    hz, spec = np.fft.rfftfreq(n, 1 / FS), np.fft.rfft(x)
    spec[:, (hz < 1) | (hz > 45)] = 0
    power = np.array([(np.abs(spec[:, (hz >= lo) & (hz <= hi)]) ** 2).sum(1) for lo, hi, _ in BANDS])
    centre = (power * np.array([mid for *_, mid in BANDS])[:, None]).sum(0) / power.sum(0)
    ac = np.fft.irfft(np.abs(np.fft.rfft(np.fft.irfft(spec, n), 2 * n)) ** 2, 2 * n)[:, :FS + 1]
    ac = ac / ac[:, :1]
    k, row = np.argmax(ac < np.exp(-1), axis=1), np.arange(count)
    read = (k - 1 + (ac[row, k - 1] - np.exp(-1)) / (ac[row, k - 1] - ac[row, k])) / FS
    return 1000 * true, 1000 * read, centre


def main(quick=False):
    rows = sg.table("surgery_windows")
    tau = sg.column(rows, "tau_ms")
    centre = sg.column(rows, "centre_hz")
    slow = sg.column(rows, "share_1_4")
    alpha = sg.column(rows, "share_8_14")
    keep = np.isfinite(tau) & np.isfinite(centre) & (tau > 0)
    tau, centre, slow, alpha = tau[keep], centre[keep], slow[keep], alpha[keep]
    print(toy_title(__file__))
    print(f"  windows: {len(tau)}")
    print(f"  measured time against the centre of the power:  Spearman {spearman(tau, centre):+.3f}")
    print(f"  measured time against the share in 1 to 4 Hz:   Spearman {spearman(tau, slow):+.3f}")
    print(f"  measured time against the share in 8 to 14 Hz:  Spearman {spearman(tau, alpha):+.3f}")
    print(f"  one rhythm of frequency f crosses 1/e at arccos(1/e) / (2 pi f) = {ONE_RHYTHM / 1000:.3f} / f, not 0.250 / f")
    table = by_frequency(centre, tau, QUINTILES if not quick else 3)
    print("  band of centre frequency, measured time, and what one rhythm there would give:")
    ratios = []
    for f0, med, ideal, n in table:
        ratios.append(med / ideal)
        print(f"    {f0:5.1f} Hz (n {n:5d}):  measured {med:6.1f} ms,  one rhythm {ideal:6.1f} ms,  ratio {med / ideal:4.2f}")
    print(f"  the measured time is {min(ratios):.2f} to {max(ratios):.2f} times that, a spread of {max(ratios) / min(ratios):.2f},"
          f" while the time itself changes by a factor of {table[0][1] / table[-1][1]:.1f}")
    true, read, where = no_rhythm(600 if not quick else 120)
    plain = by_frequency(where, read, QUINTILES if not quick else 3)
    close = [med / ideal for _f, med, ideal, _n in plain]
    print(f"  made-up signals with a recovery time and NO rhythm ({len(true)}, 8 to 120 ms):")
    print(f"    read time against the centre of the power:    Spearman {spearman(read, where):+.3f}")
    print(f"    read time against the true recovery time:     Spearman {spearman(read, true):+.3f}")
    print(f"    read time is {min(close):.2f} to {max(close):.2f} times what one rhythm at their centre would give")
    print("  so following the spectrum is no sign of a rhythm. The measure can't tell a slower recovery from a slower rhythm")

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.8))
    step = 1 if not quick else 3
    ax.scatter(centre[::step], tau[::step], s=4, alpha=0.18, color="#90a4ae", label="one window of a surgery")
    ax.plot([t[0] for t in table], [t[1] for t in table], "o-", color="#b71c1c", lw=2, label="median in each band")
    grid = np.linspace(max(2.5, centre.min()), min(14.0, centre.max()), 60)
    ax.plot(grid, ONE_RHYTHM / grid, ls="--", color="#455a64", lw=1.5, label="one rhythm and no recovery time, 0.190 / f")
    ax.plot([t[0] for t in plain], [t[1] for t in plain], "s-", color="#1565c0", lw=1.5, ms=5,
            label="made up: a recovery time and no rhythm")
    ax.set_xlim(2.5, 14)
    ax.set_ylim(0, 160)
    ax.set_xlabel("centre of the 1 to 45 Hz power, Hz")
    ax.set_ylabel("autocorrelation time, ms")
    ax.set_title("A slow rhythm and a slow recovery look alike", fontsize=10)
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)

    ax2.scatter(slow[::step], tau[::step], s=4, alpha=0.18, color="#2e7d32")
    ax2.set_xlabel("share of the power in 1 to 4 Hz")
    ax2.set_ylabel("autocorrelation time, ms")
    ax2.set_title(f"It moves with the share of slow waves (Spearman {spearman(tau, slow):+.2f})", fontsize=10)
    ax2.grid(alpha=0.3)
    savefig(fig, __file__)
    return {"rho_centre": spearman(tau, centre), "table": table, "ratios": ratios, "plain": spearman(read, where)}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  verdict: the measure follows the spectrum (Spearman {result['rho_centre']:+.2f}), and so does a signal with no"
          f" rhythm in it ({result['plain']:+.2f}), so it can't say which of the two it has measured")
