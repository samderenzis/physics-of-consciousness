#!/usr/bin/env python3
"""Hold each toy's per-toy limits note to the toy it describes.

Every toy carries a limits note in docs/source/limits.tsv, printed under the toy on its
section's page, saying what its choices cost. A note is prose about code, so it drifts the way
any such prose drifts: the toy's constant changes and the note keeps the old figure.
Nothing checked that.

This gate checks two things and fails on the first.

1. Every toy on disk has exactly one limits entry, and every entry names a toy that
   exists. A renumbered toy would otherwise lose its note silently.
2. It then reports, without failing, every number a note quotes that does not appear in
   its toy's source. Most are benign: a version number such as IIT 4.0, a reference to
   another toy or an open check, a rounding of a figure the toy computes, or a figure
   the toy prints at run time and does not hold as a literal. Those are listed below
   with the reason, so a later run does not judge them again. Anything not on that list
   is worth reading, which is how the one error this gate has found was found: toy
   32.5's note said its figures were 14.5 per cent smaller than toy 22.5's, where
   22.5's note said its own were 14.5 per cent larger. Both cannot hold, because 1,106
   against 966 is 14.5 per cent up and 12.7 per cent down.

Run: python3 tools/check_limits_figures.py
"""
import os
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

NUMBER = re.compile(r"(?<![\w.])\d+(?:\.\d+)?(?:e[-+]?\d+)?(?![\w])")

# Numbers a note quotes for a reason that has nothing to do with the toy's own constants.
# Each was read in context once and the reason is kept here.
JUDGED = {
    ("02/02", "3.0"): "the version number of IIT 3.0",
    ("02/02", "4.0"): "the version number of IIT 4.0",
    ("02/03", "4.0"): "the version number of IIT 4.0",
    ("15/04", "0.40"): "the toy writes the same threshold as 0.4",
    ("16/03", "29"): "a reference to open check 29",
    ("19/02", "1.49"): "an exponent the toy fits at run time; its output prints 1.49",
    ("19/02", "1.72"): "an exponent the toy fits at run time; its output prints 1.72",
    ("62/05", "14.5"): "a comparison with toy 32.5 worked out in the prose",
    ("62/05", "32.5"): "a reference to toy 32.5",
    ("32/04", "560"): "the rounding of the 560.41 the toy computes",
    ("32/05", "12.7"): "a comparison with toy 62.5 worked out in the prose",
    ("32/05", "14.5"): "the same comparison read from the other end",
    ("32/05", "62.5"): "a reference to toy 62.5",
    ("33/01", "216"): "the rounding of the 216.24 the toy computes",
    ("33/02", "37"): "a reference to open check 37",
}


def toys_on_disk():
    found = {}
    for folder in sorted(os.listdir(ROOT / "toys")):
        if not folder[:1].isdigit():
            continue
        section = int(folder.split("_")[0])
        for name in sorted(os.listdir(ROOT / "toys" / folder)):
            if name.endswith(".py"):
                found[f"{section:02d}/{int(name.split('_')[0]):02d}"] = (
                    ROOT / "toys" / folder / name)
    return found


def main():
    import build_readme

    notes = build_readme.load_limits()
    toys = toys_on_disk()

    problems = []
    for key in sorted(set(toys) - set(notes)):
        problems.append(f"toy {key} has no limits entry")
    for key in sorted(set(notes) - set(toys)):
        problems.append(f"limits entry {key} names no toy on disk")
    if problems:
        print(f"{len(problems)} problem(s):")
        for p in problems:
            print("   ", p)
        return 1

    unjudged = []
    quoted = 0
    for key in sorted(notes):
        code = toys[key].read_text(encoding="utf-8")
        for match in NUMBER.finditer(notes[key]):
            number = match.group(0)
            # a small integer in prose is a count, not a constant
            if number.isdigit() and int(number) <= 12:
                continue
            quoted += 1
            if number in code or (key, number) in JUDGED:
                continue
            unjudged.append((key, number))

    print(f"Limits notes: {len(notes)}, one for each of the {len(toys)} toys.")
    print(f"Numbers quoted in those notes: {quoted}. Absent from their toy's source and "
          f"not yet judged: {len(unjudged)}; {len(JUDGED)} judged ones are recorded in "
          "the file with the reason.")
    for key, number in unjudged:
        print(f"    {key}  {number}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
