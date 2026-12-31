#!/usr/bin/env python3
"""Hold the mathematics to what GitHub will actually render.

GitHub runs its markdown parser before its mathematics renderer, and the two
disagree. A formula that is right in LaTeX can reach a reader wrong in five ways,
and each has happened on this study's published pages:

1. A backslash before punctuation is removed. CommonMark treats a backslash before
   any of ``!"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~`` as an escape. So `\\#` printed an
   error box in section 19, `\\{` lost its brace, and until version 1.15.2 the thin
   space `\\,` left a stray comma in about 200 formulas and `\\!` left a mark that
   reads as a factorial. `\\\\` loses the line break, so rows run together.
2. A macro is refused. `\\operatorname` prints "The following macros are not allowed".
3. A dollar sign touches a letter or a digit. `13.1 $\\mu$V` is not taken for
   mathematics at all, and the reader sees the dollars and the code. The same goes
   for a formula that ends in `)` just before another `)`.
4. A `|` inside a formula in a table ends the cell, and the formula with it.
5. A star or an underscore pairs up as emphasis. A pair of stars inside one formula
   comes back as underscores. A pair of underscores in two different formulas breaks
   both.

What is safe, and was seen to work on GitHub: a backslash and a space for a gap,
`\\mathrm` for a named function, `\\ast` for a star, `\\lvert`, `\\vert` and `\\rvert`
for bars, `\\lbrace` and `\\rbrace` for braces, `\\lt` for a less-than, a space after
an underscore that would pair up, and a unit written as plain text outside the dollars.

It also forbids `<` immediately before a letter, which is the one shape in a
formula that a markdown parser can mistake for the opening of an HTML tag.

What it cannot do is tell you whether a formula is correct, or whether it says
what the prose beside it claims. It checks that the characters survive the trip.
"""
import glob
import os
import re
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "docs", "source")
ALSO = ("README.md", "study/*.md", "papers/*/*.md", "docs/*.md")
TOO_LONG = "full-study.md"   # GitHub does not display it, and it repeats the pages

MATH = re.compile(r"\$\$(?P<display>.+?)\$\$"
                  r"|(?<![\\$])\$(?!\$)(?P<inline>(?:[^$\n]|\\\$)+?)(?<!\\)\$(?!\$)")
ESCAPED = re.compile(r"\\([!-/:-@\[-`{-~]|$)")
TAGLIKE = re.compile(r"<(?=[A-Za-z/])")
REFUSED = re.compile(r"\\(operatorname|boldsymbol|def|let|newcommand|renewcommand|DeclareMathOperator|require)\b")
BEFORE = " \t(\u00a0"
AFTER = " \t,:.;)-'/*\u00a0"
MONEY = re.compile(r"\$\d[\d,.]*\s[a-z]{2,}\b")   # "$20 million was spent, $" is two amounts, not a formula
INSTEAD = {"#": "say what is counted, as section 19 now does",
           "&": "write the word, as section 23 now does",
           "{": r"use \lbrace", "}": r"use \rbrace",
           "_": r"use \_ outside mathematics only", "%": r"use \% outside mathematics only",
           "$": "write the amount outside mathematics",
           ",": "use a backslash and a space", ";": "use a backslash and a space",
           ":": "use a backslash and a space", "!": "leave it out",
           "|": r"use \Vert", "\\": "write each case on one line",
           "": "do not end a line on it"}


def blanked(pattern, text):
    """The text with every match turned to spaces, so that places and line numbers stay the same."""
    return re.sub(pattern, lambda match: re.sub(r"[^\n]", " ", match.group(0)), text)


def without_code(text):
    text = blanked(r"(?ms)^[ \t]*```.*?^[ \t]*```[ \t]*$", text)
    return blanked(r"(`+)(?!`).*?(?<!`)\1(?!`)", text)


def blocks(text):
    """Pieces that the markdown parser reads as one run of text, each with its place."""
    start, held = 0, None
    for line in text.splitlines(keepends=True):
        bare = line.strip()
        fresh = not bare or bare[0] in "|#" or re.match(r"(?:[-*+]|\d+[.)])\s", bare)
        if fresh and held is not None:
            yield held, text[held:start]
            held = None
        if bare.startswith("|"):
            at = start
            for cell in line.split("|"):
                yield at, cell
                at += len(cell) + 1
        elif bare and held is None:
            held = start
        start += len(line)
    if held is not None:
        yield held, text[held:]


