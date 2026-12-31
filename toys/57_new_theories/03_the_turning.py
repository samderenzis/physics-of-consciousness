"""Level 3 - when going round starts, and what mouse brains said about it.
Status: [Proposed here].

Two parts that pull each other together with strength q and steer each other sideways with
strength a settle quietly while a < q. Past a = q they start to turn, at sqrt(a^2 - q^2).
The second half reads the stored result of a test fixed before the recordings were opened
(data/section57_round_trip/fixed-before-data.md): spikes from inside 17 mouse brains, awake and under isoflurane.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, DATA, INK, MUTED, ORANGE, clean  # noqa: E402

PARTS = ("going round", "from-to", "answered", "all links")


def turning(q, a, p=1.0):
    """Imaginary part of the fastest-turning eigenvalue of the two-part system, per unit of p."""
    m = np.array([[-p, q + a], [q - a, -p]])
    return np.abs(np.linalg.eigvals(m).imag).max()


def mice():
    """Average per mouse of each measure, awake, under isoflurane and on recovery."""
    rows = {}
    for r in json.load(open(os.path.join(DATA, "section57_mouse_links.json"))):
        rows.setdefault(r["k"].split("_")[0], []).append(r)
    out = {}
    for state in ("awake", "isoflurane", "recovery"):
        out[state] = np.array([np.mean([r[state] for r in v if state in r], 0) if any(state in r for r in v)
                               else np.full(4, np.nan) for v in rows.values()])
    return out


def main(quick=False):
    print(toy_title(__file__), "\n")
    print("  steer / pull   turning rate   sqrt(a^2 - q^2)")
    for a in (0.0, 0.5, 0.9, 1.1, 1.5, 2.0):
        print(f"  {a:12.1f} {turning(1, a):14.3f} {np.sqrt(max(a*a-1, 0)):17.3f}")
    m = mice()
    n = len(m["awake"])
    print(f"\n  Test on {n} mice (bar: higher awake in 13 of 17)")
    print("  measure        awake   isoflurane   recovery   higher awake in")
    for i, name in enumerate(PARTS):
        up = int((m["awake"][:, i] > m["isoflurane"][:, i]).sum())
        print(f"  {name:12s} {m['awake'][:, i].mean():8.3f} {m['isoflurane'][:, i].mean():11.3f} "
              f"{np.nanmean(m['recovery'][:, i]):10.3f} {up:12d} of {n}")
    share = {s: m[s][:, 1] / m[s][:, 3] for s in m}
    up = int((share["isoflurane"] > share["awake"]).sum())
    print("\n  Found afterwards: one-way share of the links, median "
          f"{np.median(share['awake']):.2f} awake, {np.median(share['isoflurane']):.2f} under the drug "
          f"(higher in {up} of {n}), {np.nanmedian(share['recovery']):.2f} on recovery.\n")
    if quick:
        return
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.8))
    x = np.linspace(0, 2, 400)
    ax[0].plot(x, [turning(1, v) for v in x], color=BLUE, lw=2.4)
    clean(ax[0], "sideways steer, as a multiple of the pull", "how fast the pair goes round", "The idea: turning starts at a point")
    ax[0].text(0.5, 0.12, "settles, no flow", ha="center", fontsize=9.5, color=MUTED)
    ax[0].text(1.62, 0.75, "goes round", ha="center", fontsize=9.5, color=MUTED)
    for a, b in zip(m["awake"][:, 0], m["isoflurane"][:, 0]):
        ax[1].plot([0, 1], [a, b], color=ORANGE if b > a else BLUE, lw=1.4, marker="o", ms=5, mec="white")
    ax[1].set_xticks([0, 1])
    ax[1].set_xticklabels(["awake", "under isoflurane"])
    ax[1].set_xlim(-0.25, 1.25)
    ax[1].axhline(0, color=INK, lw=0.8)
    up = int((m["isoflurane"][:, 0] > m["awake"][:, 0]).sum())
    clean(ax[1], "", "news going round, strength per link", f"The test: it went UP under the drug in {up} of {n} mice")
    fig.suptitle("Going round starts at a sharp point in the model, and failed its test in real brains", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
