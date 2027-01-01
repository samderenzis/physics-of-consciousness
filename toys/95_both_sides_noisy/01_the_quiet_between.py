"""Level 1 - The quiet between: noise here, noise there, and the way is the calm part.
Status: [Proposed here] Things gathering where they are shaken least is established for some noises. The rest is this study's play.

MEASURED. As in toy 94.1: swimmers crowd where they are slowed, and sand runs to the still lines of a plate.
BORROWED. The same walk and the same eye as section 94.
STRETCHED. The far side now has a noise of its own, as strong as the body's. The traveller goes from one to the other.
Rival: noise on this side only (toy 94.2). If that does as well, the second noise adds nothing to the picture.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _sides import FALL, edge_of, fall_evenly, film, walkers  # noqa: E402
from _view import say, sky, strip, verdict  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402


def quieter(u, near=FALL, far=FALL):
    """How many times quieter than at the start, along the way from this side (0) to that side (1)."""
    u = np.asarray(u, float)
    return np.where(u < 0.5, near ** (2 * u), near * far ** (1 - 2 * u))


def main(quick=False):
    print(toy_title(__file__))
    g, n = rng(951), 1500 if quick else 6000
    kick = lambda x: 0.35 / quieter(x)  # noqa: E731
    end = walkers(kick, n, 1000 if quick else 4000, g, start=0.02)
    mid = np.abs(end - 0.5) < 1 / 6
    print(f"walkers set off from this side. After a long time {100 * mid.mean():.0f} % are in the middle third, {100 * np.mean(end > 2 / 3):.0f} % on the far side, "
          f"{100 * np.mean(end < 1 / 3):.0f} % still here")
    one = walkers(lambda x: 0.35 * FALL ** (-x), n, 1000 if quick else 4000, g, start=0.02)
    print(f"  with noise on this side only: {100 * np.mean(np.abs(one - 0.5) < 1 / 6):.0f} % in the middle third, {100 * np.mean(one > 2 / 3):.0f} % on the far side")
    again = walkers(kick, n, 1000 if quick else 4000, g, start=0.5)
    print(f"  from the very middle, as many steps later {100 * np.mean(np.abs(again - 0.5) < 1 / 6):.0f} % haven't left the middle third")

    S, u = sky(), np.linspace(0, 1, 40)
    e = edge_of(quieter(u))
    print(f"the whole crossing: the light opens to {e.max():.0f} degrees half way and is back at {e[-1]:.0f} at the end")
    print(say("right across", verdict(film(quieter(u), S), S)))
    print(say("as far as the middle, and staying", verdict(film(quieter(np.minimum(u * 1.6, 0.5)), S), S)))
    print(say("dull: noise on this side only", verdict(film(fall_evenly(), S), S)))
    c, m = sky(3.0), 60 if quick else 300
    hit = grow = 0
    for _ in range(m):
        v = verdict(film(quieter(u, 10 ** g.uniform(0.3, 3), 10 ** g.uniform(0, 3)), c), c)
        hit, grow = hit + v["tunnel"], grow + v["grows"]
    print(f"both noises by dice: {hit} of {m} make a tunnel, {grow} grow and stay grown")

    fig = plt.figure(figsize=(12.5, 8.6))
    gs = fig.add_gridspec(2, 10, height_ratios=[1.3, 1])
    ax = fig.add_subplot(gs[0, :5])
    x = np.linspace(0, 1, 300)
    ax.fill_between(x, 0, 100 / quieter(x), color=BLUE, alpha=0.18, lw=0)
    ax.plot(x, 100 / quieter(x), color=BLUE)
    h, b = np.histogram(end, 40, (0, 1))
    ax.bar((b[1:] + b[:-1]) / 2, 100 * h / h.max(), 1 / 42, color=ORANGE, alpha=0.85)
    ax.text(0.5, 105, "walkers", ha="center", color=ORANGE, fontsize=13)
    ax.text(0.1, 70, "your noise", color=BLUE, fontsize=13)
    ax.text(0.9, 70, "its noise", color=BLUE, fontsize=13, ha="right")
    ax.set(xticks=[0, 0.5, 1], xticklabels=["this side", "the way", "that side"], yticks=[], ylim=(0, 115), title="Shaken from both ends,\nthings end up in the gap")
    ax = fig.add_subplot(gs[0, 5:])
    ax.plot(100 * u, e, color=ORANGE, label="noise on both sides")
    ax.plot(100 * u, edge_of(fall_evenly()), color=SOFT, ls="--", label="noise on this side only")
    ax.set(xlabel="how far across (%)", ylabel="radius of the light (degrees)", title="The light opens,\nand then it closes again", ylim=(0, 56))
    ax.legend(loc="upper left", fontsize=11)
    faint_grid(ax)
    k = np.array([0.05, 0.3, 0.5, 0.7, 0.95])
    strip([fig.add_subplot(gs[1, 2 * i:2 * i + 2]) for i in range(5)], np.clip(film(quieter(k), S, gen=g, looks=6), 0, 1.15), S, range(5),
          ["leaving", "", "half way", "", "arriving"])
    finish(fig, __file__, "Noise on both sides makes a calm place to rest in, with a border behind the light. It doesn't take you across", 74)


if __name__ == "__main__":
    main(quick=quick_flag())
