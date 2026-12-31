"""Level 5 - Dimmer, or the same light?
Status: [Proposed here]. The two models are standard in memory research; using them on the source is ours.

If awareness comes in degrees, a faint experience is a DIM one: everything is seen, but blurred. If
awareness did not emerge, only its contents did, and a faint experience is a RARE one: each thing is
either there at full strength or not there at all. Show a coloured dot very briefly and have people
point to its colour on a wheel. The error e has a different shape:

    dim:   e ~ a wide bell                         p = M(e; low sharpness)
    rare:  e ~ a sharp bell, or a blind guess      p = g/360 + (1 - g) M(e; high sharpness)

Both are set here to give the same average error. How many dots tell them apart?
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402

from _weird import BLUE, INK, ORANGE, faint_grid, finish  # noqa: E402

SHARP, GUESS = 12.0, 0.4


def bell(e, k):
    return np.exp(k * np.cos(e)) / (2 * np.pi * np.i0(k))


def match_blur():
    """The one bell that has the same average error as sharp-or-nothing."""
    e = np.linspace(-np.pi, np.pi, 4001)
    de = e[1] - e[0]
    target = ((GUESS / (2 * np.pi) + (1 - GUESS) * bell(e, SHARP)) * np.abs(e)).sum() * de
    ks = np.linspace(0.1, 12, 1200)
    means = np.array([(bell(e, k) * np.abs(e)).sum() * de for k in ks])
    return float(ks[np.argmin(np.abs(means - target))]), float(np.degrees(target))


def draw(rare, n, blur, gen):
    if not rare:
        return gen.vonmises(0, blur, n)
    e = gen.vonmises(0, SHARP, n)
    lost = gen.random(n) < GUESS
    e[lost] = gen.uniform(-np.pi, np.pi, lost.sum())
    return e


def verdict(e):
    """Best fit of each shape, with the usual fine for the extra number. True = rare."""
    ks = np.linspace(0.05, 30, 90)
    gs = np.linspace(0, 0.95, 39)
    b = bell(e[:, None], ks)
    dim = np.log(b).sum(axis=0).max()
    rare = max(np.log(g / (2 * np.pi) + (1 - g) * b).sum(axis=0).max() for g in gs)
    return 2 * (rare - dim) > np.log(len(e))


def main(quick=False):
    print(toy_title(__file__) + "\n")
    blur, mean = match_blur()
    print(f"   both shapes miss by {mean:.0f} degrees on average\n")
    gen, tries = rng(950), 40 if quick else 300
    print("   dots shown   right when awareness is dim   right when it is rare")
    counts, rows = (10, 20, 40, 80, 160), []
    for n in counts:
        d = np.mean([not verdict(draw(False, n, blur, gen)) for _ in range(tries)])
        r = np.mean([verdict(draw(True, n, blur, gen)) for _ in range(tries)])
        rows.append((d, r))
        print(f"   {n:>7}      {100 * d:>14.0f} %              {100 * r:>14.0f} %")
    enough = next((n for n, (d, r) in zip(counts, rows) if min(d, r) >= 0.95), None)
    print(f"\n   about {enough} dots from one person settle which shape fits.")
    print("   A caution: the brain could make either shape by itself. 'Rare' would fit the source view, not prove it.")
    print(f"\nIn one line: dim and rare miss by the same {mean:.0f} degrees, and {enough} dots tell them apart 95 times in 100.")
    fig, ax = plt.subplots(1, 2, figsize=(11, 5))
    e = np.linspace(-180, 180, 400)
    rad = np.radians(e)
    ax[0].plot(e, bell(rad, blur), color=ORANGE)
    ax[0].plot(e, GUESS / (2 * np.pi) + (1 - GUESS) * bell(rad, SHARP), color=BLUE)
    ax[0].text(22, 0.68, "same light, fewer things", color=INK)
    ax[0].text(56, 0.27, "dimmer light", color=INK)
    ax[0].set_xticks([-180, 0, 180], ["180° off", "right", "180° off"])
    ax[0].set_yticks([])
    ax[0].set_title("Where people would point")
    ax[1].plot(counts, [100 * d for d, _ in rows], "s-", color=ORANGE, label="truth is dimmer")
    ax[1].plot(counts, [100 * r for _, r in rows], "o-", color=BLUE, label="truth is same light")
    ax[1].legend(loc="lower right")
    ax[1].set_xlabel("dots shown")
    ax[1].set_ylabel("right verdict, %")
    ax[1].set_ylim(0, 104)
    ax[1].set_title("How soon you can tell")
    faint_grid(ax[1])
    finish(fig, __file__, "Is a faint experience a dim one, or a full one that comes less often? It can be told.", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
