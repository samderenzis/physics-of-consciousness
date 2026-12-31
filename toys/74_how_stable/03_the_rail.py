"""Level 1 - The rail: acting without being acted on.
Status: [Established] mechanics; the use for consciousness is ours.

"What can't be affected can't affect anything." Is that so? A ball of weight 1 meets a smooth rail
of weight M at 45 degrees and bounces off. The rail is free to move. Energy and momentum are kept:

    ball's speed into the rail afterwards = v (1 - M) / (1 + M)
    share of the energy the rail takes    = 4 M / (1 + M)^2 x cos(45)^2 .

We make the rail heavier and heavier, and watch both.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, toy_title  # noqa: E402

from _weird import BLUE, INK, ORANGE, faint_grid, finish  # noqa: E402


def bounce(heavy):
    """(angle the ball is turned by, share of energy the rail takes)"""
    into, along = np.cos(np.pi / 4), np.sin(np.pi / 4)
    after = into * (1 - heavy) / (1 + heavy)
    turned = np.degrees(np.arctan2(into, along) - np.arctan2(after, along))
    return float(turned), float(4 * heavy / (1 + heavy) ** 2 * into ** 2)


def main(quick=False):
    print(toy_title(__file__) + "\n")
    weights = (1, 10, 100, 1e4, 1e6, 1e9)
    turned, taken = zip(*(bounce(m) for m in weights))
    print("   rail's weight    ball is turned by    rail takes this share of the energy")
    for m, a, e in zip(weights, turned, taken):
        print(f"   {m:>12,.0f}    {a:>10.2f} degrees    {e:.1e}")
    print("\n   So the saying fails. Something can shape everything that meets it and feel next to nothing.")
    print("   Rails, walls, the shape of space, the laws themselves and the fact that 7 is prime all work like this.")
    print("   Einstein disliked it. He thought it contrary to scientific thinking that a thing should act and not be acted")
    print("   on, and built a theory where even space gives way. That is a good habit in a theory and not a proof.")
    print("   What does hold: a rail does the same thing every time. It can shape what happens. It can't bring news.")
    print(f"\nIn one line: a rail a billion times heavier turns the ball by {turned[-1]:.0f} degrees and takes {taken[-1]:.0e} of the energy.")
    if quick:
        return
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.9))
    x = np.log10(weights)
    ax[0].plot(x, turned, "o-", color=BLUE)
    ax[0].set_ylim(0, 100)
    ax[0].set_ylabel("the ball is turned by, degrees")
    ax[0].set_title("What the rail does")
    ax[1].plot(x, taken, "o-", color=ORANGE)
    ax[1].set_yscale("log")
    ax[1].set_ylabel("share of the energy it takes")
    ax[1].set_title("What the rail feels")
    ax[1].text(4.2, 1e-3, "falls towards nothing", color=INK)
    for a in ax:
        a.set_xticks([0, 3, 6, 9], ["same as\nthe ball", "1,000\ntimes", "a million\ntimes", "a billion\ntimes"], fontsize=11)
        a.set_xlabel("how heavy the rail is")
        faint_grid(a)
    finish(fig, __file__, "Something can shape everything that meets it and feel almost nothing.", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
