#!/usr/bin/env python3
"""Fail if a measured bound is attributed to an experiment the sources never name.

A section can credit a number to a named experiment rather than to an author,
writing "R_0 > 4.9e-10 m (XENONnT, 90 %)". Every other gate here looks for an
Author-Year citation, so a bare experiment or collaboration name passes them all
and the number ends up in the study with nothing behind it. That is how the
XENONnT bound stood in section 1 from the version that introduced it until
v1.8.3: correct, as it turned out, and uncited.

This gate reads the shape that carries the fault, a name sitting next to a
confidence level, and asks only that the name appear somewhere in the sources
list. It does not check that the name belongs to the right entry; a reader who
can find the name can follow it from there.
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCES = os.path.join(ROOT, 'docs', 'source', '99_sources.md')

# "(XENONnT, 90 %)", "(Gran Sasso, 95 %)", "(LIGO 90 per cent)"
ATTRIBUTED = re.compile(
    r"\(([A-Z][A-Za-z0-9\u00C0-\u024F][A-Za-z0-9 .&'\u00C0-\u024F-]{1,34}?),?\s*(\d{2,3})\s*(?:%|per cent)"
)
HAS_YEAR = re.compile(r'\b(?:19|20)\d{2}\b')


def main():
    with open(SOURCES, encoding='utf-8') as fh:
        sources = fh.read()

    pats = [
        os.path.join(ROOT, 'docs', 'source', 'sections', '*.md'),
        os.path.join(ROOT, 'docs', 'source', 'parts', '*.md'),
        os.path.join(ROOT, 'docs', 'source', '9[0-8]_*.md'),
    ]
    checked = 0
    missing = []
    for pat in pats:
        for path in sorted(glob.glob(pat)):
            rel = os.path.relpath(path, ROOT)
            with open(path, encoding='utf-8') as fh:
                for n, line in enumerate(fh, 1):
                    for m in ATTRIBUTED.finditer(line):
                        name = m.group(1).strip()
                        # an Author-Year citation is already every other gate's business
                        if HAS_YEAR.search(name):
                            continue
                        checked += 1
                        if name not in sources:
                            missing.append((rel, n, name, m.group(2)))

    if missing:
        print(f'{len(missing)} bound(s) credited to an experiment the sources never name:')
        for rel, n, name, cl in missing:
            print(f'  {rel} line {n}: "{name}" at {cl} % is in no entry of 99_sources.md')
        print('Add the experiment\'s paper to the sources list, or name the experiment in the')
        print('entry that reports it, because a number with nothing behind it cannot be checked.')
        return 1

    print(f'All {checked} bound(s) credited to a named experiment are named in the sources.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
