"""Level 1 - does the brain slow down as it goes under, in 1,460 real surgeries?
Status: [Proposed here] as a test of the study's recurring structure 1.

The study's recurring structure 1 says the brain sits near one bifurcation and that the level
of consciousness is its distance from it. Near the switch, fluctuations should take longer to
die away. This runs that test on VitalDB, with the pass marks fixed before the sealed patients
were touched (data/section97_surgery/FIXED-RULES.md): the autocorrelation time of the 1 to 45 Hz
forehead signal in the minute before the BIS index crosses 60, against the same patient's awake
level. Passing needs a rise in 60 % of patients and a median rise of 20 %, and both controls
rising too.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from _common import quick_flag, np, plt, savefig, toy_title, rng  # noqa: E402
import _surgery as sg  # noqa: E402

PASS_SHARE = 0.60
PASS_RISE = 0.20
CONTROL_SHARE = 0.55
NEAR_SHARE = 0.50

MEASURES = (("tau", "autocorrelation time, 1 to 45 Hz", "primary"),
            ("tnd", "the same with 1 to 4 Hz taken out", "control A"),
            ("res", "what an AR(2) fit leaves over", "control B"))


def verdicts(cases):
    """The share rising and the median change for the primary measure and both controls."""
    out = {}
    for key, _name, _role in MEASURES:
        rows = sg.with_both(cases, key + "_awake", key + "_pre")
        out[key] = sg.share_and_change(rows, key + "_awake", key + "_pre") + (len(rows),)
    return out


def give_or_take(rows, before, after, draws):
    """The 95 % range of the share rising and of the median change, by drawing patients again."""
    a, b = sg.column(rows, before), sg.column(rows, after)
    d = (b - a) / np.abs(a)
    again = d[rng(9710).integers(0, len(d), (draws, len(d)))]
    return np.percentile((again > 0).mean(1), [2.5, 97.5]), np.percentile(np.median(again, 1), [2.5, 97.5])


def main(quick=False):
    cases = sg.table("surgery_cases")
    aligned = sg.table("surgery_aligned")
    got = verdicts(cases)
    print(toy_title(__file__))
    print(f"  patients with an awake baseline and a clean minute before the crossing: {got['tau'][2]}")
    print("  TEST FIXED BEFOREHAND")
    for key, name, role in MEASURES:
        share, change, n = got[key]
        print(f"    {name:34s} ({role:9s}) rises in {share * 100:3.0f} % of {n}, median change {change * 100:+5.0f} %")
    primary = (got["tau"][0] >= PASS_SHARE) and (got["tau"][1] >= PASS_RISE)
    controls = all(got[k][0] >= CONTROL_SHARE and got[k][1] > 0 for k in ("tnd", "res"))
    print(f"    pass mark: primary in {PASS_SHARE * 100:.0f} % of patients and {PASS_RISE * 100:+.0f} %"
          f"  ->  {'met' if primary else 'NOT met'}")
    print(f"    both controls in {CONTROL_SHARE * 100:.0f} % and positive  ->  {'met' if controls else 'NOT met'}")
    passed = primary and controls
    print(f"    VERDICT: {'PASSED' if passed else 'MISSED'}")
    share, size = give_or_take(sg.with_both(cases, "tau_awake", "tau_pre"), "tau_awake", "tau_pre", 400 if quick else 4000)
    print(f"    how sure (95 %): rises in {share[0] * 100:.0f} to {share[1] * 100:.0f} %, change {size[0] * 100:+.0f} to {size[1] * 100:+.0f} %;"
          " with nothing slowing it would be 50 % and 0 (toy 97.4)")
    print("    so there is a rise, too small to pass. A rhythm that drifts a little gives one too (toy 97.4)")

    near = sg.column(cases, "peak_near")
    near = near[np.isfinite(near)]
    near_nd = sg.column(cases, "peak_near_nd")
    near_nd = near_nd[np.isfinite(near_nd)]
    band = sg.column(cases, "frac_near")
    band = band[np.isfinite(band)]
    peak_passed = float(near.mean()) >= NEAR_SHARE
    print("  SECOND TEST FIXED BEFOREHAND, the shape of a crossing")
    print(f"    largest autocorrelation time within 120 s of the crossing in {near.mean() * 100:.0f} %"
          f" of {len(near)} patients, against {np.median(band) * 100:.0f} % of the windows lying in that band")
    print(f"    the same on the 4 to 45 Hz measure: {near_nd.mean() * 100:.0f} %")
    print(f"    VERDICT: {'PASSED' if peak_passed else 'MISSED'} (pass mark {NEAR_SHARE * 100:.0f} %)")

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.8))
    for (prefix, name, colour) in (("tau", "autocorrelation time, 1 to 45 Hz", "#b71c1c"),
                                   ("tnd", "the same with 1 to 4 Hz taken out", "#1565c0"),
                                   ("del", "power in 1 to 4 Hz", "#2e7d32")):
        med, lo, hi, n = sg.aligned_median(aligned, prefix)
        ax.plot(sg.BIN_MID, med, color=colour, lw=2, marker="o", ms=4, label=name)
        ax.fill_between(sg.BIN_MID, lo, hi, color=colour, alpha=0.12)
        if prefix == "tau":
            print(f"    patients per bin: {n.min()} to {n.max()}")
            print("    median over patients, awake = 1, from 6 minutes before the crossing to 5 after:")
            print("      " + "  ".join(f"{int(b):+4d} s {v:.2f}" for b, v in zip(sg.BIN_MID, med) if np.isfinite(v)))
    ax.axvline(0, color="k", ls="--", lw=1)
    ax.axhline(1, color="grey", lw=0.8)
    ax.set_xlabel("seconds from the crossing")
    ax.set_ylabel("median over patients, awake = 1")
    ax.set_title("Flat before the switch, and a fall after it", fontsize=10)
    ax.legend(fontsize=8, loc="lower left")
    ax.grid(alpha=0.3)

    width = 0.6
    names = [name for _k, name, _r in MEASURES]
    vals = [got[k][1] * 100 for k, _n, _r in MEASURES]
    ax2.bar(np.arange(3), vals, width=width, color=["#b71c1c", "#1565c0", "#455a64"])
    ax2.axhline(PASS_RISE * 100, color="#b71c1c", ls="--", lw=1, label="pass mark for the primary")
    ax2.axhline(0, color="k", lw=0.8)
    ax2.set_xticks(np.arange(3))
    ax2.set_xticklabels(["1 to 45 Hz", "4 to 45 Hz", "AR(2) left over"], fontsize=9)
    ax2.set_ylabel("median change from awake, %")
    ax2.set_title("Only the measure that is not a slowing measure moves", fontsize=10)
    ax2.legend(fontsize=8)
    ax2.grid(axis="y", alpha=0.3)
    savefig(fig, __file__)
    return {"passed": passed, "peak_passed": peak_passed, "measures": got}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  verdict: slowing {'PASSED' if result['passed'] else 'MISSED'}, "
          f"peak near the crossing {'PASSED' if result['peak_passed'] else 'MISSED'} "
          f"({result['measures']['tau'][2]} patients)")
