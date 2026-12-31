"""Level 1 - how small a push would matter, against how large a push we would have seen.
Status: [Proposed here] for the comparison; each input is a published measurement.

One unit for everything: the fraction d by which a chance is shifted, p -> p(1 + d).
For a sodium channel near half open, moving z = 12 charges, that equals a voltage
  dV = (kT / z e) d / (1 - p)
A push that changes from choice to choice, with spread s, can only hide in the shared
wobble of the cells that decide. If it makes up a share q of that wobble, the choice
goes the push's way in a fraction
  follow = 1/2 + asin(sqrt(q)) / pi
of near ties. Needed: 51 in 100. Allowed: q equal to the part nobody has explained.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import KB, QE, np, plt, quick_flag, savefig, toy_title  # noqa: E402

BLUE, ORANGE, INK, MUTED, GRID = "#257de0", "#f47230", "#191919", "#666666", "#dddddd"
T = 310.0                       # K
Z = 12                          # charges moved to open a sodium channel (Hirschberg 1995)
P = 0.5
SLOPE = 1.5                     # extra spikes per second per mV: 0.061 per pC (London 2010) x 25 pA per mV
RATE, WINDOW, FANO = 5.0, 1.0, 1.0      # spikes/s, s, count variance over mean
N_CELLS = 1000
SHARED = (0.008, 0.12)          # shared wobble, awake monkeys: Ecker 2014, Zohary 1994
UNEXPLAINED = 1 - 0.31          # face movements account for 31 % of it (Stringer 2019, mice)
FOLLOW_MIN = 0.51


def to_mv(d):
    """Voltage in mV that equals a relative shift d of a channel's odds."""
    return 1e3 * KB * T / (Z * QE) * d / (1 - P)


def to_shift(mv):
    return mv / to_mv(1.0)


def follow(q):
    return 0.5 + np.arcsin(np.sqrt(q)) / np.pi


def share_for(f):
    return np.sin(np.pi * (f - 0.5)) ** 2


def spread_mv(var_fraction):
    """Spread in mV of a common push that supplies this fraction of one cell's count variance."""
    return np.sqrt(var_fraction * FANO * RATE * WINDOW) / (SLOPE * WINDOW)


def room():
    q_min = share_for(FOLLOW_MIN)
    out = {}
    for c in SHARED:
        pooled = c + (1 - c) / N_CELLS
        need, cap = spread_mv(q_min * pooled), spread_mv(UNEXPLAINED * c)
        out[c] = (to_shift(need), to_shift(cap))
        print(f"  shared wobble {c:5.3f}: needed {need*1e3:5.1f} microvolts = {to_shift(need):.2%} of the odds;"
              f"  hidden at most {cap*1e3:5.0f} microvolts = {to_shift(cap):.1%};  ratio {cap/need:.0f}")
    print(f"  With endless cells the ratio is sqrt({UNEXPLAINED:.2f}/{q_min:.6f}) = {np.sqrt(UNEXPLAINED/q_min):.0f},"
          " whatever the cells are like.")
    print(f"  At the ceiling the choice follows the push in {follow(UNEXPLAINED):.0%} of near ties; no push gives 50 %.")
    print(f"  To bring the ceiling down to 51 %, {1-q_min:.1%} of the shared wobble has to be explained.\n")
    return out


def outside_tests():
    bits, sd, diff = 200, np.sqrt(200) / 2, 0.003443
    se = sd / np.sqrt(750_000) / np.sqrt(2)              # high-aim minus low-aim, halved
    top = (diff + 1.96 * se) / bits / 0.5
    print(f"  Minds on random machines (Jahn 2000): 750,000 trials of 200 bits each way, so at most {top:.1e} of the odds")
    print("  Radioactive decay through the year (Pomme 2016): 6e-06 to 8e-05")
    print("  The electron's magnetism against theory (Fan 2023): 1e-12")
    count = 1 / np.sqrt(1e6)
    print(f"  One channel, a million openings (McManus & Magleby 1988): counting alone resolves {count:.1e}\n")
    return top, count


def heat_and_gravity():
    mean, spread, people, body = 0.998, 0.020, 10, 100.0
    err = 1.96 * spread / np.sqrt(people) * body
    print(f"  Heat out against fuel burned, 10 people, 24 h: {mean:.1%} +/- {spread:.1%}; on a {body:.0f} W body a gap of")
    print(f"  about {err:.1f} W could hide. Section 37 prices a push on every channel at microwatts, so heat sets no limit.")
    g, brain, channel, r = 6.67430e-11, 1.4, 3e5 * 1.6605e-27, 0.07
    print(f"  A new force as strong as gravity, whole brain on one channel: {g*brain*channel/r/(KB*T):.0e} of kT.\n")


