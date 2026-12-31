"""Level 3 - what happens if a reported gap is used as the zero for awareness.
Status: [Proposed here] (labels as in the README's label table).

The microwave background is even and always on, and was still found, because the
antenna could be pointed at a cold load that the sky did not fill. The same trick
for awareness needs a state with none in it. Let a reading be R = k*A + b, with
A = 1 awake, A = f in the reported gap, and b everything in the reading that has
nothing to do with awareness. Subtracting the gap gives k*(1-f). So the method
returns the right size only if f = 0, and returns nothing at all if awareness is
always on, which is the very case it was meant to catch.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

K, B = 1.0, 3.0                 # awareness part and everything else, arbitrary units
NOISE, REPEATS = 0.3, 40        # scatter of one reading; readings of each kind
WORLDS = [("the brain makes it,\nand it stops", 0.0), ("half of it\nstays on", 0.5), ("it is always on,\nonly memory stops", 1.0)]
BLUE, ORANGE = "#257de0", "#f47230"


def main(quick=False):
    g, runs = rng(3), (200 if quick else 5_000)
    err = NOISE / np.sqrt(REPEATS)
    print(f"USING A REPORTED GAP AS THE ZERO (true size of the awareness part: {K:.1f}; scatter of a mean {err:.3f})")
    found = []
    for name, f in WORLDS:
        awake = g.normal(K + B, err, runs)
        gap = g.normal(K * f + B, err, runs)
        outside = g.normal(B, err, runs)          # a reference truly without it
        d, t = awake - gap, awake - outside
        found.append((d.mean(), d.std(), t.mean(), t.std()))
        print(f"  {name.replace(chr(10), ' '):42s} subtracting the gap finds {abs(d.mean()):.2f} +/- {d.std():.2f}"
              f"; subtracting a true zero finds {t.mean():.2f} +/- {t.std():.2f}")
    print("  An always-on awareness disappears when the gap is subtracted, because the gap contains it too.")
    print("  So a gap can count against 'always on', if it is real, but can never be the reference that reveals it.")

    fig, ax = plt.subplots(figsize=(11.5, 5.4))
    x = np.arange(len(WORLDS))
    F = np.array(found)
    ax.bar(x - 0.18, F[:, 0], 0.32, yerr=2 * F[:, 1], color=ORANGE, capsize=4, label="measured against a reported gap")
    ax.bar(x + 0.18, F[:, 2], 0.32, yerr=2 * F[:, 3], color=BLUE, capsize=4, label="measured against a true zero")
    for i in range(len(WORLDS)):
        ax.text(i - 0.18, max(F[i, 0], 0) + 0.17, f"{abs(F[i, 0]):.1f}", ha="center", fontsize=12)
        ax.text(i + 0.18, F[i, 2] + 0.17, f"{F[i, 2]:.1f}", ha="center", fontsize=12)
    ax.set_xticks(x, [w[0] for w in WORLDS], fontsize=11.5)
    ax.set(ylim=(-0.2, 1.75), ylabel="how much awareness the method finds")
    ax.axhline(0, color="0.5", lw=1)
    ax.legend(frameon=False, loc="upper left", ncol=2, fontsize=11)
    ax.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
