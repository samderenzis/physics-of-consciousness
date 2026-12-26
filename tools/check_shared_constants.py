#!/usr/bin/env python3
"""Hold the toys' own constants to the shared values the study declares.

`docs/source/shared.tsv` exists so that a quantity more than one section uses
has one value. `check_shared.py` enforces that in the prose: it reads the pages
and fails when a retired figure reappears there. It reads the toys only to catch
a retired figure left in a docstring. Nothing has ever held a toy's *constants*
to the registry, and so nothing noticed that `shared.tsv` declared body
temperature as 310 K, "for every thermal figure", naming sections 04 and 08,
while section 08's own toy ran at 310.15 K and so did section 19's. Eleven other
toys ran at 310. The difference changed no printed figure, which is why it
survived: every gate passed, the pages agreed with the toys, and the registry
disagreed with two of them in silence.

The fault it guards against is not a wrong number. It is two numbers for one
quantity, which is the thing a shared-value registry is for.

This gate reads the registry, takes the entries whose value begins with a
number, and checks every assignment in the toys whose name is one of that
entry's known spellings. A value that differs by more than a part in ten
thousand fails.

What it cannot do is notice a shared quantity that a toy hard-codes inline
rather than naming, or one the registry has never heard of. ALIASES has to be
told each name by hand, which is a weakness: a toy that invents a new spelling
escapes until someone adds it here.
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHARED = os.path.join(ROOT, "docs", "source", "shared.tsv")

# registry key -> the names the toys use for it
ALIASES = {
    "body_temp": ["T_BODY", "TEMP_BODY", "T_B"],
    "report_rate": ["REPORT_RATE", "BITS_PER_SECOND"],
    "speech_rate": ["SPEECH_RATE"],
    "brain_power": ["BRAIN_W", "P_BRAIN", "BRAIN_POWER"],
    "brain_mass": ["M_BRAIN", "BRAIN_KG"],
}

ASSIGN = re.compile(r"^\s*([A-Z][A-Z0-9_]{0,30})\s*=\s*([-+]?[0-9][0-9.eE+-]*)\s*(?:#.*)?$")
TOL = 1e-4


def registry():
    """The shared values that begin with a number, as {key: (value, text)}."""
    out = {}
    with open(SHARED, encoding="utf-8") as fh:
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 2 or parts[0] in ("key", ""):
                continue
            key, text = parts[0], parts[1]
            m = re.match(r"\s*([-+]?[0-9][0-9.]*(?:[eE][-+]?[0-9]+)?)", text)
            if m:
                out[key] = (float(m.group(1)), text)
    return out


def main():
    shared = registry()
    want = {}
    for key, names in ALIASES.items():
        if key in shared:
            for n in names:
                want[n] = (key, shared[key][0], shared[key][1])

    problems, checked = [], 0
    for path in sorted(glob.glob(os.path.join(ROOT, "toys", "*", "[0-9][0-9]_*.py"))):
        rel = os.path.relpath(path, ROOT)
        with open(path, encoding="utf-8") as fh:
            for number, line in enumerate(fh, 1):
                m = ASSIGN.match(line.rstrip("\n"))
                if not m or m.group(1) not in want:
                    continue
                name, raw = m.group(1), m.group(2)
                try:
                    value = float(raw)
                except ValueError:
                    continue
                key, ref, text = want[name]
                checked += 1
                if ref and abs(value - ref) / abs(ref) > TOL:
                    problems.append(
                        f"{rel}:{number}: {name} is {raw}, where shared.tsv gives "
                        f"'{key}' as {text}. One quantity, two values.")

    if problems:
        print(f"Toy constants against the shared registry: {len(problems)} problems")
        for p in problems:
            print(" - " + p)
        return 1
    print(f"Toy constants against the shared registry: {checked} assignments checked "
          f"across {len(want)} known names, every one matching its declared value.")
    print("Whether the declared value is right is a separate question, and not this gate's.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
