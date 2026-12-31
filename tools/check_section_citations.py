"""Every author-year citation in a section resolves to a line in the sources list.

The claims table's citations were already held to the sources list. The sections were
not, and most of the study's citations are there. A section that names a paper the
sources do not carry reads as documented and points at nothing, which is the fault this
gate exists to catch.

What it does not check: whether the source line is itself right. That needs the paper.

Names that are not surnames are listed below, because the shape of an author-year
citation and the shape of a model name or a month and year are the same.
"""
import collections
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "docs", "source")
CITE = re.compile(r"\b([A-Z][A-Za-z\u00c0-\u024f-]{2,})(?:'s)?\s+(?:et al\.\s*)?\(?(\d{4})\)?")
YEAR = re.compile(r"\b(1[89]\d\d|20\d\d)\b")
NAME = re.compile(r"\b([A-Z][A-Za-z\u00c0-\u024f'-]{2,})\b")

# Not surnames: months, article words, acronyms, programme and model names.
NOT_A_SURNAME = {
    "The", "Their", "This", "That", "These", "Those", "Its",
    "January", "February", "March", "April", "May", "June", "July",
    "August", "September", "October", "November", "December",
    "ADD", "Flame", "Lane", "CFT", "EHT", "RFC", "GPS", "NASA", "Stargate", "Declaration",
    "Demonstrator", "Hallucinations", "Kaluza-Klein", "Randall-Sundrum",
}


def source_pairs():
    """Author-year pairs the sources list supports, read line by line."""
    pairs = set()
    text = open(os.path.join(SRC, "99_sources.md"), encoding="utf-8").read()
    for line in text.split("\n"):
        if not line.startswith("- "):
            continue
        years = set(YEAR.findall(line))
        for name in set(NAME.findall(line)):
            for year in years:
                pairs.add(f"{name} {year}")
    return pairs


def main():
    pairs = source_pairs()
    missing = collections.defaultdict(set)
    counted = 0
    for path in sorted(glob.glob(os.path.join(SRC, "sections", "*.md"))):
        section = os.path.basename(path)[:2]
        for match in CITE.finditer(open(path, encoding="utf-8").read()):
            name = match.group(1)
            if name in NOT_A_SURNAME:
                continue
            counted += 1
            pair = f"{name} {match.group(2)}"
            if pair not in pairs:
                missing[pair].add(section)
    if missing:
        print(f"{len(missing)} citations in sections have no line in the sources list:")
        for pair, sections in sorted(missing.items()):
            print(f"  {pair} (section {', '.join(sorted(sections))})")
        return 1
    print(f"All {counted} author-year citations across the sections resolve to a line in "
          f"the sources list. Gate passes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
