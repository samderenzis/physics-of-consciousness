"""Level 2 - is an autocorrelation time a relaxation time, or a disguised frequency?
Status: [Proposed here] from the recordings, as a limit on the study's own test.

The study's test asks for "the autocorrelation time of cortical signals". On a signal that
carries a rhythm, the lag at which the autocorrelation first falls to 1/e is set by the period
of whatever rhythm holds the power, not by how fast a knock dies away. This checks that on
3,096 single windows from the surgeries, by putting the measured time beside a quarter of the
period of the centre of the power.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from _common import quick_flag, np, plt, savefig, toy_title  # noqa: E402
import _surgery as sg  # noqa: E402

QUINTILES = 5


def spearman(x, y):
    """Rank correlation, with no other library."""
    rx = np.argsort(np.argsort(x)).astype(float)
    ry = np.argsort(np.argsort(y)).astype(float)
    return float(np.corrcoef(rx, ry)[0, 1])


def by_frequency(centre, tau, parts=QUINTILES):
    """Median measured time in each band of centre frequency, with the quarter period beside it."""
    edges = np.quantile(centre, np.linspace(0, 1, parts + 1))
    out = []
    for i in range(parts):
        sel = (centre >= edges[i]) & (centre <= edges[i + 1])
        f0 = float(np.median(centre[sel]))
        out.append((f0, float(np.median(tau[sel])), 250.0 / f0, int(sel.sum())))
    return out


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
    table = by_frequency(centre, tau, QUINTILES if not quick else 3)
    print("  band of centre frequency, measured time, and a quarter of that period:")
    ratios = []
    for f0, med, quarter, n in table:
        ratios.append(med / quarter)
        print(f"    {f0:5.1f} Hz (n {n:5d}):  measured {med:6.1f} ms,  quarter period {quarter:6.1f} ms,"
              f"  ratio {med / quarter:4.2f}")
    span = max(r for r in ratios) / min(r for r in ratios)
    print(f"  the measured time stays within a factor of {span:.2f} of the quarter period across the range,"
          f" while the time itself changes by a factor of {table[0][1] / table[-1][1]:.1f}")

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.8))
    step = 1 if not quick else 3
    ax.scatter(centre[::step], tau[::step], s=4, alpha=0.18, color="#90a4ae", label="one window")
    ax.plot([t[0] for t in table], [t[1] for t in table], "o-", color="#b71c1c", lw=2, label="median in each band")
    grid = np.linspace(max(2.5, centre.min()), min(14.0, centre.max()), 60)
    ax.plot(grid, 250.0 / grid, ls="--", color="#455a64", lw=1.5, label="a quarter of that period")
    ax.set_xlim(2.5, 14)
    ax.set_ylim(0, 160)
    ax.set_xlabel("centre of the 1 to 45 Hz power, Hz")
    ax.set_ylabel("autocorrelation time, ms")
    ax.set_title("The time is the period, not the relaxation", fontsize=10)
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)

    ax2.scatter(slow[::step], tau[::step], s=4, alpha=0.18, color="#2e7d32")
    ax2.set_xlabel("share of the power in 1 to 4 Hz")
    ax2.set_ylabel("autocorrelation time, ms")
    ax2.set_title(f"Slow waves alone move it (Spearman {spearman(tau, slow):+.2f})", fontsize=10)
    ax2.grid(alpha=0.3)
    savefig(fig, __file__)
    return {"rho_centre": spearman(tau, centre), "table": table, "span": span}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  verdict: the measure follows the spectrum (Spearman {result['rho_centre']:+.2f}),"
          f" within a factor of {result['span']:.2f} of a quarter period over {len(result['table'])} bands")
