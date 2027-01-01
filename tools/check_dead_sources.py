#!/usr/bin/env python3
"""Fail if the sources list holds an entry that nothing in the study uses.

A source list is a record of what the study read, so an entry no section, page,
claim or toy cites is either a citation that went missing in a rewrite or a
reading list item the study cannot vouch for. Either way a reader should not
meet it. An entry whose first author is not named in the text passes only if its
own line says how the text refers to it instead, as "cited in the text as X".
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCES = os.path.join(ROOT, 'docs', 'source', '99_sources.md')

# a surname the text would never spell out, because the study names the work instead
NAMED_IN_THE_TEXT = re.compile(r'cited in the text as ([^.;]+)', re.I)


def body_text():
    """Everything in the study that could cite a source."""
    out = []
    pats = [
        os.path.join(ROOT, 'docs', 'source', 'sections', '*.md'),
        os.path.join(ROOT, 'docs', 'source', 'parts', '*.md'),
        os.path.join(ROOT, 'docs', 'source', '0*.md'),
        os.path.join(ROOT, 'docs', 'source', '10_*.md'),
        os.path.join(ROOT, 'docs', 'source', '9[0-8]_*.md'),
        os.path.join(ROOT, 'toys', '*', '*.py'),
        os.path.join(ROOT, 'tools', '*.py'),
    ]
    for pat in pats:
        for path in glob.glob(pat):
            with open(path, encoding='utf-8', errors='ignore') as fh:
                out.append(fh.read())
    return '\n'.join(out)


def main():
    text = body_text()
    entries = 0
    dead = []
    with open(SOURCES, encoding='utf-8') as fh:
        for n, line in enumerate(fh, 1):
            if not line.startswith('- '):
                continue
            entries += 1
            m = re.match(r"- ([A-Z][A-Za-z\u00c0-\u024f'\u2013-]+)", line)
            if not m:
                continue
            surname = m.group(1)
            if surname in text:
                continue
            alias = NAMED_IN_THE_TEXT.search(line)
            if alias and alias.group(1).strip() in text:
                continue
            dead.append((n, line.strip()[:90]))

    if dead:
        print(f'{len(dead)} source entries that nothing in the study cites:')
        for n, snippet in dead:
            print(f'  line {n}: {snippet}')
        print('Cite the entry where it belongs, or add "cited in the text as X" to its line,')
        print('or drop it, because the study cannot vouch for a source it never used.')
        return 1

    print(f'Every one of the {entries} source entries is cited somewhere in the study.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
