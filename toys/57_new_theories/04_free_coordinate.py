"""Level 4 - here, now and facing: the setting nothing holds in place.
Status: [Proposed here].

A ring of cells that excite their neighbours holds one bump of activity. No place on the
ring is special, so sliding the bump costs nothing: it is a free direction. The toy
measures three things: the bump drifts as the square root of time when nothing outside
holds it; a landmark stops the drift; and two bumps with a very weak link fall into step.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, GREEN, INK, MUTED, ORANGE, clean  # noqa: E402

N = 64
ANG = 2 * np.pi * np.arange(N) / N


def run(steps, copies, gen, landmark=0.0, link=0.0, noise=0.2, dt=0.1):
    """Two rings side by side in each copy, started anywhere unless there is a landmark; returns both angles."""
    kern = (-6 + 11 * np.cos(ANG)) / N
    fk = np.fft.rfft(kern)
    start = np.zeros((copies, 2, 1)) if landmark else gen.uniform(0, 2 * np.pi, (copies, 2, 1))
    u = np.cos(ANG - start)
    path = np.empty((steps, copies, 2))
    for t in range(steps):
        rate = np.clip(u, 0, 1.5)
        own = np.fft.irfft(np.fft.rfft(rate) * fk, N)
        drive = own + 1.0 + landmark * np.cos(ANG) + link * own[:, ::-1]
        u += dt * (-u + drive) + np.sqrt(dt) * noise * gen.normal(size=u.shape)
        path[t] = np.angle((np.clip(u, 0, None) * np.exp(1j * ANG)).sum(-1))
    return np.unwrap(path, axis=0)


def main(quick=False):
    print(toy_title(__file__), "\n")
    gen = rng(913)
    steps, copies = (1500, 40) if quick else (6000, 120)
    free = np.degrees(run(steps, copies, gen))
    held = np.degrees(run(steps, copies, gen, landmark=0.05))
    t = np.arange(1, steps + 1) * 0.1
    sf, sh = [(p - p[0]).reshape(steps, -1).std(1) for p in (free, held)]
    a = np.polyfit(np.log(t[steps // 20:]), np.log(sf[steps // 20:]), 1)[0]
    print(f"  Nothing holding it: the setting wanders {sf[-1]:.0f} degrees in {t[-1]:.0f} time constants,")
    print(f"  growing as time to the power {a:.2f} (a free direction gives 0.50).")
    print(f"  With a landmark 20 times weaker than the ring's own drive: {sh[-1]:.0f} degrees, and it stops growing.\n")
    print("  link between two rings   how well the two settings agree at the end (1 = perfectly)")
    links = [0.0, 0.001, 0.003, 0.01, 0.03]
    agree = []
    for k in links:
        p = run(steps, copies, gen, link=k)
        gap = p[:, :, 0] - p[:, :, 1]
        agree.append(np.cos(gap[-steps // 3:]).mean())
        print(f"  {k:22.1%} {agree[-1]:28.2f}")
    print("\n  About 1 part in 1,000 is needed here. The faint 7.8 Hz field that two distant heads share is")
    print(f"  1.4e14 times too weak at a nerve cell (toy 41.3), so it falls short about {1e-3*1.4e14:.0e} times.\n")
    if quick:
        return
    fig, ax = plt.subplots(1, 3, figsize=(13, 4.4))
    for i in range(24):
        ax[0].plot(t, free[:, i, 0] - free[0, i, 0], color=BLUE, lw=0.7, alpha=0.5)
    ax[0].plot(t, 2 * sf[-1] * np.sqrt(t / t[-1]), color=INK, lw=1.6, ls="--")
    ax[0].plot(t, -2 * sf[-1] * np.sqrt(t / t[-1]), color=INK, lw=1.6, ls="--")
    clean(ax[0], "time, in cell time constants", "drift of the setting, degrees", "Nothing holding it: it wanders")
    for i in range(24):
        ax[1].plot(t, held[:, i, 0] - held[0, i, 0], color=GREEN, lw=0.7, alpha=0.5)
    ax[1].set_ylim(ax[0].get_ylim())
    clean(ax[1], "time, in cell time constants", "", "A faint landmark: it stays put")
    ax[2].bar(range(len(links)), agree, color=ORANGE, width=0.62)
    for i, v in enumerate(agree):
        ax[2].text(i, max(v, 0) + 0.02, f"{v:.2f}", ha="center", fontsize=9.5, color=INK)
    ax[2].set_xticks(range(len(links)))
    ax[2].set_xticklabels([f"{k:.1%}" for k in links])
    ax[2].set_ylim(min(0, min(agree)) - 0.05, 1.1)
    clean(ax[2], "strength of the link between two rings", "agreement of the two settings", "Two of them: a faint link aligns them")
    ax[2].axhline(0, color=MUTED, lw=0.8)
    fig.suptitle("A setting that costs nothing to move: it drifts alone, and a whisper can align it", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
