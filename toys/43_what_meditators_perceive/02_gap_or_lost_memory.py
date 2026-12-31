"""Level 2 - can a gap in experience be told from a gap in memory?
Status: [Proposed here] (labels as in the README's label table).

After a reported gap the person says "nothing was there". Two histories give
that sentence: experience stopped, or it went on and left no memory. Let m be the
chance that an unremembered spell of experience leaves some trace that is
reported afterwards. Then n reports of nothing favour a true stop by the factor
(1-m)^-n, which is exactly 1 when m is 0, however many reports there are.
Sanders et al. (2017) bound m from the side where the truth is known: 12 of 260
people answered a command under anaesthesia and nobody interviewed recalled it. The second
part prices the alternative, asking during the gap instead of after it.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

ANSWERED, TESTED = 12, 260          # Sanders 2017, any age
ANSWERED_YOUNG, TESTED_YOUNG = 37, 338   # Lennertz 2023, aged 18 to 40
LATER_REPORT = {"after anaesthetic unresponsiveness": 0.697, "after non-REM sleep": 0.644}  # Valli 2023, share of interviews
BLUE, ORANGE = "#257de0", "#f47230"


def upper_bound_zero(n, conf=0.95):
    """Largest rate still compatible with 0 events in n, at the given confidence."""
    return 1 - (1 - conf) ** (1 / n)


def silent_needed(rate, conf=0.95):
    """How many silent probes rule out a per-gap answer rate this large."""
    return int(np.ceil(np.log(1 - conf) / np.log(1 - rate)))


def main(quick=False):
    m_hi = upper_bound_zero(ANSWERED)
    print("ASKING AFTERWARDS")
    print(f"  known cases: {ANSWERED} answered during anaesthesia, nobody interviewed recalled it, so the trace rate m is at most {100 * m_hi:.0f} % (95 %)")
    for n in (3, 37, 1000):
        print(f"  {n:5,d} reports of nothing favour a true stop by a factor of 1 if m = 0"
              f"; {(1 - 0.01) ** -n:,.3g} if m = 1 %; {(1 - m_hi) ** -n:,.3g} if m = {100 * m_hi:.0f} %")
    print("  m = 0 is allowed by the data, so no number of reports settles it. And a spell is only filed as a gap")
    print("  because nothing was recalled, so the reports were selected to agree.")

    r_all, r_young = ANSWERED / TESTED, ANSWERED_YOUNG / TESTED_YOUNG
    n_all, n_young = silent_needed(r_all), silent_needed(r_young)
    print("\nASKING DURING THE GAP")
    print(f"  silent probes needed to rule out answering as often as under anaesthesia: {n_all} at {100 * r_all:.1f} %, {n_young} at {100 * r_young:.1f} %")
    sims = 2_000 if quick else 200_000
    seen = (rng(2).random((sims, n_all)) < r_all).any(1).mean()
    print(f"  check by simulation: with {n_all} probes and hidden answering at {100 * r_all:.1f} %, at least one answer turns up {100 * seen:.0f} % of the time")
    print("  probes delivered during a reported gap in the studies read here: 0")
    print("  but silence is not absence either. Of interviews with people who had not responded, this share described some experience:")
    for k, v in LATER_REPORT.items():
        print(f"    {k}: {100 * v:.1f} %")

    fig, ax = plt.subplots(1, 2, figsize=(13.5, 5.4))
    a = ax[0]
    n = np.arange(1, 101)
    for m, col, lab, ty in ((m_hi, BLUE, f"traces left {100 * m_hi:.0f} % of the time\n(the most the data allow)", 4e4),
                            (0.05, "0.45", "5 % of the time", 130), (0.0, ORANGE, "never (also allowed)", 1.75)):
        a.plot(n, (1 - m) ** -n, color=col, lw=2.6)
        a.text({m_hi: 49, 0.05: 62, 0.0: 45}[m], ty if m != 0.05 else 8, lab, color=col, fontsize=11, va="center")
    a.axhline(20, color="0.7", lw=1, ls="--")
    a.text(100, 25, "good evidence", fontsize=9.5, color="0.4", ha="right")
    a.set(yscale="log", ylim=(0.7, 1e6), xlim=(1, 100), xlabel="number of times someone reports a gap",
          ylabel="times more likely that experience really stopped")
    a.set_title("Asking afterwards can prove nothing", fontsize=12.5, loc="left")
    b = ax[1]
    labs = ["answered during\nanaesthesia", "of those,\nremembered it", "no response,\nyet experience\ndescribed later"]
    vals = [100 * r_all, 0, 100 * LATER_REPORT["after anaesthetic unresponsiveness"]]
    b.bar(range(3), vals, 0.55, color=[BLUE, BLUE, ORANGE])
    for i, (v, t) in enumerate(zip(vals, (f"{r_all * 100:.1f} %", f"0 of {ANSWERED}", f"{vals[2]:.0f} %"))):
        b.text(i, v + 2, t, ha="center", fontsize=12)
    b.set_xticks(range(3), labs, fontsize=10.5)
    b.set(ylim=(0, 100), ylabel="per cent")
    b.set_title("Neither memory nor silence marks a zero", fontsize=12.5, loc="left")
    for q in ax:
        q.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
