"""Level 1 - what psychics say, what the data show and what physics would need, step by step.
Status: [Proposed here].

One row per step. "Said by" counts traditions that did not learn the step from
each other: Sinclair, Warcollier and the 1985 manual count as one line of
teaching, mediums as a second, Highland seers a third, Buddhist and yoga texts a
fourth, shamans a fifth. The marks are this study's reading of the sources in
sources.md, not measurements. "Not tested" means nobody looked, not "no effect".
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

Y, M, F, N, Q = "yes", "mixed", "faded", "no gain seen", "not tested"
# step, lines of teaching that say it (of 5), said, data, physics, use in our version
ROWS = [
    ("works across distance and time", 4, Y, M, "needs a new idea: a level\nwith no 'where' or 'when'", "in first: target drawn later"),
    ("go quiet, turn from the senses", 4, Y, M, "ordinary: less inner noise", "in, against ordinary days"),
    ("a clear aim, then let go", 3, Y, Q, "needs something to act\nas the address", "in: one sealed session number"),
    ("fear, tiredness, drink spoil it", 3, Y, Q, "ordinary: more inner noise", "in: noted before each session"),
    ("a true one feels different", 3, Y, F, "ordinary, if a signal exists", "in as a test only"),
    ("an inner light comes first", 2, M, Q, "ordinary: eyes make their\nown faint light", "in: dim room, light noted"),
    ("pieces first, no names", 1, M, Q, "ordinary: weak signals\nlose their detail first", "in: sense words, naming box"),
    ("write or draw at once", 1, M, Q, "ordinary: memory rewrites", "in: sealed before the draw"),
    ("a gift, not taught", 1, M, M, "ordinary: people differ", "in later: many people, same test"),
    ("training brings it", 3, Y, N, "ordinary", "out"),
    ("someone there to send it", 2, M, N, "a known signal would do", "out: nobody knows"),
    ("people and danger come through best", 2, M, Q, "needs meaning to matter\nto the link", "kept for a later test"),
]
COL = {Y: "#257de0", M: "#a9cdf5", F: "#f0b429", N: "#c0392b", Q: "white"}


def main(quick=False):
    count = {k: sum(r[3] == k for r in ROWS) for k in (M, F, N, Q)}
    print(f"CROSS-REFERENCE, {len(ROWS)} STEPS")
    for step, k, said, data, phys, use in ROWS:
        print(f"  {step:36s} said by {k} of 5: {said:5s} data: {data:10s} physics: {phys.replace(chr(10), ' ')}; ours: {use}")
    print("  data column: " + ", ".join(f"{k} {v}" for k, v in count.items()))
    print(f"  steps that four of the five lines report: {sum(r[1] == 4 for r in ROWS)}; never tested on their own: {count[Q]}")
    fig, ax = plt.subplots(figsize=(15, 9.4))
    x = (4.6, 6.7, 8.3, 12.1)
    for i, (step, k, said, data, phys, use) in enumerate(ROWS):
        ax.axhline(i + 0.5, color="0.9", lw=1)
        ax.text(0, i, step, va="center", fontsize=12.5)
        ax.scatter(np.arange(5) * 0.26 + x[0], [i] * 5, s=80, c=[COL[Y] if j < k else "white" for j in range(5)], edgecolors=COL[Y])
        ax.scatter([x[1]], [i], s=230, c=COL[data], edgecolors="0.5" if data == Q else COL[data])
        ax.text(x[1] + 0.2, i, data, va="center", fontsize=11.5, color="0.3")
        ax.text(x[2] + 0.1, i, phys, va="center", fontsize=11.5, color="0.25")
        ax.text(x[3], i, use, va="center", fontsize=11.5, color="0.1")
    for xx, t in zip((0, x[0] - 0.1, x[1] - 0.15, x[2] + 0.1, x[3]), ("the step", "psychics say it\n(of 5 separate lines)", "the data", "physics", "in our version")):
        ax.text(xx, -0.95, t, fontsize=12.5, weight="bold", va="center")
    ax.set(xlim=(-0.1, 15.9), ylim=(len(ROWS) - 0.4, -1.5))
    ax.axis("off")
    savefig(fig, __file__)
    return count


if __name__ == "__main__":
    main(quick=quick_flag())
