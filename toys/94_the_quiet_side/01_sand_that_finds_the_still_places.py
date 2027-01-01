"""Level 1 - Sand that finds the still places: when does noise by itself carry things to the quiet side?
Status: [Proposed here] Things gathering where they are shaken least is established for some kinds of noise; a mind doing so is this study's play.

MEASURED. Swimming bacteria crowd where light makes them slow, close to one over their speed (Frangipane et al. 2018). A bead near a
wall, in heat balance, does not: its spread stayed even for a week or more (Lancon et al. 2001).
BORROWED. The textbook rule for both. Where random kicks have strength D, the crowd settles as D to the power (a - 1). Kicks sized by where
you stand have a = 0, as with sand on a plate. Heat balance has a = 1. Swimmers crowd as 1 / speed.
STRETCHED. From here on "you" are the grain, and the noise is your body's, 25 times stronger here than there.
Rival: heat balance, where there is noise everywhere and nobody goes anywhere.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _sides import FALL, walkers  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, VIOLET, blank, faint_grid, finish  # noqa: E402

X = np.linspace(0, 1, 4001)      # 0 is this side, 1 is the quiet side
HOLD = 5.0                       # how firmly the body holds on, against the quiet side's own noise: chosen


def share_far(ratio, a):
    """Share of the crowd in the quiet half. The noise falls evenly on a log scale by this ratio from side to side."""
    p = ratio ** (-2 * (1 - X) * (1 - a))              # D^(a - 1), with D = ratio^(2 (1 - x))
    return float(p[X >= 0.5].sum() / p.sum())


def share_far_held(ratio, hold):
    """The same for sand, with a steady pull toward this side."""
    d = ratio ** (2 * (1 - X))
    lean = np.r_[0, np.cumsum(0.5 * (1 / d[1:] + 1 / d[:-1]) * np.diff(X))]
    p = np.exp(-hold * lean) / d
    return float(p[X >= 0.5].sum() / p.sum())


def swimmers(ratio, n, steps, g):
    """They swim straight at a speed set by where they are, and turn round at random moments. No noise at all in the speed."""
    x, way = g.uniform(0, 1, n), g.choice([-1.0, 1.0], n)
    for _ in range(steps):
        x = x + way * 0.02 * ratio ** (-x)
        way = np.where((x < 0) | (x > 1), -way, way)
        x = np.where(x < 0, -x, np.where(x > 1, 2 - x, x))
        way = np.where(g.random(n) < 0.05, -way, way)
    return float(np.mean(x >= 0.5))


def plate(n, steps, g):
    """Sand on a square plate that shakes in one of its own patterns."""
    p = g.uniform(0, 1, (n, 2))

    def shake(q):
        c = np.cos(np.pi * q * 3), np.cos(np.pi * q * 5)
        return np.abs(c[0][:, 0] * c[1][:, 1] - c[1][:, 0] * c[0][:, 1])
    for _ in range(steps):
        p = p + 0.03 * shake(p)[:, None] * g.standard_normal(p.shape)
        p = np.abs(p)
        p = 1 - np.abs(1 - p)
    return p, shake(p)


def main(quick=False):
    print(toy_title(__file__))
    g, n = rng(941), 2000 if quick else 20000
    print(f"noise {FALL:.0f} times stronger here than there. Share that ends up in the quiet half")
    sand = float(np.mean(walkers(lambda x: 0.35 * FALL ** (-x), n, 1500 if quick else 6000, g) >= 0.5))
    swim = swimmers(FALL, n, 4000 if quick else 12000, g)
    rows = [("sand on a shaking plate (a = 0)", share_far(FALL, 0.0), sand), ("swimmers (as 1 / speed)", share_far(FALL, 0.5), swim),
            ("a bead in heat balance (a = 1)", share_far(FALL, 1.0), None)]
    for name, want, got in rows:
        print(f"  {name:34s} {100 * want:.0f} %" + (f", walked out step by step: {100 * got:.0f} %" if got is not None else ", measured: no gathering"))

    ratios = np.array([1, 1.5, 2, 3, 5, 10, 25])
    free, held = [share_far(r, 0.0) for r in ratios], [share_far_held(r, HOLD) for r in ratios]
    print("the louder this side is, the more are carried off: "
          + ", ".join(f"{r:g} times: {100 * f:.0f} %" for r, f in zip(ratios, free)))
    print(f"  with a body that holds on (firmness {HOLD:g}): " + ", ".join(f"{r:g} times: {100 * h:.0f} %" for r, h in zip(ratios, held)))
    print("  so the pull is strongest in a loud, healthy body and fades as the body goes quiet: the wrong way round")

    dust, calm = plate(1500 if quick else 6000, 400 if quick else 1500, g)
    print(f"the plate: half the sand ends where the shaking is under {np.median(calm):.3f}, where spread at random it would be under {np.median(plate(6000, 0, g)[1]):.2f}")

    fig, axes = plt.subplots(1, 3, figsize=(13.5, 5.3), gridspec_kw={"width_ratios": [1, 1.05, 1.15]})
    ax = axes[0]
    ax.plot(*dust.T, ".", color=ORANGE, ms=2.2, alpha=0.6)
    ax.set(aspect="equal", xlim=(0, 1), ylim=(0, 1), title="Sand on a shaking plate runs\nto the lines that stand still")
    blank(ax)
    ax = axes[1]
    for y, (name, want, _), col in zip((2, 1, 0), (("sand", rows[0][1], 0), ("swimmers", rows[1][1], 0), ("heat balance", rows[2][1], 0)), (ORANGE, VIOLET, SOFT)):
        ax.barh(y, 100 * want, 0.55, color=col)
        ax.text(3, y, name, color="white", va="center", fontsize=13, fontweight="bold")
        ax.text(100 * want + 2, y, f"{100 * want:.0f} %", va="center", fontsize=13)
    ax.axvline(50, color=SOFT, ls="--", lw=1)
    ax.set(xlim=(0, 115), yticks=[], xticks=[0, 50, 100], xlabel="ends up in the quiet half (%)", title="It depends on the noise")
    ax = axes[2]
    r = np.geomspace(1, 25, 60)
    ax.semilogx(r, [100 * share_far(q, 0.0) for q in r], color=ORANGE, label="nothing holds you")
    ax.semilogx(r, [100 * share_far_held(q, HOLD) for q in r], color=BLUE, label="your body holds on")
    ax.set(xlabel="how much louder this side is", ylabel="carried to the quiet side (%)", ylim=(0, 105), xticks=[1, 5, 25],
           xticklabels=["dying,\nsilent", "5", "alive,\n25 times"], title="The pull is strongest in the\nloudest body, not the dying one")
    ax.legend(loc="lower right")
    faint_grid(ax)
    finish(fig, __file__, "Noise alone can carry things to the quiet side, but it would pull the living harder than the dying", 74)


if __name__ == "__main__":
    main(quick=quick_flag())
