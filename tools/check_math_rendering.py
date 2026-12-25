#!/usr/bin/env python3
"""Hold the mathematics to what GitHub will actually render.

GitHub runs its markdown parser before its mathematics renderer, and the two
disagree about the backslash. CommonMark treats a backslash before any of
``!"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~`` as an escape and removes it, so a formula
written correctly in LaTeX can arrive at the renderer with the backslash gone.

Section 19 carried `\\#` for a count. GitHub delivered a bare `#` to the
renderer, which answered "You can't use 'macro parameter character #' in math
mode" and printed that error in place of the formula, on the published page, for
as long as the page existed. Nothing here noticed: the source was valid LaTeX,
the build reproduced it exactly, and every gate passed. The reader saw an error
box. Sections 7, 23 and 30 carried the same shape in `\\{`, `\\}` and `\\&`,
where the failure is quieter: braces simply vanish from the rendered set.

This gate forbids those escapes inside mathematics, and the alternatives are
ordinary LaTeX: `\\lbrace` and `\\rbrace` for braces, `\\lt` for a less-than, a
word for an ampersand, and for a count, saying what is counted.

It also forbids `<` immediately before a letter, which is the one shape in a
formula that a markdown parser can mistake for the opening of an HTML tag.

What it cannot do is tell you whether a formula is correct, or whether it says
what the prose beside it claims. It checks that the characters survive the trip.
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "docs", "source")

MATH = re.compile(r"(?<!\$)\$(?!\$)((?:[^$\n]|\\\$)+?)(?<!\\)\$(?!\$)|\$\$(.+?)\$\$", re.S)
ESCAPED = re.compile(r"\\([#%&_{}$])")
TAGLIKE = re.compile(r"<(?=[A-Za-z/])")
INSTEAD = {"#": "say what is counted, as section 19 now does",
           "&": "write the word, as section 23 now does",
           "{": r"use \lbrace", "}": r"use \rbrace",
           "_": r"use \_ outside mathematics only", "%": r"use \%% outside mathematics only",
           "$": "write the amount outside mathematics"}


def main():
    problems = []
    checked = 0
    for path in sorted(glob.glob(os.path.join(SRC, "**", "*.md"), recursive=True)):
        rel = os.path.relpath(path, ROOT)
        with open(path, encoding="utf-8") as handle:
            for number, line in enumerate(handle, 1):
                for match in MATH.finditer(line):
                    checked += 1
                    body = match.group(1) or match.group(2) or ""
                    for character in ESCAPED.findall(body):
                        problems.append(
                            f"{rel}:{number}: \\{character} inside mathematics. GitHub strips "
                            f"the backslash before the renderer sees it; "
                            f"{INSTEAD.get(character, 'write it another way')}")
                    if TAGLIKE.search(body):
                        problems.append(
                            f"{rel}:{number}: '<' before a letter inside mathematics, which a "
                            r"markdown parser can read as an HTML tag; use \lt")
    if problems:
        print(f"Mathematics as GitHub renders it: {len(problems)} problems")
        for problem in problems:
            print(" - " + problem)
        return 1
    print(f"Mathematics as GitHub renders it: {checked} formulas, none carrying a backslash "
          "escape or a tag-like '<' that would not survive the markdown parser.")
    print("Whether a formula is correct is a separate question, and not this gate's.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
