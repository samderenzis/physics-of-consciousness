"""Level 2 - Laws from sameness.
Status: [Established]. Noether's theorem (1918) in a toy; the reading of it as the mark of a featureless source is ours.

If nothing marks one place from another, motion cannot be lost: momentum is kept. If nothing marks
one moment from another, energy is kept. A ball rolls over ground with bumps of height eps:

    d(momentum)/dt = - slope of the ground ,   slope = eps x (a fixed wavy pattern).

We measure how far momentum strays as the ground is made more and more even, and do the same for
energy with ground whose bumps rise and fall in time.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402

from _weird import BLUE, INK, ORANGE, faint_grid, finish  # noqa: E402


def stray(eps, balls, steps, gen, breathing):
    """Typical change in momentum (still bumps) or in energy (breathing bumps)."""
    dt = 0.01
    waves = gen.normal(size=(6, 2)) * 2
    phase = gen.random(6) * 2 * np.pi
    x = gen.random((balls, 2)) * 20
    p = gen.normal(size=(balls, 2)) + np.array([1.5, 0.0])

    def ground(x, t):
        swing = np.cos(2.0 * t) if breathing else 1.0
        arg = x @ waves.T + phase
        return eps * swing * np.cos(arg).sum(axis=1), eps * swing * (np.sin(arg) @ waves)

    def energy(t):
        return (p ** 2).sum(axis=1) / 2 + ground(x, t)[0]

    p0, e0 = p.copy(), energy(0.0)
    for k in range(steps):
        t = k * dt
        p = p + 0.5 * dt * ground(x, t)[1]
        x = x + dt * p
        p = p + 0.5 * dt * ground(x, t + dt)[1]
    if breathing:
        return float(np.sqrt(((energy(steps * dt) - e0) ** 2).mean()))
    return float(np.sqrt(((p - p0) ** 2).sum(axis=1).mean()))


def main(quick=False):
    print(toy_title(__file__) + "\n")
    balls, steps = (50, 300) if quick else (400, 1500)
    sizes = (1e-1, 1e-2, 1e-3, 1e-4, 0.0)
    print("   bumps     momentum strays by   energy strays by (breathing ground)")
    mom, ene = [], []
    for eps in sizes:
        mom.append(stray(eps, balls, steps, rng(920), False))
        ene.append(stray(eps, balls, steps, rng(920), True))
        print(f"   {eps:<8.0e}  {mom[-1]:10.1e}           {ene[-1]:10.1e}")
    lx = np.log(sizes[1:4])
    a, b = (np.polyfit(lx, np.log(v[1:4]), 1)[0] for v in (mom, ene))
    print(f"\n   straying goes as (bump height)^{a:.2f} for momentum and ^{b:.2f} for energy. No bumps, no straying at all.")
    print("   Turned round: perfect bookkeeping in nature is what a source with no place and no moment would leave.")
    print(f"\nIn one line: halve the unevenness and the law is twice as good; take it all away and the law is exact ({mom[-1]:.0e}).")
    fig, ax = plt.subplots(figsize=(10, 5.2))
    ax.plot(range(4), mom[:4], "o-", color=BLUE)
    ax.plot(range(4), ene[:4], "s-", color=ORANGE)
    ax.set_yscale("log")
    ax.set_xticks(range(5), ["tenth", "hundredth", "thousandth", "ten-thousandth", "none"])
    ax.set_xlabel("height of the bumps")
    ax.set_ylabel("how badly the law is broken")
    ax.text(1.05, mom[1] * 1.7, "momentum, uneven places", color=INK)
    ax.text(0.95, ene[1] * 0.35, "energy, uneven moments", color=INK, ha="right")
    ax.set_ylim(2e-4, 2)
    ax.text(4, 4e-4, "exact:\noff the chart", ha="center", color=INK)
    ax.set_xlim(-0.2, 4.4)
    faint_grid(ax)
    finish(fig, __file__, "Take away every difference between places and moments, and exact laws are what is left.", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
