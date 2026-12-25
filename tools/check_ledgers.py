#!/usr/bin/env python3
"""Hold every section's constraint ledger to its shape, and every F-tag to the box.

Each section carries a constraint ledger against the physics held fixed in the header,
just before its "In light of the others" subsection. Nothing checked that the ledgers
are there, that none is empty, or that the F-tags they use are the six the box defines.

This gate checks four things and fails on any of them.

1. Every section has exactly one "### Constraint ledger" heading.
2. Each ledger's first table row is a header of three columns.
3. No cell in a ledger's data rows is empty.
4. Every F-tag anywhere in docs/source names one of F1 to F6.

What it deliberately does not check is the thing that looks checkable and is not: that
each section's Keeps and Bends between them account for all six constraints exactly
once. Eleven sections legitimately name a constraint in both columns, because an idea
can keep one on one reading and bend it on another, and the ledger says which reading;
section 3 keeps F5 for the interpretations and bends it only in consciousness-dependent
collapse. Section 11's ledger reads "not applicable: each idea is historical". Four
ledgers, in sections 32 to 35, use columns of their own because their question is per
constraint rather than per theory. An invariant that fired on all of those would be
wrong about the study rather than about anything in it.

Run: python3 tools/check_ledgers.py
"""
import glob
import os
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "docs" / "source"
HEADING = "### Constraint ledger"
# ledgers whose columns are their own, with the heading each uses
OWN_COLUMNS = {
    "32_witnessing_past_and_present.md": "constraint",
    "33_which_universe.md": "held fixed",
    "34_older_ideas_refined.md": "held fixed",
    "35_where_consciousness_came_from.md": "held fixed",
}


def ledger_rows(lines, start):
    """The table rows of the ledger beginning at start, header first."""
    rows = []
    for line in lines[start + 1:]:
        if line.startswith("### "):
            break
        if not line.startswith("|"):
            continue
        if set(line.strip()) <= set("|-: "):
            continue
        rows.append([c.strip() for c in line.split("|")[1:-1]])
    return rows


def main():
    problems = []
    sections = sorted(glob.glob(str(SRC / "sections" / "*.md")))
    for path in sections:
        name = os.path.basename(path)
        lines = pathlib.Path(path).read_text(encoding="utf-8").split("\n")
        at = [k for k, line in enumerate(lines) if line.strip() == HEADING]
        if len(at) != 1:
            problems.append(f"{name}: {len(at)} constraint ledgers")
            continue
        rows = ledger_rows(lines, at[0])
        if not rows:
            problems.append(f"{name}: the ledger has no table")
            continue
        header = rows[0]
        if len(header) != 3:
            problems.append(f"{name}: the ledger header has {len(header)} columns")
        expected = OWN_COLUMNS.get(name, "Keeps")
        if header[0] != expected:
            problems.append(f"{name}: the ledger's first column is {header[0]!r}, "
                            f"expected {expected!r}")
        for number, row in enumerate(rows[1:], 1):
            if len(row) != 3:
                problems.append(f"{name}: ledger row {number} has {len(row)} cells")
                continue
            for column, cell in zip(header, row):
                if not cell:
                    problems.append(f"{name}: ledger row {number} has an empty "
                                    f"{column!r} cell")

    stray = []
    for path in sorted(glob.glob(str(SRC / "**" / "*.md"), recursive=True)):
        for number, line in enumerate(
                pathlib.Path(path).read_text(encoding="utf-8").split("\n"), 1):
            for match in re.finditer(r"\bF([0-9]+)\b", line):
                if not 1 <= int(match.group(1)) <= 6:
                    stray.append(f"{os.path.basename(path)}:{number}: F{match.group(1)}")
    problems += [f"{s} is not one of F1 to F6" for s in stray]

    if problems:
        print(f"{len(problems)} problem(s):")
        for p in problems:
            print("   ", p)
        return 1
    print(f"Constraint ledgers: {len(sections)}, one for each section, none with an "
          f"empty cell; {len(OWN_COLUMNS)} use columns of their own.")
    print("Every F-tag in docs/source names one of the six constraints the box defines.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
