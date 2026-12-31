"""Level 2 - The words, and the interpretation laid over them.

Status: [Established] for the survey figures; [Speculative] for what they
imply. Collecting what people were told, rather than what they made of it,
runs into a measured obstacle: the published record emphasises meaning more
than the experiencers' own words, and the experiencers emphasise it more still.
This toy puts numbers on that.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402

# Greyson 2023: 100 researchers and 100 experiencers described an NDE, and
# their descriptions were coded into four kinds of element.
GREYSON_N = 100
ELEMENTS = (
    ("physical circumstances", 77, 26, "p < .001, large effect"),
    ("phenomenological features", 99, 86, "p < .001, small effect"),
    ("meaning and interpretation", 22, 41, "p = .004, small effect"),
    ("aftereffects", 40, 48, "not significant"),
)
INEFFABLE = (4, 7)              # researchers, experiencers who raised it

# What a record has to contain for a verbatim quote to be recoverable.
REQUIREMENTS = (
    ("the words as the person reports hearing them", "rarely published verbatim"),
    ("when the account was recorded, against the event", "seldom stated"),
    ("whether the message came in words at all", "often not asked"),
    ("the interpretation, kept separately", "usually merged with the words"),
)


def survey_block():
    """What the two groups each put in."""
    print("Who describes what: 100 researchers against 100 experiencers")
    print()
    print(f"  {'element':30s} {'researchers':>12s} {'experiencers':>13s}   test")
    for name, res, exp, test in ELEMENTS:
        print(f"  {name:30s} {res:12d} {exp:13d}   {test}")
    print()
    meaning = next(e for e in ELEMENTS if e[0].startswith("meaning"))
    print(f"  Experiencers raise meaning {meaning[2] / meaning[1]:.2f} times as often"
          f" as researchers do,")
    print("  and researchers raise physical circumstances"
          f" {ELEMENTS[0][1] / ELEMENTS[0][2]:.1f} times as often.")
    print()
    print("  So the two literatures pull in opposite directions, and neither")
    print("  pulls toward the words. A researcher's account reaches for the")
    print("  circumstances, an experiencer's for the significance, and what was")
    print("  actually said sits between them with nobody reaching for it.")
    return meaning[2] / meaning[1], ELEMENTS[0][1] / ELEMENTS[0][2]


def ineffable_block():
    """The harder obstacle, which is not a reporting fault."""
    print()
    print("The obstacle that is not a reporting fault")
    print()
    res, exp = INEFFABLE
    print(f"  Ineffability was raised by {res} researchers and {exp} experiencers")
    print(f"  in the same survey, a difference that is not significant, and the")
    print("  earliest researchers in the field recorded that most experiencers")
    print("  call these experiences ineffable.")
    print()
    print("  That is the harder obstacle. A better interview cannot recover words")
    print("  from an experience the person says had none. Where a report says the")
    print("  message arrived without words, as 'direct knowing' or 'thought")
    print("  transfer', there is no verbatim text to collect, however carefully")
    print("  anyone asks. The request for the actual words is answerable for the")
    print("  subset that came in words and unanswerable for the rest, and no")
    print("  published count of the split was found. Toy 68.4's 13 people are the")
    print("  first: nine heard words, three understood without, one only felt it.")
    print()
    print("  Which makes the split itself the first thing to measure, and it is")
    print("  one question added to any existing interview schedule: did it come")
    print("  in words, and if so, what were they?")
    return exp / max(res, 1)


def requirement_block():
    """What a usable record would have to hold."""
    print()
    print("What a usable record would have to hold, and what it does hold")
    print()
    for need, state in REQUIREMENTS:
        print(f"  {need}")
        print(f"    in practice: {state}")
    print()
    print("  Four requirements, none of them routinely met. That is not a reason")
    print("  to doubt the reports; it is a reason the reports cannot answer this")
    print("  particular question yet, and the fix is cheap: four fields on a form.")
    return len(REQUIREMENTS)


def main(quick=False):
    print(toy_title(__file__))
    print()
    meaning_ratio, circumstance_ratio = survey_block()
    ineffable_ratio = ineffable_block()
    needs = requirement_block()

    names = [n for n, _, _, _ in ELEMENTS]
    res = [r for _, r, _, _ in ELEMENTS]
    exp = [e for _, _, e, _ in ELEMENTS]
    idx = np.arange(len(names))
    width = 0.38

    fig, ax = plt.subplots(figsize=(8.0, 4.2))
    ax.bar(idx - width / 2, res, width, color="0.3", label="researchers")
    ax.bar(idx + width / 2, exp, width, color="0.65", label="experiencers")
    ax.set_xticks(idx)
    ax.set_xticklabels([n.replace(" and ", "\nand ").replace(" ", "\n", 1)
                        for n in names], fontsize=8)
    ax.set_ylabel(f"of {GREYSON_N} descriptions")
    ax.set_title("Neither group reaches for what was said")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3, axis="y")
    savefig(fig, __file__)

    print()
    print(f"[figure] experiencers raise meaning {meaning_ratio:.2f} times as often"
          f" and researchers raise circumstances {circumstance_ratio:.1f} times")
    print(f"         as often, with ineffability raised by {INEFFABLE[1]} of"
          f" {GREYSON_N} experiencers; {needs} fields would fix the record")
    return meaning_ratio, circumstance_ratio, ineffable_ratio, needs


if __name__ == "__main__":
    main(quick=quick_flag())
