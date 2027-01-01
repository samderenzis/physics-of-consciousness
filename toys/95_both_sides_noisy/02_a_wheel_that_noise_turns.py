"""Level 2 - A wheel that noise turns: what could carry you across, hold you here while you are well, and bring you back?
Status: [Proposed here] A one-way wheel between two different noises turns, and turns back when they trade places: established and measured.

MEASURED. A plastic bead between a bath at 296 K and a second one made by feedback: with the second at 30 K it went one way, at 296 K nowhere,
at 3,000 K the other way (Bang et al. 2018, a realization of Feynman's ratchet).
BORROWED. Speed = exp(-1 / far noise) - exp(-1 / near noise), both measured in the pawl's own step.
STRETCHED. The wheel is you. The near noise is your body's, on the published timings of toy 94.3. The far side hums steadily, half way
(on a log scale) between a healthy body and a silent one, which is chosen. Rival: a far side exactly as loud as you, always.
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _sides import FALL  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

FAR = 1 / np.sqrt(FALL)              # the far side's noise, as a share of a healthy body's
HOP, DT = 1.0, 0.05                  # hops a second when nothing stands in the way; time step


def body_noise(t, stopped):
    path = os.path.join(os.path.dirname(HERE), "94_the_quiet_side", "03_what_a_dying_brain_does_to_it.py")
    spec = importlib.util.spec_from_file_location("dying", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.loudness(t, stopped)


def drive(near, far=FAR):
    """Average speed of the wheel, out (+) or home (-), as a share of the free speed. The pawl's step is set at the far noise."""
    return np.exp(-1.0) - np.exp(-far / near)


def ride(near, g, people, far=FAR):
    """Each hop out is set off by the far noise and each hop home by the body's. Nobody can go past home."""
    x = np.zeros(people)
    out = np.empty((len(near), people), np.float32)
    for k, a in enumerate(near):
        x += g.random(people) < HOP * DT * np.exp(-1.0)
        x -= g.random(people) < HOP * DT * np.exp(-far / a)
        x = np.maximum(x, 0)
        out[k] = x
    return out


def main(quick=False):
    print(toy_title(__file__))
    g, people = rng(952), 300 if quick else 2000
    print("drive, as a share of the free speed: " + ", ".join(f"{w} {drive(a):+.2f}" for w, a in (("well", 1.0), ("as loud as the far side", FAR), ("silent", 1 / FALL))))
    t = np.arange(-60, 520, DT)
    near = np.where(t < 0, 1.0, body_noise(np.maximum(t, 0), 60.0))
    x = ride(near, g, people)
    mid = x.mean(1)
    before = x[t < 0].ravel()
    print(f"while well: at home or one hop from it {100 * np.mean(before <= 1):.0f} % of the time")
    turn = t[np.flatnonzero(drive(near) > 0)]
    print(f"heart stopped for 60 s: the drive points out from {turn[0]:.0f} s to {turn[-1]:.0f} s, {turn[-1] - 60:.0f} s after the heart is going again")
    after = np.flatnonzero(t > 135)
    home = np.array([t[after[np.argmax(c <= 1)]] if (c <= 1).any() else np.inf for c in x[after].T])
    print(f"  farthest, on average, {mid.max():.0f} hops out at {t[mid.argmax()]:.0f} s; home again at {np.median(home):.0f} s for the middle person, and by 300 s for {100 * np.mean(home <= 300):.0f} %")
    even = np.exp(-1.0) * HOP * DT
    same = sum((g.random(4000) < even).astype(float) - (g.random(4000) < even) for _ in range(1500))
    print(f"rival, a far side always exactly as loud as you, 75 s with no wall: {same.mean():+.1f} hops on average, give or take {same.std():.0f}. No direction")
    print("how loud is the far side, as a share of a healthy body, and what follows")
    for far in (1.5, 1.0, 0.5, FAR, 0.08, 0.03):
        d = np.exp(-1.0) - np.exp(-far / near)
        well, low = d[0], d.max()
        what = "you'd be carried off while well" if well > 0 else "nothing would ever happen" if low <= 0 else f"out for {np.sum(d > 0) * DT:.0f} s, then home"
        print(f"  {far:4.2g}: {what}")

    fig, axes = plt.subplots(1, 2, figsize=(12.5, 5.6), gridspec_kw={"width_ratios": [1, 1.35]})
    ax = axes[0]
    a = np.geomspace(1 / 30, 1.3, 200)
    ax.semilogx(a, 100 * drive(a), color=ORANGE)
    ax.axhline(0, color=SOFT, lw=1)
    for v, w, dy in ((1 / FALL, "silent", -9), (FAR, "as loud as\nthe far side", 7), (1.0, "well", 7)):
        ax.plot([v], [100 * drive(v)], "o", color=ORANGE, ms=9)
        ax.text(v * (1.12 if v < 0.9 else 0.95), 100 * drive(v) + dy, w, fontsize=12.5, ha="left" if v < 0.9 else "right")
    ax.set(xticks=[0.04, 0.2, 1], xticklabels=["1/25", "1/5", "1"], xlabel="your body's noise", ylabel="drive: out above, home below (%)", title="Turn the noise down and\nthe wheel turns round")
    ax.minorticks_off()
    faint_grid(ax)
    ax = axes[1]
    for c in x.T[:40]:
        ax.plot(t[::20], c[::20], color=BLUE, alpha=0.13, lw=1)
    ax.plot(t, mid, color=ORANGE, lw=3)
    ax.axvspan(0, 60, color="#eeeeee", lw=0, zorder=0)
    ax.text(30, 41, "heart\nstopped", ha="center", color=SOFT, fontsize=12.5)
    ax.set(xlabel="seconds", ylabel="how far from home (hops)", xlim=(-60, 300), title="Held at home, carried out,\nbrought back")
    faint_grid(ax)
    finish(fig, __file__, "Two different noises can hold you here while you're well, carry you out when you go quiet, and bring you home again", 74)


if __name__ == "__main__":
    main(quick=quick_flag())
