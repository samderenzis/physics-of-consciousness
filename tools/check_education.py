#!/usr/bin/env python3
"""Hold the educational pages to the sections they teach.

The study's accessible pages carry the same risk every popular summary carries: a
reader who enters at the plain-language end comes away more confident than the
evidence allows. The pages are written so that cannot happen quietly. They state
no claim of their own. Where a claim is needed they carry the marker
<!-- CANON NN -->, which build_readme.py replaces with section NN's own status
line and its own falsifiers, so the label a beginner meets is the label the
section states and there is no second copy to drift.

This gate proves the arrangement holds: that every canonical marker names a real
section, that the pages smuggle in no status tag or measured figure of their own,
that the glossary entries are well formed and classified, that the reading paths
cover the three levels of background, and that the whole addition stays inside its
word budget.

It checks structure and provenance. It cannot check whether a plain-language
sentence is true, whether a definition is correct, or whether a path is sensible.
Those need a human, and the running page says so.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "docs", "source")

PAGES = ("06_start_here.md", "07_reading_paths.md", "08_three_levels.md")
PILOT = "08_three_levels.md"
NOTATION = "01_notation.md"
WORD_BUDGET = 3000
KINDS = ("Established", "Context-dependent", "Project-specific")
PATH_LEVELS = ("### Beginner", "### Intermediate", "### Advanced")
START_MUST_REACH = ("#the-claims-this-study-rests-on", "#limitations",
                    "#open-checks-before-publishing", "#find-your-idea",
                    "#reading-paths", "#shared-notation-and-glossary")


def slug(text):
    """The anchor a heading gets, by the same rule build_readme.py uses."""
    out = re.sub(r"[^\w\- ]", "", text.strip().lower())
    return out.replace(" ", "-")


def anchors():
    """Every anchor a page-level or section-level heading offers."""
    found = set()
    for folder, _, names in os.walk(SRC):
        for name in sorted(names):
            if not name.endswith(".md"):
                continue
            with open(os.path.join(folder, name), encoding="utf-8") as handle:
                for line in handle:
                    if line.startswith("## "):
                        found.add(slug(line[3:]))
    return found


def read(name):
    with open(os.path.join(SRC, name), encoding="utf-8") as handle:
        return handle.read()


def sections():
    """Every section number that exists, as a two-digit string."""
    folder = os.path.join(SRC, "sections")
    return {name[:2] for name in os.listdir(folder) if name.endswith(".md")}


def words(text):
    """Words of prose, ignoring the table pipes and the link targets."""
    text = re.sub(r"\]\([^)]*\)", "]", text)
    return len(text.replace("|", " ").split())


def main():
    problems = []
    have = sections()

    for name in PAGES:
        if not os.path.exists(os.path.join(SRC, name)):
            problems.append(f"{name} is missing")
    if problems:
        print("Educational pages: " + "; ".join(problems))
        return 1

    pilot = read(PILOT)

    # 1. every canonical marker names a section that exists, and every concept has one
    markers = re.findall(r"<!-- CANON (\d\d) -->", pilot)
    for num in markers:
        if num not in have:
            problems.append(f"{PILOT}: canonical marker names section {num}, which does not exist")
    concepts = re.findall(r"^### .+$", pilot, re.M)
    if len(markers) != len(concepts):
        problems.append(f"{PILOT}: {len(concepts)} concepts but {len(markers)} canonical markers;"
                        " every concept must carry one")
    if len(set(markers)) != len(markers):
        problems.append(f"{PILOT}: the same section is used for two concepts")

    # 2. the pilot states no status of its own: the canonical block is the only source.
    # Start Here is the exception and the opposite requirement: it has to define all four
    # labels, because a reader who does not know what [S] means cannot use any other page.
    for tag in re.findall(r"\*\*\[(?:E|C|S|P)\]\*\*", pilot):
        problems.append(f"{PILOT}: states the status tag {tag} itself;"
                        " a status may only arrive there through a canonical marker")
    start_text = read("06_start_here.md")
    for tag in ("[E]", "[C]", "[S]", "[P]"):
        if tag not in start_text:
            problems.append(f"06_start_here.md: never says what {tag} means,"
                            " and a reader cannot use the other pages without it")

    # 3. and no measured figure of its own. Section numbers, list ordinals and the three
    # level numbers are all small whole numbers no larger than the number of sections, so anything above that, and anything
    # carrying a decimal point or a thousands comma, is a quantity and belongs in a section
    # where a program prints it. A measured figure below that would pass
    # this, which is the limit of what counting can do here.
    for name in PAGES:
        body = re.sub(r"\]\([^)]*\)", "]", read(name))
        body = re.sub(r"v?\d+\.\d+\.\d+", "", body)
        for figure in re.findall(r"(?<![\w$.,])\d[\d,.]*", body):
            bare = figure.rstrip(".,")
            if re.fullmatch(r"\d+", bare) and int(bare) <= len(have):
                continue
            problems.append(f"{name}: states the figure {bare}, which belongs in a"
                            " section where a toy produces it")

    # 4. the glossary entries are well formed, classified and not duplicated
    notation = read(NOTATION)
    block = re.search(r"\n### Terms\n(.*?)(?=\n### )", notation, re.S)
    if not block:
        problems.append(f"{NOTATION}: has no Terms section")
    else:
        seen = set()
        rows = [r for r in block.group(1).splitlines() if r.startswith("|")][2:]
        if len(rows) < 10:
            problems.append(f"{NOTATION}: only {len(rows)} terms; the glossary needs at least 10")
        for row in rows:
            cells = [c.strip() for c in row.strip().strip("|").split("|")]
            if len(cells) != 4:
                problems.append(f"{NOTATION}: a term row has {len(cells)} cells, not 4: {row[:60]}")
                continue
            term, meaning, kind, where = cells
            if kind not in KINDS:
                problems.append(f"{NOTATION}: term '{term}' is classified '{kind}',"
                                f" which is not one of {', '.join(KINDS)}")
            if term.lower() in seen:
                problems.append(f"{NOTATION}: term '{term}' is defined twice")
            seen.add(term.lower())
            if not meaning or not where:
                problems.append(f"{NOTATION}: term '{term}' has no meaning or no section reference")

    # 5. the reading paths cover the three levels of background
    paths = read("07_reading_paths.md")
    for level in PATH_LEVELS:
        if level not in paths:
            problems.append(f"07_reading_paths.md: has no {level.strip('# ')} path")
        else:
            route = paths.split(level, 1)[1].split("\n### ", 1)[0]
            if len(re.findall(r"\]\(#", route)) < 4:
                problems.append(f"07_reading_paths.md: the {level.strip('# ')} path"
                                " has fewer than four destinations")

    # 6. every destination exists, and Start Here reaches the pages a reader has to know
    known = anchors()
    for name in PAGES:
        for target in re.findall(r"\]\(#([^)]+)\)", read(name)):
            if target not in known:
                problems.append(f"{name}: links to #{target}, which is no heading in the study")
    start = read("06_start_here.md")
    for target in START_MUST_REACH:
        if target not in start:
            problems.append(f"06_start_here.md: never links to {target}")

    # 7. the whole addition stays inside its budget
    total = sum(words(read(n)) for n in PAGES)
    if block:
        total += words(block.group(1))
    if total > WORD_BUDGET:
        problems.append(f"the educational material is {total} words against a budget"
                        f" of {WORD_BUDGET}")

    if problems:
        print(f"Educational pages: {len(problems)} problems")
        for p in problems:
            print(" - " + p)
        return 1
    print(f"Educational pages: {len(concepts)} concepts, each carrying the status and falsifiers"
          f" of the section it teaches; {len(seen)} glossary terms; {total} words of"
          f" {WORD_BUDGET}.")
    print("Structure and provenance only: whether the plain language is accurate is for a human.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
