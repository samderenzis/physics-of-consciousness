"""Level 3 - Do the books balance?
Status: [Proposed here]. Every measured value is published; the test is ours.

If the source favoured nothing, then whatever can be counted for or against should add up to nothing
over the whole. Five counts have been taken.

    pass  = the total is nothing, within the error
    fail  = a leftover has been measured

Charge: Caprini and Ferreira 2005. Lopsided stretching: Saadeh and others 2016. Curvature and
matter: Planck 2018, with eta = 2.739e-8 x (baryon density) for matter left over per photon.
Handedness: the weak force acts on left-handed matter only (Wu 1957; textbook).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, toy_title  # noqa: E402

from _weird import AQUA, INK, ORANGE, SOFT, blank, finish  # noqa: E402

BARYONS = 0.0224
ETA = 2.739e-8 * BARYONS
BOOKS = (
    # name, size of the leftover or the limit on it, leftover seen?, note, does a law keep this count?
    ("electric charge, per proton", 1e-26, False, "none found", True),
    ("one-way stretching of space", 4.7e-11, False, "none found", False),
    ("curve of space", 0.002, False, "0.001 give or take 0.002", False),
    ("matter over antimatter, per ray of old light", ETA, True, "or we would not be here", False),
    ("left over right, in the weak force", 1.0, True, "left only", False),
)


def main(quick=False):
    print(toy_title(__file__) + "\n")
    for name, size, seen, note, kept in BOOKS:
        word = f"leftover of {size:.1e}" if seen else f"nothing, to {size:.1e}"
        print(f"   {'FAIL' if seen else 'pass'}   {name:<46} {word:<24} kept by law: {'yes' if kept else 'no'}   ({note})")
    fails = [b for b in BOOKS if b[2]]
    print(f"\n   {len(BOOKS) - len(fails)} balance and {len(fails)} do not.")
    print("   Electric charge is the only one of the five that a law keeps for good, and it balances to 26 digits.")
    print("   Stretching fades by itself, so its absence today is weaker evidence. Neither leftover breaks a law.")
    print("   They are still where an even source could be sunk: something, somewhere, has to hold the other half.")
    print("   One theory has it: a mirror universe on the far side of the big bang (Boyle, Finn and Turok 2018).")
    print("   It predicts that one kind of neutrino weighs nothing and that no ripples in space are left from the start.")
    print(f"\nIn one line: 3 of 5 books balance; matter wins by {ETA:.1e} per ray of old light, and left beats right outright.")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(11, 5.2))
    for i, (name, size, seen, note, _) in enumerate(BOOKS):
        y = len(BOOKS) - 1 - i
        x = np.log10(size)
        ax.plot([-28, 0], [y, y], color="#e4e4e4", lw=6, solid_capstyle="round", zorder=1)
        if seen:
            ax.scatter([x], [y], s=190, color=ORANGE, zorder=3)
        else:
            ax.plot([-28, x], [y, y], color=AQUA, lw=6, solid_capstyle="round", zorder=2)
        ax.text(-28, y + 0.22, name, color=INK, fontsize=13)
        ax.text(0.8, y, ("leftover: " if seen else "") + note, color=INK, va="center", fontsize=11)
    ax.text(-28, -0.85, "one part in $10^{28}$", color=SOFT)
    ax.text(0, -0.85, "all of it", ha="right", color=SOFT)
    ax.set_xlim(-29, 13)
    ax.set_ylim(-1.1, 4.8)
    blank(ax)
    finish(fig, __file__, "Three of nature's books add up to nothing. Two have something left over.", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
