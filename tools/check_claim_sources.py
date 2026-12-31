#!/usr/bin/env python3
"""Hold the claims table's citations and the study's toy references to things that exist.

The claims table in docs/source/91_claims.md names, for each claim, the source
it rests on: a published paper, a toy of this study, a tool, or a derivation. Nothing
checked that those names resolve. A claim whose source was renamed in the sources list,
or whose toy was renumbered, would read as supported and point at nothing.

This gate checks three things and fails on the first two.

1. Every author-year citation in a Source cell appears on some line of the sources list.
   A cell can hold several citations separated by semicolons, so each group is read on
   its own and each year is paired with the names in front of it inside that group.
2. Every "toy N.M" reference, in the claims table and in every other page, points at a
   toy that is on disk. The study makes over a thousand of these references, and a
   renumbered toy would break them silently.
3. It then reports, without failing, the sources list's own entries that nothing else in
   the study names, the toys' and tools' own docstrings included. Some of those are background the study uses without citing, which
   it says so of in the sources list itself for Gabor and the method of images. Others
   are leftovers from a claim that was rewritten. Telling the two apart needs reading,
   so this part reports and the reader judges.

Run: python3 tools/check_claim_sources.py
"""
import glob
import os
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "docs" / "source"

YEAR = re.compile(r"(?:18|19|20)\d{2}")
NAME = re.compile(
    r"((?:(?:van|von|de|del|der|le|la|di) )?[A-Z][\w\u00c0-\u024f'\u2019-]+)")
TOY_REF = re.compile(r"\btoys? (\d{1,2})\.(\d)\b")
ARXIV = re.compile(r"arXiv:\d{4}\.\d{4,5}")
# words that open a Source cell and are not an author
NOT_AN_AUTHOR = {"Derived", "Recomputed", "Toy", "Toys", "Section", "Sections", "Table",
                 "Figure", "Appendix", "Supplementary", "The", "This", "From", "In",
                 "And", "Both", "Each", "All"}

# Entries the study does cite, in a form a surname scan cannot see. Each was read in
# context once and the reason is kept here so a later run does not judge it again.
CITED_ANOTHER_WAY = {
    "Thomson": "section 11's table of abandoned ideas names him Kelvin, as the entry does",
    "National": "cited by its figure, the 1.7241 microhm-cm copper resistivity, in "
                "section 62 and toy 62.3",
    "UNESCO": "cited by its figure, 4.2914 S/m for standard seawater, in section 62 "
              "and toy 62.3",
    "Phua": "section 30 cites the preprint by its arXiv identifier, 2512.19155",
}


def claim_rows():
    text = (SRC / "91_claims.md").read_text(encoding="utf-8")
    return [ln for ln in text.split("\n") if re.match(r"^\| *\d+ *\|", ln)]


def citations(rows):
    """Author-year pairs named in the Source column, with the sections that name them."""
    found = {}
    for line in rows:
        fields = line.split("|")
        if len(fields) < 6:
            continue
        cell, section = fields[3].strip(), fields[1].strip()
        for group in cell.replace("(", " ").replace(")", " ").split(";"):
            at = 0
            for match in YEAR.finditer(group):
                span = group[at:match.start()]
                at = match.end()
                names = [n for n in NAME.findall(span)
                         if n.split()[-1] not in NOT_AN_AUTHOR]
                if names:
                    found.setdefault((names[0], match.group(0)), set()).add(section)
    return found


def arxiv_ids(rows):
    found = {}
    for line in rows:
        fields = line.split("|")
        if len(fields) < 6:
            continue
        for ident in ARXIV.findall(fields[3]):
            found.setdefault(ident, set()).add(fields[1].strip())
    return found


def toys_on_disk():
    have = set()
    for folder in sorted(os.listdir(ROOT / "toys")):
        if not folder[:1].isdigit():
            continue
        section = int(folder.split("_")[0])
        for name in sorted(os.listdir(ROOT / "toys" / folder)):
            if name.endswith(".py"):
                have.add((section, int(name.split("_")[0])))
    return have


def pages():
    return sorted(glob.glob(str(SRC / "**" / "*.md"), recursive=True))


def uncited_sources():
    """Sources-list entries whose surname appears on no other page."""
    lines = (SRC / "99_sources.md").read_text(encoding="utf-8").split("\n")
    # the toys name their own sources in their docstrings, and a first version of this
    # scan read only docs/source, so it called fourteen cited sources uncited
    everywhere = ([p for p in pages() if os.path.basename(p) != "99_sources.md"]
                  + sorted(glob.glob(str(ROOT / "toys" / "**" / "*.py"), recursive=True))
                  + sorted(glob.glob(str(ROOT / "tools" / "*.py"))))
    corpus = "\n".join(
        pathlib.Path(p).read_text(encoding="utf-8") for p in everywhere)
    out = []
    for number, line in enumerate(lines, 1):
        stripped = line.strip()
        if not stripped.startswith("-"):
            continue
        name = NAME.match(stripped[1:].strip())
        year = YEAR.search(stripped)
        if not name or not year:
            continue
        surname = name.group(1)
        if (surname in NOT_AN_AUTHOR or surname in CITED_ANOTHER_WAY
                or surname in corpus or surname.removesuffix("'s") in corpus):
            continue
        out.append((number, surname, year.group(0), stripped[:76]))
    return out


def main():
    rows = claim_rows()
    source_lines = (SRC / "99_sources.md").read_text(encoding="utf-8").split("\n")
    problems = []

    cites = citations(rows)
    for (surname, year), sections in sorted(cites.items()):
        if not any(surname in s and year in s for s in source_lines):
            problems.append(f"{surname} {year}, cited by claims for sections "
                            f"{sorted(sections)}, is in no line of the sources list")

    ids = arxiv_ids(rows)
    for ident, sections in sorted(ids.items()):
        if not any(ident in s for s in source_lines):
            problems.append(f"{ident}, cited by claims for sections {sorted(sections)},"
                            " is in no line of the sources list")

    have = toys_on_disk()
    references = 0
    for path in pages():
        for number, line in enumerate(
                pathlib.Path(path).read_text(encoding="utf-8").split("\n"), 1):
            for match in TOY_REF.finditer(line):
                references += 1
                if (int(match.group(1)), int(match.group(2))) not in have:
                    problems.append(f"{os.path.basename(path)}:{number}: "
                                    f"{match.group(0)} is not a toy on disk")

    if problems:
        print(f"{len(problems)} problem(s):")
        for p in problems:
            print("   ", p)
        return 1

    orphans = uncited_sources()
    print(f"Claims table: {len(rows)} rows, {len(cites)} author-year citations and "
          f"{len(ids)} arXiv identifiers, every one in the sources list.")
    print(f"Toy references across {len(pages())} pages: {references}, "
          "every one a toy on disk.")
    print(f"Sources-list entries no other page names: {len(orphans)}, with "
          f"{len(CITED_ANOTHER_WAY)} more cited in a form this scan cannot see and "
          "recorded in the file with the reason.")
    if orphans:
        print("Some of these are background the study uses without citing and some are")
        print("leftovers; telling them apart needs reading, so this part does not fail.")
    for number, surname, year, preview in orphans:
        print(f"    line {number:4}  {surname} {year}  {preview}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
