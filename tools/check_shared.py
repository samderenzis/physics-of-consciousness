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
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "docs" / "source"
SECTIONS = SRC / "sections"

# The write-up of what a review settled quotes the figure it replaced, which is
# the point of keeping it, so the retired-value scan skips that one page.
EXEMPT = {"95_open_checks.md"}

# The corrections record does the same job for figures retired since publication:
# every row quotes the figure it replaced, so a reader holding the old number can
# recognise it. The whole page is not exempt, only that section of it.
CORRECTIONS_HEADING = "### Corrections"


def without_corrections(text):
    """The page with its corrections record removed, for the retired-value scan."""
    at = text.find(CORRECTIONS_HEADING)
    if at == -1:
        return text
    rest = text.find("\n### ", at + len(CORRECTIONS_HEADING))
    return text[:at] + ("" if rest == -1 else text[rest:])

# A correction stated in place has to quote the figure it replaced, or a reader
# who holds the old number has no way to recognise it. Those sentences name the
# date the figure was retired, and only those are allowed to carry it: the test
# is the sentence and not the page, so a retired figure anywhere else still
# fails. Added 25 December 2026, when the audit began recording corrections in
# the sections that own them rather than only in the open checks.
CORRECTION = re.compile(
    r"(until|before|as of|on)\s+\d{1,2}\s+[A-Z][a-z]+\s+20\d\d", re.I)
WINDOW = 400


def occurrences(text, needle):
    """Every index at which `needle` appears as a figure in its own right.

    A match whose first character is a digit must not be preceded by a digit, a
    comma or a decimal point, or "591 an arm" matches inside "2,591 an arm" and a
    retired figure is reported wherever a larger number happens to end in it. That
    is how this gate first failed on 25 December 2026.
    """
    out, i = [], text.find(needle)
    while i != -1:
        before = text[i - 1] if i else ""
        if not (needle[:1].isdigit() and (before.isdigit() or before in ",.")):
            out.append(i)
        i = text.find(needle, i + 1)
    return out


def is_correction_note(text, index, length):
    """Is this occurrence inside a sentence that says the figure was corrected?"""
    start = max(0, index - WINDOW)
    end = min(len(text), index + length + WINDOW)
    return bool(CORRECTION.search(text[start:end]))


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
                scanned = without_corrections(t)
                for hit in occurrences(scanned, bad):
                    if scanned[max(hit - 4, 0):hit] in ("toy ", "oys "):
                        continue                            # "toy 96.5" names a program
                    if is_correction_note(scanned, hit, len(bad)):
                        continue
                    problems.append(
                        f"{r['key']}: {name} states the retired value {bad!r};"
                        f" the figure is {r['value']!r}")
                    break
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
