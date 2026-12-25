#!/usr/bin/env python3
"""Hold the quantities that more than one section uses to a single value.

The study reuses a few dozen numbers across sections: the report rate, the
field threshold, the address in bits, the trial counts of each protocol. A
rewrite in one section can silently leave another section quoting the old
figure, and that is the commonest way a long document starts contradicting
itself. This gate reads docs/source/shared.tsv and checks two things.

1. Every section listed for a quantity still states it. A rewrite that drops
   or changes the figure removes the string, so the gate catches it.
2. No page anywhere states a retired value. Once a wrong figure has been
   corrected it cannot come back, in that section, in the claims table, in
   the synthesis grid, a toy's own docstring or printed output, or anywhere
   else the study is written. The one exemption is the record of what each
   review settled, which has to name the old figure to say what was corrected.

Run: python3 tools/check_shared.py
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "docs" / "source"
SECTIONS = SRC / "sections"

# The write-up of what a review settled quotes the figure it replaced, which is
# the point of keeping it, so the retired-value scan skips that one page.
EXEMPT = {"95_open_checks.md"}


def load():
    rows = []
    lines = (SRC / "shared.tsv").read_text(encoding="utf-8").rstrip("\n").split("\n")
    assert lines[0].split("\t")[0] == "key", "the first line must be the header"
    for ln in lines[1:]:
        if not ln.strip():
            continue
        parts = ln.split("\t")
        assert len(parts) == 5, f"every row needs five fields: {ln[:40]}"
        key, value, meaning, sections, retired = parts
        rows.append({
            "key": key,
            "value": value,
            "meaning": meaning,
            "sections": sections.split(),
            "retired": [x for x in retired.split("|") if x],
        })
    return rows


def section_text():
    out = {}
    for f in sorted(SECTIONS.glob("*.md")):
        out[f.name.split("_")[0]] = f.read_text(encoding="utf-8")
    return out


def every_page():
    """Every written page of the study, by the name a reader would use.

    A retired figure is as wrong in the claims table or the synthesis grid as
    it is in a section, and those are the two places a corrected number is
    most likely to survive, because they repeat what the sections say.
    """
    out = {}
    for f in sorted(SRC.glob("*.md")) + sorted((SRC / "parts").glob("*.md")):
        if f.name not in EXEMPT:
            out[f.name] = f.read_text(encoding="utf-8")
    for f in sorted(SECTIONS.glob("*.md")):
        out["section " + f.name.split("_")[0]] = f.read_text(encoding="utf-8")
    # The toys print into the README, so a retired figure in a docstring or a
    # printed line reaches the reader exactly as prose does, and a toy that
    # quotes another section's number is where the drift usually starts.
    for f in sorted((ROOT / "toys").glob("*/*.py")):
        out["toy " + f.parent.name.split("_")[0] + "." + f.name.split("_")[0]] = \
            f.read_text(encoding="utf-8")
    return out


def main():
    rows = load()
    texts = section_text()
    pages = every_page()
    problems = []
    checked = 0
    for r in rows:
        for sec in r["sections"]:
            if sec not in texts:
                problems.append(f"{r['key']}: section {sec} does not exist")
                continue
            checked += 1
            if r["value"] not in texts[sec]:
                problems.append(
                    f"{r['key']}: section {sec} no longer states {r['value']!r}"
                    f" ({r['meaning']})")
        for bad in r["retired"]:
            for name, t in pages.items():
                if bad in t:
                    problems.append(
                        f"{r['key']}: {name} states the retired value {bad!r};"
                        f" the figure is {r['value']!r}")
    print(f"Shared quantities: {len(rows)}, section statements checked: {checked},"
          f" pages scanned for retired values: {len(pages)}")
    if problems:
        print("\nProblems:")
        for p in problems:
            print(" -", p)
        return 1
    print("Every shared quantity reads the same in every section that states it,")
    print("and no page states a retired value.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
