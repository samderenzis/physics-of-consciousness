#!/usr/bin/env python3
"""Count what the study's own falsifiers state, and hold the count the methods prints.

Every section lists its predictions and falsifiers. The study's case for taking anomalous
claims seriously is that it says what would refute each one, so it is fair to ask the same
of its own list: can each falsifier actually be missed?

This gate sorts the bullets three ways and fails if the totals move without the methods
page moving with them.

1. Stating a number or a formula a measurement could come out against.
2. Saying outright that nothing is predicted, which is the honest answer for pure
   panpsychism, for the free energy principle as a principle, and for an idle hidden
   property. Each of those is labelled where it appears.
3. Giving a direction with no magnitude: an effect should appear, or a region should
   carry the content, with no size and no sample. A null of any size then reads as a
   failure to find rather than as a refutation, which is the fault this study diagnoses
   in other people's nulls. Open check 46 keeps these as work to do.

The third group is not an error to fix today, so this gate fails only when the counts
stop matching the sentence in the methods that prints them.

Run: python3 tools/check_falsifiers.py
"""
import glob
import os
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "docs" / "source"
HEADING = "### Predictions and falsifiers"
NUMBER = re.compile(r"\d")
MATHS = re.compile(r"\$[^$]*\$")
LABEL = re.compile(r"\*\*\[[A-Z]\]\*\*")
# phrases that state outright that nothing is predicted
NOTHING_PREDICTED = ("makes no prediction", "not falsifiable", "no measurable departure",
                     "no experiment can", "predicts no ", "would be undermined",
                     "would be in trouble", "none has been found",
                     "not yet testable")

# A magnitude can be written in words rather than digits, and round 60 found four
# bullets that stated one that way. These are magnitudes, not counting words: "the
# two cutoffs" and "the two traits" say how many things there are, not how large an
# effect is, so bare number words are deliberately left out of this pattern.
WORD_MAGNITUDE = re.compile(
    r"\b(?:pico|nano|micro|milli|femto)(?:tesla|second|volt|metre|meter)s?\b"
    r"|\bEarth's field\b"
    r"|\border(?:s)? of magnitude\b",
    re.IGNORECASE,
)


# A falsifier that one clear instance would settle needs no sample size, because no
# sample is involved: a logical requirement, an existence challenge, or an observation
# that is decisive on its own. Round 62 read the 23 bullets that stated no magnitude and
# found eight of that kind, so the three-way sort was asking the wrong question of them.
# Each is recorded here with the distinctive phrase that finds it and the reason, in the
# same way check_limits_figures.py records a judged figure. A bullet is listed here only
# when a sample size is the wrong question, never when the number is merely unknown.
ONE_SHOT = {
    (3, "never looked at by anyone"):
        "one recorded difference settles it, and the tests report none",
    (13, "shrink toward chance as preregistration"):
        "a trend across the published record, which the bullet reports",
    (16, "must survive complementarity"):
        "a consistency requirement on descriptions, not a measurement",
    (19, "tracks energy flow density in all states"):
        "already falsified as a sufficient condition by generalised seizures",
    (21, "bubble-collision disc"):
        "one disc on the microwave sky settles it; section 21 gives the bound",
    (24, "never exceeds the dimension of the brain model"):
        "one report above the model's dimension refutes it",
    (33, "complete record of the universe's own past"):
        "a counting argument, proved in the section rather than measured",
    (33, "returns the truth value of a belief"):
        "an existence challenge: one procedure settles it",
    (45, "More pattern than its tones"):
        "already falsified for the two recordings tried, on a measure fixed beforehand",
    (52, "No steer for free will at no cost"):
        "a consistency requirement on three claims, not a measurement",
    (64, "a telepathy test that works, with receivers who gain"):
        "an existence challenge: one working test settles it",
    (66, "found to have almost no wiring left"):
        "one person who becomes clear without the wiring refutes it",
    (66, "**No key opens.**"):
        "one sealed key opened by a message settles it",
    (71, "one true gap, tested while it lasts"):
        "one gap in awareness shown while it lasts refutes the thread",
    (71, "a cause is ever found that makes one arrangement conscious"):
        "a question of whether such a cause exists, not of how large it is",
    (71, "with no change at all in the brain"):
        "one such change settles it",
    (72, "goes missing for good"):
        "one lost charge, or one lost amount of energy, settles it",
    (72, "**The mirror half.**"):
        "one detection of early ripples, or of a third weight, settles it",
}


