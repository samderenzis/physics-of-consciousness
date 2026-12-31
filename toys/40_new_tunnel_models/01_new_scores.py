"""Level 1 - ten new candidates on section 17's nine traits, scored twice, then checked against witness counts.
Status: [Proposed here] (labels as in the README's label table).

ANALYSIS OF THIS STUDY. Scores use section 17's rule: 2 the structure gives the
trait by itself, 1 partly, inverted or only under extra assumptions, 0 absent.
Each new candidate is scored twice, once as it stands and once harshly, taking
the lower value wherever a cell could be argued down. The reasons are in the
section's table.

New candidates have an advantage S1 to S9 did not: they were drawn up with the
nine traits in view. So a high total here is not evidence. The second half of
the toy uses counts that the scoring never used, from Drab (1981) and Martial et
al. (2017): how people moved, who went back, when the tunnel and the border came.
A candidate that contradicts one of those counts is marked as failing it.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

TRAITS = ["tunnel shape", "dark, light at end", "light grows", "speed or pull", "sounds",
          "time distortion", "life review", "no return", "place beyond"]
OLD = {
    "S1 wormhole": [2, 1, 2, 0, 0, 1, 0, 0, 2], "S2 hovering": [2, 2, 0, 2, 0, 2, 0, 2, 0],
    "S3 free fall": [0, 1, 0, 1, 0, 1, 0, 2, 0], "S4 ER bridge": [1, 0, 0, 1, 0, 1, 0, 2, 1],
    "S5 inner horizon": [0, 1, 1, 1, 0, 2, 1, 2, 1], "S6 high speed": [2, 2, 0, 2, 0, 2, 0, 0, 0],
    "S7 photon rings": [1, 0, 1, 0, 0, 0, 0, 1, 1], "S8 cortical map": [2, 2, 2, 2, 1, 0, 0, 0, 0],
    "S9 tunnel vision": [2, 1, 0, 1, 0, 1, 0, 0, 1]}
# name: (scores as they stand, harsh scores)
NEW = {
    "N1 one front, many maps": ([2, 2, 2, 2, 2, 1, 2, 0, 0], [2, 2, 2, 2, 1, 0, 1, 0, 0]),
    "N2 lost station": ([1, 2, 2, 1, 2, 1, 1, 0, 1], [1, 2, 1, 1, 2, 0, 0, 0, 1]),
    "N3 throat with a wind": ([2, 1, 2, 2, 2, 1, 0, 2, 2], [2, 1, 2, 2, 1, 0, 0, 2, 2]),
    "N4 climb out of a well": ([2, 2, 2, 1, 0, 2, 0, 2, 2], [2, 2, 2, 1, 0, 1, 0, 1, 1]),
    "N5 sight coming back": ([2, 2, 2, 1, 1, 1, 0, 0, 1], [2, 1, 2, 1, 0, 1, 0, 0, 0]),
    "N6 rising through fog": ([1, 2, 2, 2, 0, 1, 0, 0, 2], [1, 1, 2, 1, 0, 0, 0, 0, 1]),
    "N7 merging drops": ([2, 1, 2, 2, 0, 0, 0, 2, 2], [1, 1, 2, 2, 0, 0, 0, 2, 1]),
    "N8 bubble": ([1, 1, 0, 0, 0, 0, 0, 2, 2], [0, 1, 0, 0, 0, 0, 0, 2, 1]),
    "N9 walker reads its wake": ([0, 0, 0, 1, 0, 0, 2, 1, 0], [0, 0, 0, 1, 0, 0, 1, 0, 0]),
    "N10 lost reference": ([2, 1, 0, 2, 0, 2, 0, 0, 1], [1, 0, 0, 2, 0, 1, 0, 0, 0])}

# witness counts the scoring did not use; +1 predicted, 0 silent, -1 contradicted
FACTS = [
    ("moving toward the light, not it toward them", "22 of 22 (Drab)"),
    ("mostly level, seldom upward", "48 level, 14 down, 5 up of 67 (Drab)"),
    ("some go back through, fully reversed", "8 of 67 (Drab)"),
    ("tunnel comes early, not last", "first in 36, last in 3 of 154 (Martial)"),
    ("border comes after the light", "border peaks 5th to 6th, tunnel 1st (Martial)"),
    ("simple noises only when circulation fails", "11 of 11 (Drab)"),
    ("some leave by an opening at the far end", "20 of 71 (Drab)")]
CHECK = {
    "N1 one front, many maps": [1, 0, 0, 1, 0, 1, 0], "N2 lost station": [0, 0, 0, 1, 0, 1, 0],
    "N3 throat with a wind": [1, 0, 1, 1, 1, 0, 1], "N4 climb out of a well": [1, 0, -1, 1, -1, 0, 1],
    "N5 sight coming back": [0, 0, 0, -1, 0, 1, 0], "N6 rising through fog": [1, -1, 0, 1, 0, 0, 1],
    "N7 merging drops": [1, 0, -1, 1, -1, 0, 1], "N8 bubble": [-1, 0, -1, 1, 0, 0, 0],
    "N9 walker reads its wake": [0] * 7, "N10 lost reference": [1, 0, 0, 1, 0, 0, 0]}


def verdicts():
    """A candidate holds up if its light grows and it contradicts none of the witness counts."""
    out = {}
    for n, (s, _) in NEW.items():
        bad = [FACTS[j][0] for j, v in enumerate(CHECK[n]) if v < 0]
        if s[2] < 2:
            bad.insert(0, "the light does not grow")
        out[n] = bad
    return out


def main(quick=False):
    names = list(OLD) + list(NEW)
    A = np.array([OLD[n] if n in OLD else NEW[n][0] for n in names])
    B = np.array([OLD[n] if n in OLD else NEW[n][1] for n in names])
    print("totals of 18, as scored and harshly (S1 to S9 are section 17's own scores, unchanged):")
    for i in np.argsort(-A.sum(1), kind="stable"):
        tail = "" if names[i] in OLD else f"   harsh {B[i].sum():2d}"
        print(f"  {names[i]:26s} {A[i].sum():2d}{tail}")

    g, draws = rng(40), 2000 if quick else 20000
    top = np.zeros(len(names))
    for _ in range(draws):
        t = np.clip(A + g.choice([-1, 0, 1], size=A.shape, p=[0.2, 0.6, 0.2]), 0, 2).sum(1)
        top[t == t.max()] += 1.0 / np.sum(t == t.max())
    print("share of draws won when every cell may slip by a point (20 % down, 20 % up):")
    print("  " + ", ".join(f"{names[i].split()[0]} {100 * top[i] / draws:.0f} %" for i in np.argsort(-top, kind="stable")[:5]))

    pairs = [(np.maximum(A[i], A[j]).sum(), np.maximum(B[i], B[j]).sum(), names[i], names[j])
             for i in range(len(names)) for j in range(i + 1, len(names))]
    print("best pairs taken together (section 17's best pair, S8 with S5, covers 15):")
    for a, b, i, j in sorted(pairs, key=lambda p: (-p[0], -p[1]))[:4]:
        print(f"  {i} + {j}: {a} of 18, harsh {b}")

    print("against witness counts the scoring did not use:")
    V = verdicts()
    held = [n for n in NEW if not V[n]]
    for n in NEW:
        print(f"  {n:26s} predicts {sum(v > 0 for v in CHECK[n])} of {len(FACTS)}; "
              + ("holds up" if not V[n] else "fails: " + "; ".join(V[n])))
    print(f"held up: {len(held)} of {len(NEW)}: " + ", ".join(held))

    fig, axes = plt.subplots(1, 2, figsize=(15, 7.6), gridspec_kw={"width_ratios": [1.25, 1]})
    order = np.argsort(-A.sum(1), kind="stable")
    ax = axes[0]
    ax.imshow(A[order], cmap="Blues", vmin=0, vmax=3.2, aspect="auto")
    for r, i in enumerate(order):
        for j in range(9):
            low = "" if A[i, j] == B[i, j] else f" ({B[i, j]})"
            ax.text(j, r, f"{A[i, j]}{low}", ha="center", va="center", fontsize=8,
                    color="white" if A[i, j] == 2 else "#191919")
    ax.set_xticks(range(9), TRAITS, rotation=35, ha="right", fontsize=8)
    ax.set_yticks(range(len(names)), [f"{names[i]}   {A[i].sum()}" for i in order], fontsize=8)
    for lab, i in zip(ax.get_yticklabels(), order):
        lab.set_fontweight("bold" if names[i] in NEW else "normal")
    ax.set_title("Nine traits, old and new (new in bold; harsh score in brackets)", fontsize=10)
    ax = axes[1]
    new = [names[i] for i in order if names[i] in NEW]
    M = np.array([[NEW[n][0][2] - 1 if NEW[n][0][2] != 1 else -1] + CHECK[n] for n in new])
    face = {1: "#257de0", 0: "#efefef", -1: "#dc3c3d"}
    for r in range(len(new)):
        for j in range(M.shape[1]):
            ax.add_patch(plt.Rectangle((j - 0.47, r - 0.45), 0.94, 0.9, color=face[int(M[r, j])]))
            ax.text(j, r, {1: "yes", 0: "silent", -1: "NO"}[int(M[r, j])], ha="center", va="center", fontsize=8,
                    color="#666666" if M[r, j] == 0 else "white")
    ax.set(xlim=(-0.5, M.shape[1] - 0.5), ylim=(len(new) - 0.5, -0.5))
    ax.set_xticks(range(M.shape[1]), ["light grows"] + ["moves toward light", "mostly level", "some go back",
                  "tunnel early", "border after light", "noise with failing\ncirculation", "leaves by far end"],
                  rotation=35, ha="right", fontsize=8)
    ax.set_yticks(range(len(new)), new, fontsize=8)
    ax.set_title("Does it agree with what witnesses did?", fontsize=10)
    for a in axes:
        a.spines[:].set_visible(False)
        a.tick_params(length=0)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
