#!/usr/bin/env python3
"""Hold each section's cross-reference paragraph to the synthesis matrix.

Every section ends with an "In light of the others" subsection saying what it shares with
other sections and where it conflicts with them. The synthesis matrix in 90_synthesis.md
is the exhaustive record of those relationships. Nothing compared the two.

The comparison only runs one way. A paragraph cannot name every section the matrix marks
for it, and should not: section 2 is marked related to 22 others, and a paragraph naming
all 22 would be a list rather than prose. The matrix is the record and the paragraph is
the editorial summary of it, so a marked pair the paragraph passes over is normal.

The other direction is a real fault. A paragraph that names a section the matrix leaves
blank asserts a relationship the record denies, and one of the two is wrong. Round 57 ran
this and found fifteen. Fourteen were relationships the matrix had missed, from section 8
leaning on section 19's measured cost of a spike to section 17's structures rendering
the located view of section 18, and all fourteen are now marked, with section 11's
conflict with section 20 added after it too. The fifteenth states an independence
rather than a relationship and is listed below with its reason.

This gate fails when a paragraph names an unmarked section. It also reports, without
failing, how much of each section's marked row its paragraph covers, which is a measure
of the summary and not a fault.

Run: python3 tools/check_cross_references.py
"""
import glob
import os
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "docs" / "source"
HEADING = "### In light of the others"
MARKS = {"+", "\u00b1", "\u00d7"}
# A mention that is not a claim of relatedness, read in context once. Section 9's
# paragraph says its view "does not need the anomalies of sections 13 and 20", and that
# if they existed they would fit it and their absence does not refute it. That states an
# independence rather than a relationship, so the matrix is right to leave it blank.
NOT_A_CLAIM = {(9, 20)}


def marked_pairs():
    lines = (SRC / "90_synthesis.md").read_text(encoding="utf-8").split("\n")
    at = next(k for k, line in enumerate(lines)
              if re.match(r"^\|\s*\|\s*1\s*\|\s*2\s*\|", line))
    columns = [int(c.strip()) for c in lines[at].split("|")[1:-1] if c.strip().isdigit()]
    pairs = set()
    for line in lines[at + 2:]:
        if not line.startswith("|"):
            break
        cells = [c.strip() for c in line.split("|")[1:-1]]
        head = re.match(r"\*\*(\d{1,2})\*\*", cells[0])
        if not head:
            continue
        row = int(head.group(1))
        for column, mark in zip(columns, cells[1:]):
            if mark in MARKS:
                pairs.add((min(row, column), max(row, column)))
    return pairs


def named_by(section, path):
    lines = pathlib.Path(path).read_text(encoding="utf-8").split("\n")
    at = next((k for k, line in enumerate(lines) if line.strip() == HEADING), None)
    if at is None:
        return None
    body = []
    for line in lines[at + 1:]:
        if line.startswith("### "):
            break
        body.append(line)
    blob = " ".join(body)
    found = {int(x) for x in re.findall(r"\bsections? (\d{1,2})\b", blob)}
    # "sections 4, 5, 14 and 15" names all four
    for match in re.finditer(r"\bsections ([\d,\s]*\d)\s*(?:and|,)\s*(\d{1,2})", blob):
        found |= {int(x) for x in re.findall(r"\d{1,2}", match.group(0))}
    found |= {int(x) for x in re.findall(r"#(\d{1,2})-", blob)}
    return {x for x in found if 1 <= x <= 39 and x != section}


def main():
    pairs = marked_pairs()
    problems, coverage = [], []
    for path in sorted(glob.glob(str(SRC / "sections" / "*.md"))):
        section = int(os.path.basename(path).split("_")[0])
        named = named_by(section, path)
        if named is None:
            problems.append(f"section {section} has no \"{HEADING[4:]}\" subsection")
            continue
        marked = {b for a, b in pairs if a == section} | {a for a, b in pairs if b == section}
        excused = {b for a, b in NOT_A_CLAIM if a == section}
        excused |= {a for a, b in NOT_A_CLAIM if b == section}
        for other in sorted(named - marked - excused):
            problems.append(f"section {section}'s paragraph names section {other}, "
                            "which the matrix leaves blank")
        coverage.append((section, len(named & marked), len(marked)))

    if problems:
        print(f"{len(problems)} problem(s):")
        for p in problems:
            print("   ", p)
        return 1

    print(f"Matrix pairs: {len(pairs)}. Every section named in an \"{HEADING[4:]}\" "
          "paragraph is a pair the matrix marks.")
    named_total = sum(c for _, c, _ in coverage)
    marked_total = sum(m for _, _, m in coverage)
    print(f"Those paragraphs name {named_total} of the {marked_total} marked ends, "
          f"{100.0 * named_total / marked_total:.0f} per cent, which is the summary "
          "doing its job and not a fault.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
