#!/usr/bin/env python3
"""Hold the tables to what GitHub will actually render.

A markdown table is a header, a separator, and then its rows, with no blank
line anywhere inside it. Break that run with a blank line and the rows below
the break are no longer part of any table: they have no header above them, so
the parser stops treating them as a table and prints them as a paragraph, every
pipe character showing.

The corrections table on the running page carried such a break. Thirty-four of
its rows rendered as a table and the last six rendered as a wall of pipes, on
the published page, for as long as the page existed. Nothing here noticed. The
source was valid markdown, the build reproduced it exactly, every gate passed,
and the six rows that did not render were the most recent corrections, which
are the ones a reader checking a quoted figure would most want.

That is the same failure the mathematics gate was written for: the source is
well formed, the build is faithful, and the renderer still shows the reader
something else. This gate reads every run of table rows in the sources and
requires each to begin with a header and a separator.

It also checks that the cells in a row match the header's count, which catches
a pipe typed into a cell or a column quietly dropped. Rows carrying mathematics
are exempt from that count, because a formula may legitimately contain a pipe.

What it cannot do is tell you whether a table says anything true, or whether
the figures in it match the toys. Other gates do that. This one checks that the
rows reach the reader as rows.
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "docs", "source")

SEPARATOR = re.compile(r"^\|[\s\-:|]+\|?$")


def cells(line):
    """Cells of a table row, ignoring the outer pipes and any escaped pipe in a cell."""
    return [c for c in line.replace("\\|", "\0").strip().strip("|").split("|")]


def blocks(lines):
    """Yield (start_line_number, [lines]) for each run of consecutive table rows."""
    run, start = [], None
    for number, line in enumerate(lines, 1):
        if line.startswith("|"):
            if not run:
                start = number
            run.append(line)
        elif run:
            yield start, run
            run, start = [], None
    if run:
        yield start, run


def check(path, problems):
    rel = os.path.relpath(path, ROOT)
    lines = open(path, encoding="utf-8").read().split("\n")
    found = 0
    for start, run in blocks(lines):
        found += 1
        if len(run) < 2 or not SEPARATOR.match(run[1]):
            problems.append(
                f"{rel}:{start}: a run of {len(run)} table row"
                f"{'' if len(run) == 1 else 's'} with no header and separator above it. "
                "GitHub prints these as a paragraph of pipes, not as a table; a blank line "
                "inside a table is the usual cause.")
            continue
        if SEPARATOR.match(run[0]):
            problems.append(f"{rel}:{start}: a separator row where the header should be.")
            continue
        width = len(cells(run[0]))
        for offset, row in enumerate(run[2:], start=start + 2):
            if "$" in row:
                continue
            if len(cells(row)) != width:
                problems.append(
                    f"{rel}:{offset}: {len(cells(row))} cells against the header's {width}.")
    return found


def main():
    problems = []
    found = 0
    for path in sorted(glob.glob(os.path.join(SRC, "**", "*.md"), recursive=True)):
        found += check(path, problems)
    if problems:
        print(f"Tables as GitHub renders them: {len(problems)} problems")
        for problem in problems:
            print(" - " + problem)
        return 1
    print(f"Tables as GitHub renders them: {found} tables, each beginning with a header and a "
          "separator, so every row reaches the reader as a row.")
    print("Whether a table is correct is a separate question, and not this gate's.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
