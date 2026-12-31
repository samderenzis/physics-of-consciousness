"""Level 5 - What it would cost to settle each version, and where each one stands after this round.

Status: [Proposed here] The costs are rough and ours. Minutes per person are guesses.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import plt, quick_flag  # noqa: E402
from _weird import GREEN, INK, ORANGE, RED, SOFT, YELLOW, blank, finish  # noqa: E402


# name, where it stands, people, minutes each, what is needed
VERSIONS = [
    ("Quiet form", "never", None, None, "nothing can test it"),
    ("Thread that pushes", "sunk", None, None, "sunk, if a magnet counts as joined"),
    ("Two-way passage", "sunk", None, None, "sunk by 57 accounts (not blind)"),
    ("Tide", "lost", 0, 0, "lost one test; data for a far better one exist"),
    ("Felt form", "tie", 60, 240, "57 tones in the deepest anaesthesia"),
    ("Kept mark", "open", 208, 10, "two locked puzzles, one solved by a million"),
    ("Rail", "open", 60, 180, "six felt qualities, each measured to 5 %"),
    ("Closing passage", "open", 220, 60, "the question sheet"),
    ("Window", "open", 220, 60, "the question sheet"),
    ("Finished book", "tie", 280, 300, "6,900 tries for each of two coins, at a 5 % edge"),
    ("Spots", "open", None, None, "needs a rule for what makes a spot"),
]


def main(quick=False):
    color = {"never": "#c9c9c9", "sunk": RED, "lost": ORANGE, "tie": YELLOW, "open": GREEN}
    fig, ax = plt.subplots(figsize=(11.2, 7))
    for i, (name, state, people, minutes, need) in enumerate(VERSIONS):
        hours = None if people is None else people * minutes / 60
        print(f"{name:20s} {state:6s} " + (f"{hours:7,.0f} person-hours  " if hours is not None else "      -              ") + need)
        ax.add_patch(plt.Rectangle((0, -i), 1.0, .8, color=color[state]))
        ax.text(.5, -i + .4, state, ha="center", va="center", color="white" if state in ("sunk", "open", "lost") else INK, fontweight="bold")
        ax.text(-.08, -i + .4, name, ha="right", va="center", fontsize=14)
        ax.text(1.12, -i + .4, need + ("" if not hours else f"  ({hours:,.0f} hours of people's time)"), va="center", color=SOFT)
    cheap = [v[0] for v in VERSIONS if v[2] is not None and v[2] * v[3] / 60 <= 240]
    print(f"within 240 person-hours, a student project: {len(cheap)} ({', '.join(cheap)})")
    ax.set_xlim(-2.1, 6.2)
    ax.set_ylim(-len(VERSIONS) + .9, 1)
    blank(ax)
    finish(fig, __file__, "Where the eleven versions stand, and what would settle each one.", 66)
    if quick:
        print("  (quick mode changes nothing here)")


if __name__ == "__main__":
    main(quick=quick_flag())
