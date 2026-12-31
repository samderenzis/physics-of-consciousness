#!/usr/bin/env python3
"""Label gate: every claim in the claim subsections of sections 1 to 34 carries a status label.

  python tools/check_labels.py           # list unlabelled claims; exit 1 if any
  python tools/check_labels.py --count   # print only the total

Every section, 1 to 34, is labelled claim by claim (sections 1 to 12 since
the final v0.5 pass, 25 to 34 since they were added, 13 to 24 from the start).
In their claim subsections (headings starting "Extrapolated properties",
"Extrapolation", "Predictions", "Evidence for", "Physics the mechanism rests on"
or "Empirical support"), every list item and every table row must carry a
label: a tag **[E]**, **[C]**, **[S]** or **[P]** (also **[C/S]**), or one of
the bold labels **Established**, **Contested**, **Speculative** or
**Proposed here**. Labels in lower case do not count, so the case stays
normalised. The source files in docs/source/sections/ are checked, not the
generated README.

Every toy must also carry a docstring line "Status: [Label] ..." with one of
the four labels; toys/_common.savefig puts the same label at the start of the
toy's figure title.
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLAIM_HEADINGS = ("Extrapolated properties", "Extrapolation", "Predictions", "Evidence for",
                  "Physics the mechanism rests on", "Empirical support")
LABEL = re.compile(r"\*\*\[(?:E|C|S|P|C/S)\]\*\*|\*\*(?:Established|Contested|Speculative|Proposed here)\b")
ITEM = re.compile(r"\s*(?:[-*]|\d+\.) ")
FIRST, LAST = 1, 89


def scan():
    missing = []
    for path in sorted(glob.glob(os.path.join(ROOT, "docs", "source", "sections", "*.md"))):
        num = int(os.path.basename(path)[:2])
        if not FIRST <= num <= LAST:
            continue
        heading, fence = None, False
        with open(path, encoding="utf-8") as fh:
            for n, line in enumerate(fh, 1):
                if line.lstrip().startswith("```"):
                    fence = not fence
                if fence:
                    continue
                if line.startswith("### "):
                    heading = line[4:].strip()
                    continue
                if not heading or not heading.startswith(CLAIM_HEADINGS):
                    continue
                is_item = bool(ITEM.match(line))
                is_row = line.startswith("|") and not re.match(r"\|[\s|:-]*\|\s*$", line)
                if is_row:
                    # skip the header row: the next line of a table header is the separator
                    pass
                if (is_item or is_row) and not LABEL.search(line):
                    missing.append((os.path.relpath(path, ROOT), n, heading, line.strip()[:90]))
    # drop table header rows (a row followed by a separator line)
    out = []
    for rel, n, heading, text in missing:
        with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
            lines = fh.read().split("\n")
        nxt = lines[n] if n < len(lines) else ""
        if text.startswith("|") and re.match(r"\|[\s|:-]*\|\s*$", nxt):
            continue
        out.append((rel, n, heading, text))
    return out


TOY_LABELS = ("Established", "Contested", "Speculative", "Proposed here")


def scan_toys():
    bad = []
    for path in sorted(glob.glob(os.path.join(ROOT, "toys", "[0-9][0-9]_*", "[0-9][0-9]_*.py"))):
        with open(path, encoding="utf-8") as fh:
            head = fh.read(4000)
        m = re.search(r"^Status: \[([^\]]+)\]", head, re.M)
        if not m or m.group(1) not in TOY_LABELS:
            bad.append((os.path.relpath(path, ROOT), 1, "toy docstring", "no valid Status: [Label] line"))
    return bad


def main():
    missing = scan() + scan_toys()
    if "--count" in sys.argv:
        print(len(missing))
        return 1 if missing else 0
    for rel, n, heading, text in missing:
        print(f"{rel}:{n} [{heading}] {text}")
    print(f"\n{len(missing)} unlabelled claims" if missing else f"Every claim in the labelled lists of sections {FIRST} to {LAST}, and every toy, carries a label: gate passes.")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
