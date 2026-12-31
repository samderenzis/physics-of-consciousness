"""Every figure a claims row states must appear in the toy the row cites.

The claims table is where a reader checks the study's arithmetic, and more than half of its
rows cite a toy by number. Nothing compared the two until this gate: a row could
state 1.46e22 where its toy computes 1.46e25 and every other check would pass,
which is exactly the fault this gate was written after.

The comparison is numeric, not textual, because a row rounds and a toy prints in
full: a row's 814 should match an output's 813.857, and a row's 5.68e26 should
match 5.68e+26. So every number is parsed out of both sides and a row's figure
counts as found when some figure in the output agrees with it to the precision
the row states.

Numbers a row quotes for a reason that has nothing to do with its toy's output
are recorded in JUDGED with the reason, as the limits gate does.
"""

import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, "docs", "source")
CACHE = os.path.join(ROOT, "docs", ".outputs")

NUMBER = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?(?:[eE][-+]?\d+)?(?![\w])")
# The prose writes scientific notation in LaTeX, so put it back together first.
LATEX = re.compile(
    r"(\d+(?:\.\d+)?)\s*(?:\\times|[x\u00d7])\s*10\^\{?(-?\d+)\}?")


def unlatex(text):
    """Rewrite 9.3\\times10^{-42} as 9.3e-42 so one figure is read as one figure.

    The prose delimits maths with dollar signs in several styles, including
    2.7 $\\times$ 10$^{-6}$, so those are dropped before the pattern is applied.
    """
    return LATEX.sub(lambda m: f"{m.group(1)}e{m.group(2)}", text.replace("$", ""))
CITES = re.compile(r"toy (\d+)\.(\d+)")

JUDGED = {
    # Empty, and meant to stay that way. Eleven figures sat here when this gate was
    # written: each was correct but was arrived at in the prose, so nothing recomputed
    # it. Round 79 moved every one into the toy that cites it, which turned up two
    # faults the notes had been covering. The claims table said the pooled EEG arm comes
    # to 2,729 trials a pair where its own section and its own toy say 2,684, and this
    # gate's cache lookup matched a toy's number anywhere in a filename, so in sections 1
    # to 5 it read that section's first toy while judging a row citing another.
    #
    # Add an entry only for a figure that genuinely cannot be computed, with the
    # derivation written out. A note here is a promise that someone checked by hand, and
    # a hand check is what both of those faults slipped through.
}


# In a toy's printed output a figure often sits against a letter, as in "x3.71"
# or "8.4x", so the output is read with a looser pattern than the prose.
OUTPUT_NUMBER = re.compile(
    r"(?<![\d.])\d[\d,]*(?:\.\d+)?(?:[eE][-+]?\d+)?(?!\.?\d)")


def numbers_in(text):
    """Every number in a piece of text, as floats, with commas stripped."""
    found = []
    for match in OUTPUT_NUMBER.finditer(text):
        try:
            found.append(float(match.group(0).replace(",", "")))
        except ValueError:
            pass
    return found


def significant_digits(written):
    """How many significant digits a written figure claims."""
    mantissa = written.replace(",", "").split("e")[0].split("E")[0]
    digits = mantissa.replace(".", "").lstrip("0")
    return max(1, len(digits.rstrip("0")) if "." not in mantissa else len(digits))


def agrees(written, value, found):
    """Does some figure in the output agree with this one, at its own precision?"""
    import math

    digits = significant_digits(written)
    for other in found:
        if other == 0.0:
            if value == 0.0:
                return True
            continue
        if value == 0.0:
            continue
        # Two figures orders of magnitude apart cannot agree at any precision, and
        # scaling them to a common exponent overflows when the gap is wide enough:
        # a claim of 2.4e34 against an output holding 1e-300 sent this to infinity
        # and crashed the gate on 25 December 2026. Rejecting the pair up front
        # keeps the comparison below exactly as it was for every pair that could
        # ever have agreed.
        gap = abs(math.log10(abs(other)) - math.log10(abs(value)))
        if gap > digits + 1:
            continue
        scale = 10.0 ** (digits - 1 - math.floor(math.log10(abs(other))))
        if round(other * scale) == round(value * scale):
            return True
    return False


def cache_for(section, toy):
    """The cached output of one toy, or None if the cache has no such file.

    The cache names a file toys__SS_section__LL_toy.py.txt, so the toy's number has to
    be matched in the third part and not anywhere in the name. Matching it anywhere made
    every lookup in sections 1 to 5 find that section's first toy, because "__05_" also
    appears in "toys__05_global_workspace": the gate then read toy 5.1's output while
    judging a row that cites toy 5.5.
    """
    for name in sorted(os.listdir(CACHE)):
        parts = name.split("__")
        if len(parts) < 3:
            continue
        if parts[1].startswith(f"{section:02d}_") and parts[2].startswith(f"{toy:02d}_"):
            return open(os.path.join(CACHE, name), encoding="utf-8").read()
    return None


def source_for(section, toy):
    """The toy's own source, because a row may quote a figure the toy takes in."""
    folder = next(f for f in sorted(os.listdir(os.path.join(ROOT, "toys")))
                  if f.startswith(f"{section:02d}_"))
    path = os.path.join(ROOT, "toys", folder)
    name = next(f for f in sorted(os.listdir(path)) if f.startswith(f"{toy:02d}_"))
    return open(os.path.join(path, name), encoding="utf-8").read()


def main():
    rows = [line for line in open(os.path.join(SRC, "91_claims.md"),
                                 encoding="utf-8").read().split("\n")
            if line.startswith("| ") and CITES.search(line)]
    missing, checked, nocache = [], 0, set()
    for line in rows:
        section, toy = (int(g) for g in CITES.search(line).groups())
        out = cache_for(section, toy)
        if out is None:
            nocache.add(f"{section}.{toy}")
            continue
        found = numbers_in(unlatex(out)) + numbers_in(unlatex(source_for(section, toy)))
        claim = unlatex(line.split("|")[2])
        for match in NUMBER.finditer(claim):
            written = match.group(0)
            value = float(written.replace(",", ""))
            if written.replace(",", "").isdigit() and value <= 12:
                continue            # a small integer in prose is a count
            if 1600 <= value <= 2030 and float(int(value)) == value:
                continue            # a year
            checked += 1
            key = (f"{section}.{toy}", written)
            if key in JUDGED or agrees(written, value, found):
                continue
            # A row writes a rate as a percentage where its toy prints a fraction.
            tail = claim[match.end():match.end() + 9]
            if (tail.lstrip().startswith("%") or tail.startswith(" per cent")) and \
                    agrees(written, value / 100.0, found):
                continue
            missing.append((f"toy {section}.{toy}", written, claim.strip()[:60]))

    print(f"Claims rows citing a toy: {len(rows)}. Figures in them: {checked}.")
    print(f"Not found in the cited toy's output or source: {len(missing)}; "
          f"{len(JUDGED)} judged ones are recorded in the file with the reason.")
    for toy, written, claim in missing:
        print(f"    {toy:12s} {written:>12s}   {claim}")
    if nocache:
        print(f"No cached output for: {', '.join(sorted(nocache))}")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