def one_shot_reason(section, line):
    for (at, phrase), reason in ONE_SHOT.items():
        if at == section and phrase in line:
            return reason
    return None


def bullets():
    for path in sorted(glob.glob(str(SRC / "sections" / "*.md"))):
        section = int(os.path.basename(path).split("_")[0])
        lines = pathlib.Path(path).read_text(encoding="utf-8").split("\n")
        for at in [k for k, line in enumerate(lines) if line.startswith(HEADING)]:
            for line in lines[at + 1:]:
                if line.startswith("### "):
                    break
                if line.startswith("- "):
                    yield section, line


def sort_them():
    sized, none, one_shot, bare = [], [], [], []
    for section, line in bullets():
        body = LABEL.sub("", line)
        if (NUMBER.search(body) or MATHS.search(body)
                or WORD_MAGNITUDE.search(body)):
            sized.append((section, line))
        elif any(p in line.lower() for p in NOTHING_PREDICTED):
            none.append((section, line))
        elif one_shot_reason(section, line):
            one_shot.append((section, line))
        else:
            bare.append((section, line))
    return sized, none, one_shot, bare


def main():
    sized, none, one_shot, bare = sort_them()
    total = len(sized) + len(none) + len(one_shot) + len(bare)
    methods = (SRC / "03_methods.md").read_text(encoding="utf-8")
    # Open check 46 prints the same counts, and until round 63 nothing held it to them:
    # it had drifted three rounds behind while the methods page stayed right.
    checks = (SRC / "95_open_checks.md").read_text(encoding="utf-8")
    problems = []
    # Spelled, because the methods page writes this one count in words.
    SPELLED = {6: "Six", 7: "Seven", 8: "Eight", 9: "Nine", 10: "Ten",
               11: "Eleven", 12: "Twelve", 13: "Thirteen", 14: "Fourteen", 15: "Fifteen",
               16: "Sixteen"}
    spelled = SPELLED.get(len(none), str(len(none)))
    for phrase in (f"list {total} of them", f"{len(sized)} state a number or",
                   f"{spelled} say outright that nothing is predicted",
                   f"{len(one_shot)} would be settled by one clear instance",
                   f"The remaining {len(bare)} give a direction without a magnitude"):
        if phrase not in methods:
            problems.append(f"the methods page does not say {phrase!r}")
    for phrase in (f"{len(sized)} state a number or",
                   f"The other {len(bare)} say an effect should"):
        if phrase not in checks:
            problems.append(f"open check 46 does not say {phrase!r}")
    if problems:
        print(f"{len(problems)} problem(s):")
        for p in problems:
            print("   ", p)
        return 1
    print(f"Falsifiers: {total}. {len(sized)} state a number or a formula, {len(none)} "
          f"state outright that nothing is predicted, {len(one_shot)} would be settled by "
          f"one clear instance, {len(bare)} give a direction with no magnitude.")
    print(f"The methods page and open check 46 print the same counts. The {len(bare)} that give "
          "a direction with no magnitude are open check 46.")
    by_section = {}
    for section, _ in bare:
        by_section[section] = by_section.get(section, 0) + 1
    worst = sorted(by_section.items(), key=lambda kv: -kv[1])[:6]
    print("Most to do:", ", ".join(f"section {s} ({c})" for s, c in worst))
    return 0


if __name__ == "__main__":
    sys.exit(main())
