"""Level 1 - two sciences side by side, where each runs out, and what a missing concept would have to do.
Status: [Proposed here].

The numbers in block 1 are published. The placing of the gaps and the framework scores are this
section's own judgement, written out so that anyone can change them.

The author asks for physics and the science of the mind to be set beside each other, to see
where each is weak in a way that would leave room for something fundamental. Block 1 puts one
plain gauge on both, how many digits a field's best predictions get right:

    digits = -log10( |predicted - measured| / measured ).

Block 2 lists eight things that are missing and asks four questions of each. Block 3 scores six
existing frameworks on five things the author's idea asks of a concept underneath: 2 meets it,
1 partly, 0 not or silent.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402

# name, field, size of the miss as a fraction
RESULTS = (
    ("electron's magnetism, theory and measurement", "physics", 0.7e-12),
    ("Hall step, graphene and gallium arsenide", "physics", 0.86e-10),
    ("speed of a nerve impulse, 1952 theory", "mind", (21.2 - 18.8) / 21.2),
    ("patients with some awareness, found by one number", "mind", 1 - 0.947),
    ("size of a psychology effect when repeated", "mind", 0.5),
)

# name, physics answers (0 none, 1 part, 2 yes), mind science answers, likely to close by
# ordinary work (0 or 1), room for the author's idea (0 none, 1 some, 2 a good fit)
GAPS = (
    ("gravity and quantum theory don't join", 0, None, 1, 1),
    ("what 95 % of the universe is", 1, None, 1, 0),
    ("which brain process goes with awareness", None, 1, 1, 0),
    ("what a measurement does", 1, 0, 0, 1),
    ("why there is a present moment", 0, 1, 0, 2),
    ("what things are, beyond what they do", 0, 0, 0, 2),
    ("why anything is felt at all", 0, 0, 0, 2),
    ("psychic reports with no repeatable effect", 0, 0, 1, 0),
)
WORDS = {None: "not its subject", 0: "no answer", 1: "part of one"}
ROOM = {0: "none", 1: "some", 2: "a good fit"}


def digits_block():
    """How many digits each field's best results get right."""
    print("How exact is each field at its best?\n")
    out = [(name, field, -np.log10(miss)) for name, field, miss in RESULTS]
    for (name, field, d), (_, _, miss) in zip(out, RESULTS):
        print(f"  {field:<8} {name:<50} misses by {miss:.1e}, {d:4.1f} digits")
    best = {f: max(d for _, g, d in out if g == f) for f in ("physics", "mind")}
    print(f"\n  Best against best, physics is ahead by {best['physics'] - best['mind']:.0f} digits. Both fields are")
    print("  advanced, but they aren't equally exact, and the section shouldn't say they are.\n")
    return out


def gaps_block():
    """Which gaps both fields share, and where the author's idea would have work to do."""
    print("Eight gaps, and whether the idea fits (own judgement):\n")
    print(f"  {'gap':<44}{'physics':<17}{'mind science':<17}{'ordinary work?':<16}room")
    for name, p, m, ordinary, room in GAPS:
        print(f"  {name:<44}{WORDS[p]:<17}{WORDS[m]:<17}{'likely' if ordinary else 'not in sight':<16}{ROOM[room]}")
    shared = [g for g in GAPS if g[1] is not None and g[2] is not None]
    good = [g for g in GAPS if g[4] == 2]
    both = [g for g in good if g in shared]
    print(f"\n  Both fields face {len(shared)} of the {len(GAPS)}. The idea fits {len(good)} well, and all {len(both)} are shared.")
    print("  Those three ask what things ARE. None of them asks what pushes a particle, where")
    print("  physics is already tested. So the room is for what lies underneath, and not for a")
    print("  new force in the brain. A gap shows that there is room. It doesn't show what's in it.\n")
    return shared, good


NEEDS = ("beneath space and time", "source of matter, energy, mind", "already in what comes out",
         "not received by the brain", "untouched by a black hole")
