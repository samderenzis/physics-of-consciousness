"""Level 5 - A mind that goes where it is most surprised, in a house with a television and a mirror.
Status: [Proposed here] for the mirror; that static traps curiosity is known from machine learning (Burda and others 2018).

A house of 100 spots. Each spot always shows the same picture, except one. The mind guesses what it will
see, notes how wrong it was, and walks to wherever it expects the best surprise for the walk. The odd
spot is a television showing static, or a television with a few programmes on a loop it cannot follow,
or a mirror, which shows the last fidget the mind made. The mirror is tried on a mind that does not
connect the picture with its own fidget, and on one that can.

The dull control has no odd spot. A last mind is drawn to getting better at guessing, not to being wrong.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, blank, faint_grid, finish  # noqa: E402

SIDE = 10
ODD = (7, 7)


def live(odd, wants, moments, generator, shows=8, knows_self=False):
    """Visits to every spot. `wants` is 'surprise' or 'progress'."""
    ys, xs = np.mgrid[0:SIDE, 0:SIDE]
    surprise = np.ones((SIDE, SIDE))
    earlier = np.ones((SIDE, SIDE)) * 1.5
    memory = {}
    visits = np.zeros((SIDE, SIDE), int)
    when = []
    y = x = 0
    fidget = 0
    for _ in range(moments):
        pull = surprise if wants == "surprise" else np.abs(earlier - surprise)
        worth = pull * 0.93 ** (np.abs(ys - y) + np.abs(xs - x)) + 1e-9 * generator.random((SIDE, SIDE))
        ty, tx = np.unravel_index(np.argmax(worth), worth.shape)
        if (ty, tx) != (y, x):
            if ty != y and (tx == x or generator.random() < 0.5):
                y += int(np.sign(ty - y))
            else:
                x += int(np.sign(tx - x))
        shown = 0
        here = (y, x)
        if here == ODD and odd != "none":
            shown = int(generator.integers(shows)) if odd == "television" else fidget
        fidget_before = fidget if knows_self and odd == "mirror" and here == ODD else None
        fidget = int(generator.integers(shows))
        key = (here, fidget_before)
        seen = memory.setdefault(key, np.full(shows, 0.5))
        wrong = 1 - seen[shown] / seen.sum()
        seen[shown] += 1
        earlier[here] += 0.05 * (surprise[here] - earlier[here])
        surprise[here] += 0.3 * (wrong - surprise[here])
        visits[here] += 1
        when.append(here == ODD)
    return visits, np.array(when)


def main(quick=False):
    g = rng(9405)
    moments = 1500 if quick else 6000
    minds = 4 if quick else 20
    cases = {
        "No odd spot": ("none", "surprise", 8, False),
        "Television, static": ("television", "surprise", 8, False),
        "Mirror, not recognised": ("mirror", "surprise", 8, False),
        "Mirror, recognised": ("mirror", "surprise", 8, True),
        "Static, but wants to improve": ("television", "progress", 8, False),
    }
    print(f"Share of the last third of a life spent at one spot out of {SIDE * SIDE}\n")
    share, maps, whole = {}, {}, {}
    for name, (odd, wants, shows, knows) in cases.items():
        runs = [live(odd, wants, moments, g, shows, knows) for _ in range(minds)]
        share[name] = np.mean([r[1][-moments // 3:].mean() for r in runs])
        whole[name] = np.mean([r[1].mean() for r in runs])
        maps[name] = runs[0][0]
        print(f"  {name:30s} {share[name]:6.1%}   (whole life {whole[name]:.1%})")
    print("\nTelevision with only a few pictures, in random order")
    for shows in (1, 2, 3, 8):
        s = np.mean([live("television", "surprise", moments, g, shows)[1][-moments // 3:].mean() for _ in range(minds)])
        print(f"  {shows} picture{'s' if shows > 1 else ''}: {s:.1%} of its time")

    fig = plt.figure(figsize=(7, 8.8))
    grid = fig.add_gridspec(2, 3, height_ratios=[1, 1.5])
    for c, name in enumerate(["No odd spot", "Mirror, not recognised", "Mirror, recognised"]):
        ax = fig.add_subplot(grid[0, c])
        ax.imshow(np.sqrt(maps[name]), cmap="Blues", vmin=0, vmax=np.sqrt(moments * 0.4))
        ax.add_patch(plt.Rectangle((ODD[1] - 0.5, ODD[0] - 0.5), 1, 1, fill=False, ec=ORANGE, lw=2.5))
        blank(ax)
        ax.set_title(name.replace(", ", ",\n"), fontsize=13)
    ax = fig.add_subplot(grid[1, :])
    faint_grid(ax, "x")
    y = np.arange(len(cases))
    ax.barh(y, [100 * v for v in share.values()], color=[SOFT, ORANGE, ORANGE, BLUE, BLUE], height=0.6)
    for i, v in enumerate(share.values()):
        ax.text(100 * v + 1.5, i, f"{v:.0%}", va="center")
    ax.set_yticks(y, [n.replace(", ", ",\n") for n in cases])
    ax.invert_yaxis()
    ax.set_xlim(0, 112)
    ax.set_xlabel("% of the last third of life spent at the odd spot")
    finish(fig, __file__, "Curiosity is trapped by static, and by a mirror, until the mind sees that the mirror is itself")


if __name__ == "__main__":
    main(quick=quick_flag())
