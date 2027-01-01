"""Level 3 - is the different dose going in and coming out a fold, or a clock?
Status: [Proposed here] from the recordings.

A fold predicts that recovery needs a different dose from loss. In 600 surgeries the modelled
propofol concentration at the crossing is 2.5 ug/mL higher going in than coming out, in 96 % of
patients. But the index that locates the crossing is a trailing average of the same EEG, and the
dose moves seven times faster going in than coming out, so a fixed delay in reading it makes a
one-sided difference out of nothing. This asks how large that delay would have to be.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from _common import quick_flag, np, plt, savefig, toy_title  # noqa: E402
import _surgery as sg  # noqa: E402

SHIFTS = (0, 15, 30, 45, 60, 75, 90, 120, 150, 180)


def curve(rows, shifts=SHIFTS):
    """Median hysteresis and the share of patients above zero, for each reading delay."""
    out = []
    for s in shifts:
        h = sg.column(rows, f"H{s}")
        h = h[np.isfinite(h)]
        out.append((s, float(np.median(h)), float((h > 0).mean()), len(h)))
    return out


def main(quick=False):
    rows = sg.table("surgery_hysteresis")
    shifts = SHIFTS if not quick else (0, 30, 60, 90, 180)
    got = curve(rows, shifts)
    print(toy_title(__file__))
    print(f"  patients with both crossings and a modelled dose: {got[0][3]}")
    for s, med, share, n in got:
        print(f"    dose read {s:3d} s earlier going down and later coming up:"
              f"  hysteresis {med:+5.2f} ug/mL, above zero in {share * 100:3.0f} % of {n}")
    zero = sg.column(rows, "shift_to_zero")
    zero = zero[np.isfinite(zero)]
    down = sg.column(rows, "rate_down")
    up = sg.column(rows, "rate_up")
    down, up = down[np.isfinite(down)], up[np.isfinite(up)]
    print(f"  delay that wipes the hysteresis out: median {np.median(zero):.0f} s"
          f" ({len(zero)} of {got[0][3]} patients; the rest need more than {max(shifts)} s)")
    print(f"  the dose moves {np.median(down) * 60:+.2f} ug/mL a minute going down"
          f" and {np.median(up) * 60:+.2f} coming up, a factor of {abs(np.median(down) / np.median(up)):.1f}")
    print("  so the whole of it is within the reading delay of a monitor that averages over tens of seconds:"
          " this test cannot tell a fold from a clock.")

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.8))
    ax.plot([g[0] for g in got], [g[1] for g in got], "o-", color="#6a1b9a", lw=2)
    ax.axhline(0, color="k", lw=0.8)
    ax.axvline(float(np.median(zero)), color="#b71c1c", ls=":", lw=1.5,
               label=f"median delay that wipes it out, {np.median(zero):.0f} s")
    ax.set_xlabel("seconds the dose is read earlier going down, later coming up")
    ax.set_ylabel("hysteresis, ug/mL")
    ax.set_title("A minute of clock is the whole effect", fontsize=10)
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)

    ax2.hist(zero, bins=12, color="#6a1b9a", alpha=0.8)
    ax2.set_xlabel("delay that wipes this patient's hysteresis out, s")
    ax2.set_ylabel("patients")
    ax2.set_title(f"Patient by patient (n {len(zero)})", fontsize=10)
    ax2.grid(axis="y", alpha=0.3)
    savefig(fig, __file__)
    return {"curve": got, "median_zero": float(np.median(zero))}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  verdict: hysteresis {result['curve'][0][1]:+.2f} ug/mL, gone at a reading delay of"
          f" {result['median_zero']:.0f} s")
