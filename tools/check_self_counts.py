#!/usr/bin/env python3
"""Hold every page's copy of a count the study makes about itself.

Round 63 found open check 46 three rounds behind the methods page on the same
figure, because the falsifier gate read one of the two pages. Round 64 then
found two more of the same kind by looking for it deliberately: the limitations
page said the synthesis grid holds 180 pairs when it holds 268, and the record
of the evidence-grade pass said all 112 graded lines are held when there are
231.

Those three faults share a shape. A figure the study states about itself is
usually computed somewhere, so a page stating it can be checked. Nothing did,
because each gate was written for one page.

This gate computes each such figure from the thing itself and then reads every
top-level page, failing where a page states a different value for the same
quantity. It deliberately does not scan the sections, whose figures are about
the world and belong to check_shared.py.

A sentence that states a figure as of an earlier round is not a fault, and
there is no way to tell one from a stale figure by reading the number alone.
So each is recorded in DATED below with the reason, in the same way
check_limits_figures.py records a judged figure.
"""
import glob
import os
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "docs" / "source"

# A figure stated as of an earlier round, not a stale one. The key is the page
# and the figure; the value says why that page may state it.
DATED = {
    ("95_open_checks.md", "112"):
        "the number of graded lines when the grades gate was widened, named as such",
    ("95_open_checks.md", "253"):
        "the grid's pair count after round 50, kept beside the current figure",
    ("90_synthesis.md", "268"):
        "the figure after round 57, kept beside the current one in the same sentence",
    ("91_claims.md", "253"):
        "the same record of round 50, in the row that reports it",
}


def computed():
    """Each figure, worked out from the thing it describes."""
    out = {}

    sections = sorted(glob.glob(str(SRC / "sections" / "*.md")))
    out["sections"] = len(sections)
    out["toys"] = len(glob.glob(str(ROOT / "toys" / "*" / "[0-9]*.py")))

    claims = (SRC / "91_claims.md").read_text(encoding="utf-8").split("\n")
    out["claims rows"] = sum(
        1 for line in claims
        if line.startswith("| ") and not line.startswith("| #")
        and set(line.strip()) - set("|-: ")
    )

    # The front page tells a visitor how many questions the idea map answers, and
    # nothing held that figure to the file: it read 239, which counted the map's five
    # header rows as questions. The real figure is the data rows, counted here.
    idea_map = (SRC / "02_find_your_idea.md").read_text(encoding="utf-8").split("\n")
    out["idea map rows"] = sum(
        1 for line in idea_map
        if line.startswith("| ") and not line.startswith("| If you think")
        and set(line.strip()) - set("|-: ")
    )

    shared = (SRC / "shared.tsv").read_text(encoding="utf-8").split("\n")
    out["shared quantities"] = sum(1 for line in shared[1:] if line.strip())

    synthesis = (SRC / "90_synthesis.md").read_text(encoding="utf-8")
    marks = re.search(r"\((\d+) pairs:", synthesis)
    out["grid pairs"] = int(marks.group(1)) if marks else 0

    # Counted by check_grades.py itself, not by a second regex here. A grade may sit
    # anywhere in a bullet rather than opening it, and four of them do, so a private
    # pattern in this gate counted 226 where the real figure is 231. One definition of
    # "graded line" for the whole study, in the gate that owns it.
    if str(ROOT / "tools") not in sys.path:
        sys.path.insert(0, str(ROOT / "tools"))
    import check_grades
    graded, elsewhere, _absent, _checked, _problems = check_grades.tally()
    out["graded lines"] = graded + elsewhere

    # The front page counts the corrections, the gates and the labelled claims, and nothing
    # held any of the three: it said 43, 22 and 961 where the study held 53, 25 and 966.
    running = (SRC / "98_running.md").read_text(encoding="utf-8")
    record = running[running.index("### Corrections"):]
    record = record[:record.index("\n### ", 1)]
    out["corrections"] = sum(
        1 for line in record.split("\n")
        if line.startswith("| ") and not line.startswith("| Where |"))

    # A gate is a check the workflow runs and lets fail the build, so the reporters, which
    # the workflow runs with "|| true", are not counted.
    workflow = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    out["automated checks"] = len({
        name for line in workflow.split("\n") if "|| true" not in line
        and not line.lstrip().startswith("#")
        for name in re.findall(r"python tools/(check_\w+\.py)", line)})

    out["labelled claims"] = sum(
        len(re.findall(r"\*\*\[[ECSP]\]\*\*", pathlib.Path(p).read_text(encoding="utf-8")))
        for p in sections)
    return out


# How each figure may be worded on a page. The quantity's name is the key of
# computed(); the pattern must capture the number.
PHRASES = {
    "grid pairs": (r"[Ii]ts (\d[\d,]*) pairs are marked",
                   r"grid mark(?:s|ing) (\d[\d,]*) pairs",
                   r"matrix (?:now )?holds (\d[\d,]*) pairs"),
    "graded lines": (r"(\d[\d,]*) of them when the gate was widened and (\d[\d,]*) as the "
                     r"study now stands",),
    "claims rows": (r"claims table of (\d[\d,]*) rows", r"(\d[\d,]*)-row claims table"),
    "shared quantities": (r"(\d[\d,]*) quantities are registered",
                          r"registry of (\d[\d,]*) quantities"),
    "toys": (r"(\d[\d,]*) toys in all", r"all (\d[\d,]*) toys"),
    "sections": (r"across all (\d[\d,]*) sections of the study",),
    "idea map rows": (r"(\d[\d,]*) plain questions mapped to the page",),
    "corrections": (r"record holds (\d[\d,]*) corrections so far",
                    r"(\d[\d,]*) published corrections"),
    "automated checks": (r"(\d[\d,]*) automated checks",),
    "labelled claims": (r"(\d[\d,]*) labelled claims",),
}


def main():
    values = computed()
    pages = sorted(glob.glob(str(SRC / "*.md")) + glob.glob(str(SRC / "parts" / "*.md")))
    problems = []
    checked = 0
    # The front page's own text is written in the build script and not in docs/source, so
    # this gate never read it until 1.8.5. It is read from there rather than from README.md
    # so that a stale count fails before the rebuild as well as after it.
    import build_readme
    texts = [(os.path.basename(p), pathlib.Path(p).read_text(encoding="utf-8")) for p in pages]
    texts.append(("the front page", build_readme.PLAYGROUND))
    for name, text in texts:
        # the corrections record quotes the old counts on purpose
        if name == "98_running.md":
            text = text.split("### Corrections")[0]
        for quantity, patterns in PHRASES.items():
            for pattern in patterns:
                for stated in re.findall(pattern, text):
                    if isinstance(stated, tuple):
                        stated = stated[-1]
                    bare = stated.replace(",", "")
                    if (name, bare) in DATED:
                        continue
                    checked += 1
                    if int(bare) != values[quantity]:
                        problems.append(
                            f"{name} states {stated} for {quantity}, "
                            f"which is {values[quantity]:,}")
    if problems:
        print(f"{len(problems)} problem(s):")
        for p in problems:
            print("   ", p)
        return 1
    print("Figures the study states about itself, computed from the thing itself:")
    for quantity, value in sorted(values.items()):
        print(f"    {quantity:20} {value:,}")
    print(f"{checked} statement(s) across {len(texts)} top-level pages agree with them, "
          f"and {len(DATED)} are recorded as stating an earlier round's figure.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
