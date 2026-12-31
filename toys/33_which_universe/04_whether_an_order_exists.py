"""Level 4 - whether there is a fact about which thought came first.
Status: [Established] for the simultaneity arithmetic; [Derived here] for the comparisons.

"Real time" in real-time telepathy assumes there is a fact of the matter about
which of two events happened first. Relativity says that for two events
outside each other's light cones there is no such fact: observers in relative
motion put them in different orders. A distance-independent instant channel
links exactly such pairs, so every model universe in this section owes an
answer, and there are only two.

    serialise      the universe has a global now, so the order is a fact. The
                   price is a preferred frame, which toy 22.2 prices: the
                   channel's timing then swings with the sidereal day.
    do not         there is no fact about who thought first. "Real time" then
                   means only that the window is small, not that the order is
                   defined.

This toy measures the window. For a baseline L and a relative velocity v, two
frames disagree about simultaneity by

    dt = gamma v L / c^2,

which for an antipodal pair and the solar system's motion through the
microwave background is tens of microseconds. The toy then compares that
window against every instrument the claim is tested with.

The comparison is the useful part, and it cuts both ways.

    against human report   the window is thousands of times finer than a
                           conscious moment, so no one in the experiment could
                           ever notice the ambiguity. The question cannot be
                           settled by asking the people involved.
    against a clock        the window is thousands of times coarser than a
                           GPS-disciplined clock resolves, so a clock could
                           settle it, through a receiver with no person in it
                           (section 62 prices the arm with one).

It also closes one explanation off. The before-the-thought case in section 62
has the signal arriving half a second before the sender's own awareness, on
the scale of the readiness potential in section 20. A frame disagreement is
four orders too small to produce that, so relativity of simultaneity cannot
explain the precedence: a model that wants it has to put the precedence in its
physics, not in the choice of frame.

Last, the toy counts orderings. With no global now, n events inside the window
have no single history, and the number of orderings the parties could each
regard as correct can grow as fast as n!, which is the ordinary consistency problem of
any shared store without a global clock.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title, C  # noqa: E402

L_ANTIPODAL = 1.2742e7      # m, the Earth's diameter
L_CONTINENT = 4.0e6         # m
L_ROOM = 10.0               # m

VELOCITIES = (
    ("a walking pace", 1.4),
    ("the Earth's rotation", 4.65e2),
    ("the Earth's orbit", 2.98e4),
    ("the Sun through the microwave background", 3.6982e5),
)

INSTRUMENTS = (
    ("a readiness potential's lead", 0.5),
    ("a conscious moment", 0.3),
    ("the urge reported before a move", 0.2),
    ("a gamma cycle", 0.025),
    ("a GPS-disciplined clock", 1.0e-8),
)


def window(v, L):
    """The simultaneity disagreement between frames moving at v, baseline L."""
    gamma = 1.0 / math.sqrt(1.0 - (v / C) ** 2)
    return gamma * v * L / C ** 2


def window_block():
    print("How wide the ordering window is")
    out = {}
    for label, v in VELOCITIES:
        row = [window(v, L) for L in (L_ROOM, L_CONTINENT, L_ANTIPODAL)]
        print(f"  {label:42} room {row[0]:.3e} s  continent {row[1]:.3e} s"
              f"  antipodal {row[2]:.3e} s")
        out[label] = row[2]
    return out


def instrument_block(dt):
    print(f"\nWhat could see a {dt:.3e} s ambiguity, antipodally")
    out = {}
    for label, tau in INSTRUMENTS:
        ratio = tau / dt
        if ratio > 1.0:
            verdict = f"{ratio:.3e} times coarser, so it cannot see it"
        else:
            verdict = f"{1.0 / ratio:.3e} times finer, so it can"
        print(f"  {label:34} {tau:.3e} s   {verdict}")
        out[label] = ratio
    return out


def precedence_block(dt):
    print("\nWhether a frame choice could explain the before-the-thought case")
    lead = 0.5
    print(f"  the precedence to explain  {lead:.3e} s (section 20's readiness potential)")
    print(f"  the widest frame window    {dt:.3e} s")
    print(f"  short by a factor of       {lead / dt:.3e}, which is"
          f" {math.log10(lead / dt):.1f} orders")
    print("  so the precedence has to be in the physics, not in the frame.")
    return lead / dt


def ordering_block():
    print("\nHow many histories a universe without a global now allows")
    for n in (2, 3, 5, 10):
        print(f"  {n:2} events inside the window -> up to {math.factorial(n):,} orderings,"
              f" none of them the true one")
    print("  A model that wants one true order has to serialise, and serialising")
    print("  is a preferred frame, whose signature toy 22.2 already prices.")


def main(quick=False):
    print(f"{toy_title(__file__)}\n")
    windows = window_block()
    widest = max(windows.values())
    ratios = instrument_block(widest)
    shortfall = precedence_block(widest)
    ordering_block()

    assert ratios["a conscious moment"] > 1.0e3, "report must be far too coarse"
    assert ratios["a GPS-disciplined clock"] < 1.0e-3, "a clock must be far finer"
    assert shortfall > 1.0e3, "a frame window must fall far short of the precedence"

    if quick:
        return

    fig, ax = plt.subplots(figsize=(7.4, 4.0))
    for label, v in VELOCITIES:
        Ls = np.logspace(0.0, 7.2, 240)
        ax.loglog(Ls, [window(v, L) for L in Ls], label=label)
    for k, (label, tau) in enumerate(INSTRUMENTS):
        ax.axhline(tau, color="0.6", lw=0.8, ls=":")
        ax.text(1.3 * (10 ** (2.3 * k) if tau > 0.1 else 1), tau * 1.15, label, fontsize=7, color="0.35")
    ax.set_xlabel("baseline (m)")
    ax.set_ylabel("ordering window (s)")
    ax.set_title("How wide the disagreement about order is, and what could see it")
    ax.legend(fontsize=7, loc="lower right")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
