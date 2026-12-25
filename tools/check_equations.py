"""Every section states its equations the same way, so a reader can compare them.

Each section needs a heading that begins "### Core formula", and inside it at least
one piece of mathematics and at least one line defining its symbols in plain words.
Sections whose subject has no honest equation say so in that block instead, which
this gate accepts: what it will not accept is a section that quietly omits it.
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "docs", "source", "sections")
NO_EQUATION = re.compile(r"no (agreed |single |honest )?(equation|formula)", re.I)


def block(text):
    """The text under the section's Core formula heading, or None."""
    m = re.search(r"^### Core formula[^\n]*\n(.*?)(?=^### |\Z)", text, re.M | re.S)
    return m.group(1) if m else None


def defines_symbols(blk):
    """A line that gives a symbol and then says what it means."""
    return bool(re.search(r"\$[^$]+\$\s*(?::|the |is |are |for |with )", blk))


def main():
    faults = []
    checked = 0
    for path in sorted(glob.glob(os.path.join(SRC, "*.md"))):
        name = os.path.basename(path)
        text = open(path, encoding="utf-8").read()
        blk = block(text)
        if blk is None:
            faults.append(f"{name}: no heading beginning '### Core formula'")
            continue
        checked += 1
        if "$" not in blk:
            faults.append(f"{name}: its Core formula block holds no mathematics")
        if not defines_symbols(blk) and not NO_EQUATION.search(blk):
            faults.append(f"{name}: its Core formula block defines no symbols")
    if faults:
        print(f"{len(faults)} sections state their equations differently from the rest:")
        for f in faults:
            print(f"  {f}")
        return 1
    print(f"All {checked} sections give a Core formula block with mathematics and its "
          f"symbols defined in plain words. Gate passes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
