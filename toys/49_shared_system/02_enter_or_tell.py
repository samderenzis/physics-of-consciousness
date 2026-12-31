"""Level 2 - enter or tell: the mirror between a black hole and somebody else's experience.
Status: [Proposed here] (labels as in the README's label table).

Two yes-or-no questions about any inside: can an outsider go in, and can what is
inside tell the outside? Four answers, and relativity fills all four:
  both       ordinary places;           go in, never tell   a black hole;
  tell, but never go in   the time reverse of a black hole, and most galaxies we see;
  neither    places beyond both cosmic horizons.
Part 1 sends light rays in and out of a hole, dr/dv = (1 - r_s/r)/2 outward and
instant inward, then runs the film backwards. Part 2 works out how much of the
visible universe is in the third box, from
  d_event = c int_t0^inf dt/a,   d_seen = c int_0^t0 dt/a  (Planck 2018 values).
Placing somebody else's experience in the third box is this study's reading: signals
go into a person freely, and it is only another WITNESS who cannot go in.
"""
import os
import sys

from scipy.integrate import quad

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig  # noqa: E402

H0, OM, OR = 67.4, 0.315, 9.2e-5            # km/s/Mpc, matter, radiation
GLY = 977.8 / H0                            # Hubble distance in billions of light-years
BLUE, ORANGE, GREY = "#257de0", "#f47230", "#8a8984"


def ray_reaches(start, goal, reverse, steps):
    """Does a light ray from `start` ever get to `goal` (radii in r_s)? Going in is instant on this clock."""
    if reverse:                              # the film backwards: a ray a -> b becomes b -> a
        return ray_reaches(goal, start, False, steps)
    if goal < start:
        return True
    r, dv = start, 0.01
    for _ in range(steps):
        r += dv * 0.5 * (1 - 1 / r)
        if r >= goal:
            return True
        if r <= 0.05:
            return False
    return False


def cosmic():
    e = lambda a: np.sqrt(OR / a ** 4 + OM / a ** 3 + 1 - OM - OR)  # noqa: E731
    seen = quad(lambda a: 1 / (a * a * e(a)), 0, 1, limit=200)[0]
    event = quad(lambda a: 1 / (a * a * e(a)), 1, np.inf)[0]
    return seen * GLY, event * GLY


def card(ax, x, y, head, lines, colour, strong=False):
    ax.add_patch(plt.Rectangle((x, y), 0.96, 0.94, facecolor=colour, alpha=0.16 if strong else 0.06, lw=0))
    ax.text(x + 0.05, y + 0.80, head, fontsize=11, weight="bold", va="center")
    for k, s in enumerate(lines):
        ax.text(x + 0.05, y + 0.62 - 0.125 * k, s, fontsize=9.6, va="center", color="#3a3a38")


def frame(ax, title, cols, rows, top, side):
    ax.set_xlim(-0.02, 2)
    ax.set_ylim(-0.02, 2)
    ax.set_xticks([0.48, 1.48], cols, fontsize=10)
    ax.set_yticks([0.47, 1.47], rows, fontsize=10, rotation=90, va="center")
    ax.xaxis.tick_top()
    ax.xaxis.set_label_position("top")
    ax.set_xlabel(top, fontsize=10)
    ax.set_ylabel(side, fontsize=10)
    ax.tick_params(length=0)
    ax.set_title(title, fontsize=11.5, loc="left", pad=12)
    for s in ax.spines.values():
        s.set_visible(False)


def main(quick=False):
    steps = 4000 if quick else 40000
    for name, rev in (("black hole", False), ("the film backwards", True)):
        print(f"  {name}: light gets from outside in: {ray_reaches(2.0, 0.9, rev, steps)};  from inside out: {ray_reaches(0.9, 2.0, rev, steps)}")
    print(f"  control, both places outside: out {ray_reaches(1.5, 3.0, False, steps)}, in {ray_reaches(3.0, 1.5, False, steps)}")
    seen, event = cosmic()
    share = 1 - (event / seen) ** 3
    print(f"  we see out to {seen:.1f} billion light-years; nothing sent from here now ever gets past {event:.1f}")
    print(f"  share of the visible universe that can tell us of its past and can never be reached: {100 * share:.1f} %")

    fig, axs = plt.subplots(1, 2, figsize=(13.2, 5.9))
    ax = axs[0]
    frame(ax, "1. The mirror", ["no", "yes"], ["no", "yes"], "Can a witness go in?", "Can the inside tell us?")
    ax.text(0, -0.12, " ", fontsize=9)
    card(ax, 0, 1, "Someone else's experience", ["They can tell you. You can't", "go in and check.", "Also a white hole (never seen)", f"and {100 * share:.0f} % of the universe we see"], BLUE, True)
    card(ax, 1, 1, "Ordinary places", ["A house, a sealed box, a cell,", "a locked computer once", "you have the key"], GREY)
    card(ax, 0, 0, "Out of all contact", ["Places beyond both", "cosmic horizons"], GREY)
    card(ax, 1, 0, "Inside a black hole", ["You could go in and look.", "You could never tell anyone."], ORANGE, True)
    ax = axs[1]
    frame(ax, "2. What we have, and what is missing", ["no", "yes"], ["no", "yes"], "Is there a witness who can report?", "Are the laws known?")
    card(ax, 0, 1, "Inside a black hole", ["Relativity says what you", "would see, second by second.", "No one can confirm it."], ORANGE, True)
    card(ax, 1, 1, "Ordinary places", ["Laws and witnesses both,", "so each can check the other"], GREY)
    card(ax, 0, 0, "Out of all contact", ["Neither"], GREY)
    card(ax, 1, 0, "Experience", ["Eight billion witnesses.", "No law yet says what a given", "brain state should feel like."], BLUE, True)
    fig.text(0.05, 0.012, "The mirror is about witnesses, not signals: sights and sounds go into a person freely, but nobody else can go in and have the experience.", fontsize=9.6, color="#3a3a38")
    fig.subplots_adjust(bottom=0.1)
    fig.suptitle("[Proposed here] A black hole and an experience are closed in opposite ways", fontsize=12, x=0.01, ha="left")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