def aimed_version():
    names = np.log2(1e14 * 1e3)
    grow = 28 ** 5
    print(f"  Aimed version: one channel, one moment, about one kT = {KB*T:.1e} J.")
    print(f"  Naming that channel and that millisecond takes {names:.0f} bits, and one extra spike becomes")
    print(f"  {grow:,} within five steps if nothing damps it (London 2010), so the outcome must be foreseen too.\n")


def main(quick=False):
    print(toy_title(__file__), "\n")
    print(f"  1 % on the odds of a sodium channel = {to_mv(0.01)*1e3:.0f} microvolts")
    rng_top, count = outside_tests()
    got = room()
    heat_and_gravity()
    aimed_version()
    quiet, slice_lo, slice_hi = (to_shift(v) for v in (0.21, 0.19, 0.54))
    print(f"  Awake mouse cell with its network silenced: 0.21 mV of wobble left = {quiet:.1%}")
    print(f"  The same in slices of rat cortex: 0.19 to 0.54 mV = {slice_lo:.1%} to {slice_hi:.1%}\n")
    need = (min(v[0] for v in got.values()), max(v[0] for v in got.values()))
    cap = (min(v[1] for v in got.values()), max(v[1] for v in got.values()))
    if quick:
        return
    rows = [("The electron's own magnetism", 1e-12, 1e-12, "1 part in a trillion"),
            ("Radioactive clocks, over a year", 6e-6, 8e-5, "0.0006 to 0.008 %"),
            ("People willing random machines", rng_top, rng_top, f"{rng_top:.3%}"),
            None,
            ("One channel, alone in a dish", count, count, f"{count:.1%}"),
            ("One cell in a slice of brain", slice_lo, slice_hi, f"{slice_lo:.0%} to {slice_hi:.0%}"),
            ("One awake cell, network silenced", quiet, quiet, f"{quiet:.0%}"),
            ("Wobble shared by awake cells", cap[0], cap[1], f"{cap[0]:.1%} to {cap[1]:.0%}"),
            ("Heat given off by the body", None, None, "sets no limit")]
    fig, ax = plt.subplots(figsize=(11.5, 6.6))
    ax.set_xscale("log")
    ax.set_xlim(2e-13, 1)
    y = len(rows)
    ax.axvspan(need[0], need[1], color=ORANGE, alpha=0.35, lw=0)
    ax.text(np.sqrt(need[0] * need[1]), len(rows) + 1.0, f"smallest push that would sway\none near tie in 100 ({need[0]:.1%} to {need[1]:.1%})",
            ha="center", va="bottom", fontsize=10, color=INK)
    for row in rows:
        y -= 1
        if row is None:
            continue
        name, lo, hi, note = row
        ax.text(1.5e-13, y, name, ha="right", va="center", fontsize=10.5, color=INK)
        if lo is None:
            ax.text(0.5, y, note, ha="right", va="center", fontsize=9.5, color=MUTED)
            continue
        ax.barh(y, 1 - hi, left=hi, height=0.5, color=BLUE, lw=0)
        if hi > lo:
            ax.barh(y, hi - lo, left=lo, height=0.5, color=BLUE, alpha=0.4, lw=0)
        if lo < 1e-11:
            ax.text(lo * 2, y, note, ha="left", va="center", fontsize=9.5, color="white")
        else:
            ax.text(lo / 1.5, y, note, ha="right", va="center", fontsize=9.5, color=MUTED)
    ax.text(2.6e-13, len(rows) - 0.42, "TESTS ON MATTER OR CHANCE IN GENERAL", fontsize=8.5, color=MUTED, va="bottom")
    ax.text(2.6e-13, 4.62, "TESTS ON CELLS AND THE BODY", fontsize=8.5, color=MUTED, va="bottom")
    ax.set_ylim(-0.6, len(rows) + 0.9)
    ax.set_yticks([])
    ax.set_xticks([1e-12, 1e-9, 1e-6, 1e-4, 1e-2, 1], ["a trillionth", "a billionth", "a millionth", "0.01 %", "1 %", "100 %"])
    ax.set_xlabel("size of the push: fraction by which it shifts the thing's normal value or odds   (blue: would have been seen)", fontsize=10)
    ax.grid(axis="x", color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    fig.suptitle("[Proposed here] What would already have been seen, and what is left", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
