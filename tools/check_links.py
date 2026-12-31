#!/usr/bin/env python3
"""Every relative link on a published page must lead somewhere.

The build resolves a link written as #heading, and reports one it cannot place. It does
not look at a link written as a path, and the front page's own text is written that way.
Two of those paths named pages that do not exist, study/cemi-field.md and
study/tunnel-physics-comparison.md, on the first page a visitor reads, and every gate
passed.

This one reads the pages as published, README.md and study/, and checks each relative
link two ways: the file it names is on disk, and the heading it names, if any, is in that
file. Links inside code blocks are left alone, and links to other sites are not followed.

Run: python3 tools/check_links.py
"""
import os
import re
import sys
from urllib.parse import unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from build_readme import anchors, split_fences  # noqa: E402

LINK = re.compile(r"\]\(([^)\s]+)\)|<a href=\"([^\"]+)\"")
ELSEWHERE = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|//)", re.I)


def pages(root):
    """The front page and every page under study/."""
    out = [os.path.join(root, "README.md")]
    study = os.path.join(root, "study")
    if os.path.isdir(study):
        out += [os.path.join(study, f) for f in sorted(os.listdir(study)) if f.endswith(".md")]
    return [p for p in out if os.path.exists(p)]


def links(text):
    """Every link target in the prose of a page."""
    for code, chunk in split_fences(text):
        if not code:
            yield from (a or b for a, b in LINK.findall(chunk))


def broken_links(root):
    """(page, link, what is wrong) for each relative link that leads nowhere, and a count."""
    heads, problems, checked = {}, [], 0
    for page in pages(root):
        with open(page, encoding="utf-8") as fh:
            text = fh.read()
        for link in links(text):
            if ELSEWHERE.match(link):
                continue
            checked += 1
            path, _, heading = unquote(link).partition("#")
            target = os.path.normpath(os.path.join(os.path.dirname(page), path)) if path else page
            name = os.path.relpath(page, root)
            if not os.path.exists(target):
                problems.append((name, link, "no such file"))
                continue
            if heading and target.endswith(".md"):
                if target not in heads:
                    with open(target, encoding="utf-8") as fh:
                        heads[target] = anchors(fh.read())
                if heading not in heads[target]:
                    problems.append((name, link, "no such heading"))
    return problems, checked


def main():
    problems, checked = broken_links(ROOT)
    if problems:
        print(f"{len(problems)} link(s) lead nowhere:")
        for page, link, why in problems:
            print(f"    {page}: {link} ({why})")
        return 1
    print(f"{checked} relative links across {len(pages(ROOT))} published pages all lead to a "
          "file and a heading that exist: gate passes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
