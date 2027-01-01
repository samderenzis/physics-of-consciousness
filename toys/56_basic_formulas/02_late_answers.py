"""Level 2 - a workspace that has to wait for its answers.
Status: [Proposed here].

The usual workspace feeds itself at once. Here part of the feedback has to travel round the
brain first, so it arrives late. The known model comes back when that part is zero. The toy
prints how much later awareness then comes, and how short a flash can still light it up. It then
lowers the share that travels: once most of the feedback comes at once, a flash needs no answer.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, MUTED, ORANGE, clean  # noqa: E402

TAU, TH, SOFT, DT = 0.02, 0.5, 0.08, 0.0005


def light_up(drive, late, share, flash=1.0):
    """Time for activity to pass one half, or nan if it never does; the input lasts `flash` seconds."""
    k = max(int(late / DT), 1)
    x = np.zeros(int(0.9 / DT) + k)
    for i in range(k, len(x) - 1):
        now = (1 - share) * x[i] + share * x[i - k] + (drive if (i - k) * DT < flash else 0.0)
        x[i + 1] = x[i] + DT / TAU * (-x[i] + 1 / (1 + np.exp(-(now - TH) / SOFT)))
    up = np.flatnonzero(x > 0.5)
    return (up[0] - k) * DT if len(up) and x[-1] > 0.5 else np.nan


def shortest(drive, late, share):
    """Shortest flash that still ends in a lasting lit state."""
    lo, hi = 0.0, 0.5
    for _ in range(11):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if np.isfinite(light_up(drive, late, share, mid)) else (mid, hi)
    return hi


def main(quick=False):
    print(toy_title(__file__), "\n")
    lates = [0.0, 0.05, 0.1] if quick else [0.0, 0.025, 0.05, 0.1, 0.15]
    print("  answers arrive after   aware after   shortest flash that lasts")
    got = []
    for d in lates:
        got.append((light_up(0.3, d, 0.6), shortest(0.3, d, 0.6)))
        print(f"  {1000*d:17.0f} ms {1000*got[-1][0]:10.0f} ms {1000*got[-1][1]:19.0f} ms")
    print("\n  with answers 100 ms late, by the share of the feedback that travels:")
    for share in ((0.1, 0.6) if quick else (0.1, 0.2, 0.25, 0.3, 0.4, 0.6)):
        need = shortest(0.3, 0.1, share)
        print(f"    {share:4.0%}: shortest flash {1000*need:4.0f} ms, {'over before' if need < 0.1 else 'still on when'} the first answer comes")
    print("\n  In the table six tenths of the feedback travels; the input is 0.3. With no travel the known model returns.\n")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(8.5, 4.6))
    x = 1000 * np.array(lates)
    y = 1000 * np.array(got)
    ax.plot(x, y[:, 0], "o-", color=BLUE, lw=2.3, ms=8, mec="white", label="aware after")
    ax.plot(x, y[:, 1], "s--", color=ORANGE, lw=2.3, ms=8, mec="white", label="shortest flash that lasts")
    ax.axhline(y[0, 0], color=MUTED, lw=1, ls=":")
    ax.text(x[-1], y[0, 0] - 16, "known model: no waiting", ha="right", fontsize=9.5, color=MUTED)
    ax.axvspan(15, 50, color=INK, alpha=0.05, lw=0)
    ax.text(32, y.max() * 0.97, "most routes\nin a human brain", ha="center", va="top", fontsize=9.5, color=MUTED)
    ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(0.36, 1.0))
    clean(ax, "time an answer takes to come back, ms", "ms", "")
    ax.set_ylim(0, None)
    fig.suptitle("If awareness waits for answers, it is later, and very short flashes are lost", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
