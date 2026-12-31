"""Level 5 - why thought is slow: everything has to agree first.
Status: [Proposed here].

If a thing counts as thought only once the whole network has settled on it, then the speed
of thought is what one settled item holds divided by the time the whole takes to settle.
Three numbers go in: 2.6 bits an item (Miller 1956), the settling time of real human wiring
(toy 02) and an exchange every 15 to 50 ms (toy 5.2). Nothing is fitted to the answer.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, MUTED, ORANGE, clean, rates, wiring  # noqa: E402

ITEM = 2.6  # bits a person can tell apart along one line of difference (Miller 1956; spread 0.6)
MEASURED = 10.0  # bits a second people think, act and speak at (section 13; Zheng and Meister 2025)


def speed(settle):
    """Bits a second when one item of ITEM bits is agreed in every settling time."""
    return ITEM / settle


def main(quick=False):
    print(toy_title(__file__), "\n")
    w, left = wiring()
    scale = w.sum(1).mean()
    whole = 1 / rates(w, scale)[1]
    halves = [1 / rates(w[np.ix_(s, s)], scale)[1] for s in (left, ~left)]
    print(f"  The whole settles in {whole:.3f} s, so thought runs at {speed(whole):.1f} bits a second (measured: about {MEASURED:.0f}).")
    lo, hi = [speed(1 / rates(w, scale, x)[1]) for x in (0.050, 0.015)]
    print(f"  With an exchange every 50 to 15 ms the answer runs from {lo:.1f} to {hi:.1f}.")
    two = [speed(h) for h in halves]
    print(f"  Cut apart, the halves run at {two[0]:.1f} and {two[1]:.1f}: together {sum(two):.1f}, or {sum(two)/speed(whole):.1f} times the whole.")
    d = w.sum(1)
    other = {"each region hearing its neighbours in equal total": 0.025 / np.sort(np.linalg.eigvals(np.eye(len(w)) - w / d[:, None]).real)[1],
             "the map's own logarithmic strengths": 1 / rates(np.log1p(w), np.log1p(w).sum(1).mean())[1]}
    slow = w.copy()
    slow[left[:, None] != left[None, :]] *= 25 / 141
    other["the bridge at section 5's 142 ms an exchange"] = 1 / rates(slow, scale)[1]
    print("  The same sum with the wiring map treated in other ways:")
    for name, s in other.items():
        print(f"    {name:52s} settles in {s:.2f} s, {speed(s):4.1f} bits a second")
    vol = np.array([0.001, 0.1, 1.0, 5.0])
    print("\n  If the exchange time grows with the length of the brain (cube root of its volume):")
    for v, name in zip(vol, ("mouse-sized", "monkey-sized", "human", "elephant-sized")):
        print(f"  {name:15s} settles in {whole * v ** (1/3):5.2f} s, {speed(whole * v ** (1/3)):6.1f} bits a second")
    print()
    if quick:
        return
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.6), gridspec_kw={"width_ratios": [1.25, 1]})
    loop = np.linspace(0.012, 0.055, 200)
    ax[0].plot(1000 * loop, [speed(whole * x / 0.025) for x in loop], color=BLUE, lw=2.4)
    ax[0].axhline(MEASURED, color=ORANGE, lw=2)
    ax[0].text(54.5, MEASURED + 0.5, "measured: about 10", ha="right", fontsize=9.5, color=INK)
    ax[0].axvspan(15, 50, color=MUTED, alpha=0.1, lw=0)
    ax[0].plot([25], [speed(whole)], "o", ms=9, color=BLUE, mec="white", mew=1.5)
    ax[0].text(26.5, speed(whole) + 0.2, f"{speed(whole):.1f} at 25 ms", fontsize=9.5, color=INK)
    ax[0].text(32.5, 0.6, "range that nerve speeds allow", ha="center", fontsize=9.5, color=MUTED)
    ax[0].set_ylim(0, 19)
    clean(ax[0], "time for one exchange between regions, ms", "predicted speed of thought, bits a second", "Worked out from wiring (other ways of doing it: 3 to 19)")
    vals = [speed(whole), sum(two)]
    ax[1].bar([0, 1], [vals[0], two[0]], color=BLUE, width=0.55)
    ax[1].bar([1], [two[1]], bottom=[two[0] + 0.25], color=ORANGE, width=0.55)
    ax[1].text(0, vals[0] + 0.5, f"{vals[0]:.1f}", ha="center", fontsize=10, color=INK)
    ax[1].text(1, vals[1] + 0.75, f"{vals[1]:.1f}", ha="center", fontsize=10, color=INK)
    ax[1].text(1, two[0] / 2, "left half", ha="center", va="center", fontsize=9.5, color="white")
    ax[1].text(1, two[0] + two[1] / 2, "right half", ha="center", va="center", fontsize=9.5, color=INK)
    ax[1].set_xticks([0, 1])
    ax[1].set_xticklabels(["whole brain", "halves cut apart"])
    ax[1].set_ylim(0, 23)
    clean(ax[1], "", "bits a second, added up", "Two smaller agreements are quicker")
    fig.suptitle("Thought may be slow because the whole brain has to agree first", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
