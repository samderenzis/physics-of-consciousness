#!/usr/bin/env python3
"""Find distinctive figures that two sections both state and the registry does not hold.

docs/source/shared.tsv is the registry of quantities more than one section uses, and
tools/check_shared.py holds each of them to one value. That gate can only protect what
someone thought to register, so the registry has a blind spot shaped exactly like itself:
a figure reused in four sections that nobody listed is reused in four sections with
nothing watching it. This tool is the other half. It reads every section file, pulls out
every distinctive number, and reports the ones that appear in more than one section and
are not in the registry.

What counts as distinctive, and why the filter is strict: a study this long states
hundreds of numbers, and most repetitions are coincidence. A number qualifies when it
carries three or more significant digits or is written in scientific notation, which
keeps a derived figure like 1,198 or 0.0178 and drops 500, 0.05 and 1.00. Years between
1850 and 2026 are dropped as citations, and so are cross-references to a section, a toy
or an open check, which are numbers about the document rather than about the world.

The output is a list to judge, not a list of faults. Most hits are two different
quantities that happen to share digits: in the first run, 0.516 was a fitted exponent in
one section and a stripe amplitude in another. Six of the fifty-five were genuinely one
quantity, and those were registered. A hit is worth registering when the two sections
mean the same thing by it; otherwise it is worth nothing, and nothing should be done.

The tool reports and does not fail, because a hit is not an error and no threshold here
would mean anything.

Run: python3 tools/find_unregistered_figures.py
"""
import collections
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECTIONS = os.path.join(ROOT, "docs", "source", "sections")
REGISTRY = os.path.join(ROOT, "docs", "source", "shared.tsv")

NUMBER = re.compile(r"(?<![\w.])(\d{1,3}(?:,\d{3})+|\d+\.\d+|\d+)"
                    r"(?:\s*\\times\s*10\^\{(-?\d+)\}|e([+-]?\d+))?")
CITATION_LINE = ("doi", "arxiv", "pmid")
YEAR_LO, YEAR_HI = 1850, 2026
MIN_SIGNIFICANT = 3


def registered_values(path=REGISTRY):
    """Every number the registry already holds, in every form it writes them."""
    out = set()
    with open(path) as handle:
        rows = handle.read().split("\n")[1:]
    for row in rows:
        fields = row.split("\t")
        if len(fields) < 2 or not fields[1].strip():
            continue
        out.add(fields[1].strip())
        for token in re.findall(r"\d[\d.,]*(?:e[+-]?\d+)?", fields[1]):
            out.add(token)
            out.add(token.replace(",", ""))
    return out


def significant_digits(token):
    """Digits that carry information, so 0.0500 counts as one and 1,198 as four."""
    digits = token.replace(",", "").replace(".", "").lstrip("0").rstrip("0")
    return len(digits) if digits else 1


def strip_references(line):
    """Remove what points at the document rather than at the world."""
    line = re.sub(r"\]\(#[^)]*\)", "]", line)
    line = re.sub(r"\bsections?\s+[\d, and]+", " ", line)
    line = re.sub(r"\btoys?\s+[\d.]+", " ", line)
    line = re.sub(r"\bcheck\s+\d+", " ", line)
    return line


def figures_by_section(registry):
    """Map each distinctive unregistered number to the sections that state it."""
    out = collections.defaultdict(lambda: collections.defaultdict(list))
    for path in sorted(glob.glob(os.path.join(SECTIONS, "*.md"))):
        number = int(os.path.basename(path).split("_")[0])
        with open(path) as handle:
            for line in handle:
                if any(word in line.lower() for word in CITATION_LINE):
                    continue
                clean = strip_references(line)
                for match in NUMBER.finditer(clean):
                    token = match.group(1)
                    exponent = match.group(2) or match.group(3)
                    plain = token.replace(",", "")
                    if exponent is None and "." not in plain:
                        if YEAR_LO <= int(plain) <= YEAR_HI:
                            continue
                    key = plain + (f"e{int(exponent)}" if exponent else "")
                    if token in registry or key in registry or plain in registry:
                        continue
                    if exponent is None and significant_digits(token) < MIN_SIGNIFICANT:
                        continue
                    context = re.search(re.escape(token) + r".{0,40}", clean)
                    out[key][number].append(
                        (context.group(0) if context else token).strip())
    return out


def main():
    registry = registered_values()
    found = figures_by_section(registry)
    shared = {key: where for key, where in found.items() if len(where) > 1}

    for key, where in sorted(shared.items(), key=lambda item: (-len(item[1]), item[0])):
        print(f"{key}  in sections {sorted(where)}")
        for section, contexts in sorted(where.items()):
            print(f"    {section:2d}  {contexts[0][:72]}")
    print(f"{len(registry)} values already registered; {len(found)} distinctive numbers "
          f"outside the registry; {len(shared)} of them in more than one section")
    print("Each is a candidate to judge: register it when both sections mean the same "
          "quantity, and leave it when they do not.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
