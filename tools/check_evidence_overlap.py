"""How much evidence the study's frameworks actually share.

The synthesis grid marks a pair of sections related when they share a mechanism or a
claim, or when they conflict. That is a relationship between ideas. This tool asks a
different question: do the two sections rest on any of the same measurements? It reads
every section file, pulls out every surname-and-year citation, and compares the pairs
that share at least one citation with the pairs the grid marks as related.

Two numbers come out of it. The first is how many asserted relationships have no shared
evidence behind them, which says how far the frameworks are from being adjudicated
against each other. The second is the short list of pairs that share a citation while the
grid marks nothing, each of which is a candidate relationship the grid may be missing.

A shared citation is not by itself a shared mechanism. Two sections can use the same
complexity measure, or cite the same review for background, without standing or falling
together. So the second list is a list of things to judge, not a list of errors. The
tool reports and does not fail, because there is no threshold here that would mean
anything.

Run: python3 tools/check_evidence_overlap.py
"""
import collections
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECTIONS = os.path.join(ROOT, "docs", "source", "sections")
SYNTHESIS = os.path.join(ROOT, "docs", "source", "90_synthesis.md")

CITE = re.compile(r"\b([A-Z][A-Za-z\u00c0-\u024f'-]{2,})\s+(?:et al\.\s*)?\(?(\d{4})\)?")
# A month followed by a year is a date, not a surname and a year. Without this the
# corrections notes added on 25 December 2026 read as a citation to "December 2026"
# shared by every section that carries one, which invented fourteen shared pairs
# out of nothing. Found by the test that holds the shared-pair count.
NOT_SURNAMES = frozenset((
    "January", "February", "March", "April", "May", "June", "July", "August",
    "September", "October", "November", "December",
))
MARKS = ("+", "\u00d7", "\u00b1")
YEAR_LO, YEAR_HI = 1850, 2026


def citations_by_section():
    """Map each surname-and-year citation to the sections that name it."""
    out = collections.defaultdict(set)
    for path in sorted(glob.glob(os.path.join(SECTIONS, "*.md"))):
        number = int(os.path.basename(path).split("_")[0])
        with open(path) as handle:
            text = handle.read()
        for match in CITE.finditer(text):
            if match.group(1) in NOT_SURNAMES:
                continue
            if YEAR_LO <= int(match.group(2)) <= YEAR_HI:
                out[(match.group(1), match.group(2))].add(number)
    return out


def pairs_sharing_evidence(by_source):
    """Section pairs that name at least one citation in common, and what it is."""
    out = collections.defaultdict(list)
    for (name, year), sections in by_source.items():
        ordered = sorted(sections)
        for i in range(len(ordered)):
            for j in range(i + 1, len(ordered)):
                out[(ordered[i], ordered[j])].append(f"{name} {year}")
    return out


def pairs_marked_related(path=SYNTHESIS):
    """Section pairs the grid marks with +, x or +/-."""
    with open(path) as handle:
        lines = handle.read().split("\n")
    start = next(k for k, x in enumerate(lines) if x.startswith("| | 1 | 2 |"))
    out = set()
    for line in lines[start + 2:]:
        if not line.startswith("| **"):
            break
        cells = [c.strip() for c in line.split("|")[1:-1]]
        row = int(re.match(r"\*\*(\d+)\*\*", cells[0]).group(1))
        for column, cell in enumerate(cells[1:], start=1):
            if cell in MARKS and column != row:
                out.add((min(row, column), max(row, column)))
    return out


def main():
    by_source = citations_by_section()
    shared = pairs_sharing_evidence(by_source)
    related = pairs_marked_related()

    both = related & set(shared)
    unsupported = related - set(shared)
    unmarked = set(shared) - related

    print(f"{len(by_source)} distinct citations read from the section files")
    print(f"{len(related)} section pairs the grid marks as related")
    print(f"{len(shared)} section pairs that share at least one citation")
    print(f"{len(both)} pairs do both, which is "
          f"{100.0 * len(both) / len(related):.1f} per cent of the related pairs")
    print(f"{len(unsupported)} pairs are related in idea with no measurement in common")
    print()
    print(f"{len(unmarked)} pairs share a citation while the grid marks nothing, "
          f"each one to judge:")
    for pair in sorted(unmarked):
        print(f"  sections {pair[0]:2d} and {pair[1]:2d}: {', '.join(sorted(shared[pair]))}")
    print()
    print("A shared citation is not a shared mechanism, so the list above is work to do "
          "and not a list of errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
