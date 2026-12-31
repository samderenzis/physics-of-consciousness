"""Level 2 - does the mind slow down as it approaches the edge of consciousness?
Status: [Proposed here] as a test of consciousness; the sign itself is [Established] physics.

Near a tipping point a system takes longer to recover from a knock, so its lag-1
autocorrelation and its variance both rise. That is how a freezing lake, a dying laser, a
collapsing fishery and an overturning ocean current announce themselves before they go.

The test, with its pass mark fixed before any data was touched (data/section65_measures/):
awake, sedated and more deeply sedated recordings from the same twelve people, lag-1
autocorrelation of the 1 to 45 Hz signal, median over channels. Pass needs a rise from awake
to sedated in at least 9 of 12 people and a median rise of at least 0.05.

The second half of the toy is a control that was added after seeing the result, and is
labelled as such, because propofol is known to add slow waves and slow waves raise the lag-1
autocorrelation on their own.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from _common import quick_flag, np, plt, savefig, toy_title  # noqa: E402
import _subtle_tools as st  # noqa: E402

PASS_PEOPLE = 9
PASS_RISE = 0.05


KEYS = {"ac1": "lag1", "var": "variance", "ac1_env": "lag1_envelope", "ac1_white": "lag1_after_fit"}


def per_person():
    """Lag-1 autocorrelation and variance per person per level, plus two controls."""
    got = {(k, lv): st.measure(name, lv)[1][:, 0] for k, name in KEYS.items() for lv in st.LEVELS}
    n = len(got["ac1", "awake"])
    return [{lv: {k: float(got[k, lv][i]) for k in KEYS} for lv in st.LEVELS} for i in range(n)]


def verdict(rows, key):
    """How many people rise from awake to sedated on this measure, and the median rise."""
    rises = np.array([rows[s]["sed"][key] - rows[s]["awake"][key] for s in range(len(rows))])
    return int((rises > 0).sum()), float(np.median(rises)), rises


def main(quick=False):
    rows = per_person()
    subs = range(len(rows))
    print(toy_title(__file__))
    print(f"  people with all three levels: {len(rows)}")

    n_up, med, rises = verdict(rows, "ac1")
    passed = (n_up >= PASS_PEOPLE) and (med >= PASS_RISE)
    print("  TEST FIXED BEFOREHAND, lag-1 autocorrelation of the 1 to 45 Hz signal")
    for lv in st.LEVELS:
        vals = np.array([rows[s][lv]["ac1"] for s in subs])
        print(f"    {lv:6s} median {np.median(vals):.4f}   range {vals.min():.4f} to {vals.max():.4f}")
    print(f"    awake -> sedated: up in {n_up} of {len(subs)} people, median rise {med:+.4f}")
    print(f"    pass mark: {PASS_PEOPLE} of {len(subs)} and a rise of {PASS_RISE:+.2f}"
          f"  ->  {'PASSED' if passed else 'MISSED'}")

    deeper = np.array([rows[s]["sed2"]["ac1"] - rows[s]["sed"]["ac1"] for s in subs])
    peak_mid = int(((rises > 0) & (deeper < 0)).sum())
    print(f"    recorded, not part of the pass: the deeper level goes further the same way in "
          f"{int((deeper > 0).sum())} of {len(subs)}, turns back in {int((deeper < 0).sum())}")
    print(f"    a peak at the middle level, which is the shape of an edge being crossed: "
          f"{peak_mid} of {len(subs)}")

    vup, vmed, _vr = verdict(rows, "var")
    # the recordings store tenths of a microvolt, so the variance is a hundred times too large in uV^2
    print(f"    variance: up in {vup} of {len(subs)}, median change {vmed / 100:+.0f} uV^2")

    print("  CONTROLS, added after seeing the result")
    for key, label in (("ac1_env", "autocorrelation of the amplitude envelope"),
                       ("ac1_white", "autocorrelation of what an AR(2) fit leaves over")):
        up, m, _r = verdict(rows, key)
        print(f"    {label}: up in {up} of {len(subs)}, median change {m:+.4f}")

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.5, 5.2))
    xs = np.arange(3)
    for sub in subs:
        ax.plot(xs, [rows[sub][lv]["ac1"] for lv in st.LEVELS], color="#90a4ae", lw=1, marker="o", ms=3)
    meds = [np.median([rows[s][lv]["ac1"] for s in subs]) for lv in st.LEVELS]
    ax.plot(xs, meds, color="#b71c1c", lw=2.5, marker="s", label="median")
    ax.set_xticks(xs)
    ax.set_xticklabels(["awake", "sedated", "deeper"])
    ax.set_ylabel("lag-1 autocorrelation")
    ax.set_title(f"Test fixed beforehand: {'passed' if passed else 'missed'} "
                 f"({n_up} of {len(subs)} up, {med:+.3f})", fontsize=10)
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)

    width = 0.38
    keys = ["ac1", "ac1_env", "ac1_white"]
    labels = ["raw signal", "envelope", "after an AR(2) fit"]
    for i, (key, lab) in enumerate(zip(keys, labels)):
        vals = [np.median([rows[s][lv][key] for s in subs]) for lv in st.LEVELS]
        base = vals[0]
        ax2.bar(np.arange(3) + (i - 1) * width / 1.2, [v - base for v in vals],
                width=width / 1.2, label=lab)
    ax2.axhline(0, color="k", lw=0.8)
    ax2.axhline(PASS_RISE, color="#b71c1c", ls="--", lw=1, label="pass mark")
    ax2.set_xticks(np.arange(3))
    ax2.set_xticklabels(["awake", "sedated", "deeper"])
    ax2.set_ylabel("change from awake, median over people")
    ax2.set_title("The rise survives only in the raw signal", fontsize=10)
    ax2.legend(fontsize=8)
    ax2.grid(axis="y", alpha=0.3)
    savefig(fig, __file__)
    return {"passed": passed, "n_up": n_up, "median_rise": med, "rows": rows}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  verdict: {'PASSED' if result['passed'] else 'MISSED'} "
          f"({result['n_up']} people, {result['median_rise']:+.4f}, {len(result['rows'])} records)")
