#!/usr/bin/env python3
"""Fail if the rebuilt pages differ from the committed ones by more than a processor's rounding.

Run it after tools/build_readme.py. Every generated page is compared with the copy in the last
commit, line by line. Three things may differ, and nothing else:

* the build date;
* a number written with a decimal point or an exponent, by at most one in its last printed place;
* two numbers that are both under 1e-9 in size, where what is printed is left over from an exact
  cancellation.

The words around the numbers must match exactly, a whole number may not change at all, and a line
may not come or go. The code of every toy is on the pages too, so an edit that was never built
fails here as well.

The plain `git diff` this replaces failed on version 1.13.0. Ten toys printed something that hung
on the last digit of a sum, which differs from one processor to the next: a tie between two
letters, a cluster of stars that is chaotic by nature, a residue of pure rounding. Those toys were
mended, because one flipped tie can move whole numbers and this gate would rightly fail. The
allowance is for what is left.

Run: python tools/build_readme.py --jobs 4 && python tools/check_drift.py
"""
import glob
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NUMBER = re.compile(r"[-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?")
BUILT = re.compile(r"Working draft v[0-9.]*, built \d{4}-\d\d-\d\d")
NOTHING = 1e-9


def last_place(text):
    """The size of one unit in the last printed place of a number, or 0 for a whole number."""
    body, _, power = text.lower().partition("e")
    decimals = len(body.partition(".")[2])
    if not decimals and not power:
        return 0.0
    return 10.0 ** (int(power or 0) - decimals)


def only_rounding(old, new):
    """True if two lines say the same thing, down to the rounding of their decimals."""
    if NUMBER.sub("#", old) != NUMBER.sub("#", new):
        return False
    for a, b in zip(NUMBER.findall(old), NUMBER.findall(new)):
        if a == b:
            continue
        x, y = float(a), float(b)
        if abs(x) < NOTHING and abs(y) < NOTHING:
            continue
        unit = max(last_place(a), last_place(b))
        if not unit or abs(x - y) > 1.001 * unit:
            return False
    return True


def compare(old, new):
    """(line pairs that really differ, how many differ by rounding alone)."""
    old, new = (BUILT.sub("Working draft", t).split("\n") for t in (old, new))
    if len(old) != len(new):
        first = next((i for i, (a, b) in enumerate(zip(old, new)) if not only_rounding(a, b)),
                     min(len(old), len(new)) - 1)
        return [(first + 1, old[first], new[first])], 0
    real, small = [], 0
    for number, (a, b) in enumerate(zip(old, new), 1):
        if a == b:
            continue
        if only_rounding(a, b):
            small += 1
        else:
            real.append((number, a, b))
    return real, small


def committed(path):
    """A page as the last commit holds it, or None if it holds none."""
    shown = subprocess.run(["git", "show", f"HEAD:{path}"], cwd=ROOT, capture_output=True)
    return shown.stdout.decode("utf-8") if shown.returncode == 0 else None


def main():
    inside = subprocess.run(["git", "rev-parse", "--verify", "HEAD"], cwd=ROOT, capture_output=True)
    if inside.returncode:
        print("Not a git checkout with a commit, so there is nothing to compare the pages with.")
        return 1 if os.environ.get("CI") else 0
    listed = subprocess.run(["git", "ls-files", "README.md", "study", "docs/full-study.md"],
                            cwd=ROOT, capture_output=True, text=True).stdout.split("\n")
    here = {"README.md", "docs/full-study.md"} | {
        os.path.relpath(p, ROOT).replace(os.sep, "/") for p in glob.glob(os.path.join(ROOT, "study", "*"))}
    problems, rounding = [], 0
    for path in sorted(here | {p for p in listed if p}):
        old = committed(path)
        full = os.path.join(ROOT, path)
        if old is None or not os.path.exists(full):
            problems.append(f"{path}: {'not committed' if old is None else 'committed, and not built any more'}")
            continue
        with open(full, encoding="utf-8") as fh:
            real, small = compare(old, fh.read())
        rounding += small
        for number, a, b in real:
            problems.append(f"{path}, line {number}\n        committed: {a.strip()[:150]}\n        rebuilt:   {b.strip()[:150]}")
    print(f"{len(here)} pages compared with the last commit; {rounding} line(s) differ by rounding alone.")
    if problems:
        print(f"{len(problems)} difference(s) that rounding does not explain:")
        for problem in problems[:60]:
            print(f"    {problem}")
        print("Run tools/build_readme.py and commit what it writes, or find what made a toy print something else.")
        return 1
    print("The pages match docs/ and toys/: gate passes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