def emphasis(text):
    """The pairs of underscores that CommonMark would turn into emphasis, as places in the text."""
    def kind(character):
        if not character or character.isspace():
            return "space"
        return "mark" if unicodedata.category(character)[0] in "PS" and (
            character.isascii() or unicodedata.category(character)[0] == "P") else "word"

    waiting, pairs = [], []
    for run in re.finditer(r"(?<!\\)_+", text):
        before = kind(text[run.start() - 1:run.start()])
        after = kind(text[run.end():run.end() + 1])
        left = after != "space" and (after != "mark" or before != "word")
        right = before != "space" and (before != "mark" or after != "word")
        if right and (not left or after == "mark") and waiting:
            pairs.append((waiting.pop(), run.start()))
        elif left and (not right or before == "mark"):
            waiting.append(run.start())
    return pairs


def check(text):
    """Every fault in one page, as (line number, what is wrong), and how many formulas it holds."""
    text = without_code(text)
    faults, checked = [], 0

    def fault(place, words):
        faults.append((text.count("\n", 0, place) + 1, words))

    for start, piece in blocks(text):
        spans = []
        for match in MATH.finditer(piece):
            if match["inline"] and MONEY.match(match.group(0)):
                continue
            checked += 1
            at = start + match.start()
            body = match["display"] or match["inline"]
            spans.append(match.span())
            for character in ESCAPED.findall(body):
                fault(at, f"\\{character} inside mathematics. GitHub strips the backslash before the "
                          f"renderer sees it; {INSTEAD.get(character, 'write it another way')}")
            for macro in REFUSED.findall(body):
                fault(at, f"\\{macro} inside mathematics, which GitHub refuses to draw; "
                          r"use \mathrm for a named function")
            if "*" in body:
                fault(at, r"* inside mathematics, which two of can turn into underscores; use \ast")
            if TAGLIKE.search(body):
                fault(at, "'<' before a letter inside mathematics, which a "
                          r"markdown parser can read as an HTML tag; use \lt")
            if match["inline"]:
                before, after = piece[:match.start()][-1:], piece[match.end():][:1]
                if (before and before not in BEFORE + "\n") or (after and after not in AFTER + "\n"):
                    fault(at, f"{match.group(0)} touches {before + match.group(0) + after!r}, so GitHub shows "
                              "the dollars and the code; write the unit outside, or take the number in")
                if body.endswith(")") and after == ")":
                    fault(at, f"{match.group(0)} ends in a bracket just before another, so GitHub shows "
                              "the dollars and the code; write the formula another way")
        rest = blanked(MATH, piece)
        for match in re.finditer(r"(?<!\\)\$", rest):
            if not rest[match.end():][:1].isdigit() or "\\" in rest[match.start():]:
                fault(start + match.start(), r"a dollar sign with no partner. In a table a | ends the cell: "
                                             r"use \lvert, \vert or \rvert inside a formula")
        where = lambda place: next((k for k, (a, b) in enumerate(spans) if a <= place < b), None)
        for first, second in emphasis(blanked(r"\]\([^)\s]*\)", piece)):
            if where(first) != where(second):
                fault(start + first, "an underscore here pairs up with one in another formula, and breaks "
                                     "both; put a space after it")
    return faults, checked


def main():
    paths = sorted(glob.glob(os.path.join(SRC, "**", "*.md"), recursive=True))
    for pattern in ALSO:
        paths += sorted(p for p in glob.glob(os.path.join(ROOT, pattern))
                        if os.path.basename(p) != TOO_LONG and p not in paths)
    problems, checked = [], 0
    for path in paths:
        with open(path, encoding="utf-8") as handle:
            faults, count = check(handle.read())
        checked += count
        rel = os.path.relpath(path, ROOT)
        problems += [f"{rel}:{line}: {words}" for line, words in faults]
    if problems:
        print(f"Mathematics as GitHub renders it: {len(problems)} problems")
        for problem in problems:
            print(" - " + problem)
        return 1
    print(f"Mathematics as GitHub renders it: {checked} formulas in {len(paths)} pages, none with a stripped "
          "backslash, a refused macro, a dollar GitHub would miss, or a star or underscore read as emphasis.")
    print("Whether a formula is correct is a separate question, and not this gate's.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