FRAMEWORKS = {
    "a field in space": (0, 1, 1, 1, 0),
    "causal sets": (2, 1, 2, 0, 1),
    "spin networks": (2, 1, 2, 0, 1),
    "space from entanglement": (2, 1, 2, 0, 2),
    "Bohm's implicate order": (2, 2, 2, 2, 1),
    "Pauli and Jung's one reality": (2, 2, 2, 2, 1),
}
HAS_MATHS = {"a field in space": "yes", "causal sets": "yes", "spin networks": "yes",
             "space from entanglement": "yes", "Bohm's implicate order": "in part",
             "Pauli and Jung's one reality": "no"}


def score_block():
    """Print the judged table; the last column is the one that hurts."""
    print("Scores out of 10, judged by this study:\n")
    for i, need in enumerate(NEEDS, 1):
        print(f"  ({i}) {need}")
    print(f"\n  {'framework':<31}(1) (2) (3) (4) (5)  total  worked-out mathematics")
    totals = {}
    for name, marks in FRAMEWORKS.items():
        totals[name] = sum(marks)
        print(f"  {name:<31}" + "   ".join(str(m) for m in marks) + f"    {sum(marks):<7}{HAS_MATHS[name]}")
    print("\n  Those with full mathematics say nothing about mind. Those that speak of mind have")
    print("  no finished mathematics. That gap is where the new concept would go.\n")
    return totals


def main(quick=False):
    print(toy_title(__file__))
    print()
    results = digits_block()
    shared, good = gaps_block()
    totals = score_block()
    print(f"In one line: {len(shared)} shared gaps, {len(good)} of them open to the idea; best framework {max(totals.values())} of 10.\n")
    if quick:
        return
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.6), gridspec_kw={"width_ratios": [1, 1.5]})
    names = ["electron's magnetism", "Hall step in two\nmaterials", "speed of a nerve\nimpulse",
             "finding awareness\nin patients", "repeating a\npsychology effect"]
    colours = ["#2a6f97" if f == "physics" else "#d9a441" for _, f, _ in results]
    y = np.arange(len(names))[::-1]
    axes[0].barh(y, [d for _, _, d in results], color=colours)
    for yi, (_, _, d) in zip(y, results):
        axes[0].text(d + 0.2, yi, f"{d:.1f}", va="center", fontsize=9)
    axes[0].set_yticks(y, names, fontsize=8)
    axes[0].set_xlim(0, 14)
    axes[0].set_xlabel("digits right")
    axes[0].set_title("What each does best (blue physics, gold mind)", fontsize=10)
    shade = {None: "#e6e6e6", 0: "#b5482a", 1: "#e3b85c"}
    room_shade = {0: "#e6e6e6", 1: "#a9cbb5", 2: "#3f8f5f"}
    ax = axes[1]
    for row, (name, p, m, ordinary, room) in enumerate(GAPS):
        yy = len(GAPS) - 1 - row
        cells = ((WORDS[p], shade[p]), (WORDS[m], shade[m]),
                 ("likely", "#cfdbe6") if ordinary else ("not in sight", "#5d7c98"),
                 (ROOM[room], room_shade[room]))
        for col, (word, colour) in enumerate(cells):
            ax.add_patch(plt.Rectangle((col, yy), 0.96, 0.9, color=colour))
            dark = colour in ("#b5482a", "#3f8f5f", "#5d7c98")
            ax.text(col + 0.48, yy + 0.45, word, ha="center", va="center", fontsize=8,
                    color="white" if dark else "black")
    ax.set_xlim(0, 4)
    ax.set_ylim(0, len(GAPS))
    ax.set_yticks([len(GAPS) - 1 - i + 0.45 for i in range(len(GAPS))], [g[0] for g in GAPS], fontsize=8)
    ax.set_xticks([0.48, 1.48, 2.48, 3.48], ["physics", "science of\nthe mind", "closes by\nordinary work?", "room for\nthe idea"], fontsize=8)
    ax.xaxis.tick_top()
    ax.tick_params(length=0)
    for side in ax.spines.values():
        side.set_visible(False)
    fig.suptitle("What each science knows, and what each is missing", fontsize=10)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
