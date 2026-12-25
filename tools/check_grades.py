"""Gate: every piece of evidence carries a grade, and the grades agree.

Three checks.
1. Each grade word used in a section is one of those defined in the methods table.
2. Each bullet under a section's evidence heading carries a grade, unless the bullet
   reports an absence of evidence, which has no record to grade.
3. Where a bullet and a row of the claims table cite the same source, by surname and
   year, the two give it the same grade. This covers every graded bullet in a section,
   not only those under an evidence heading, so a grade written anywhere is still held
   against the claims table.
4. A bullet graded Peer-reviewed or Replicated rests on at least one source the sources
   list gives a journal or a DOI for. A preprint that was later published counts as
   published once its sources line says where. A bullet may still cite a preprint beside
   a published source, as an earlier version or a newer result, so only a bullet whose
   every named source is a preprint is flagged.
Sources are paired by surname and year. A surname of fewer than three letters is matched
only inside an explicit citation, because a shorter pattern would pair ordinary words with
any nearby date. A bullet is read whole, with its wrapped continuation lines joined: the
source is wrapped at about 95 characters, so most of a bullet's citations sit past the
first line, and reading only the line that begins with a dash hid them from check 3.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), 'docs', 'source')
EVIDENCE_HEADINGS = ('### Evidence for', '### Empirical support')
ABSENCE = ('No evidence', 'No direct evidence', 'None yet', 'None for',
           'no paper that supports')


def grades_defined():
    text = open(os.path.join(SRC, '03_methods.md')).read()
    return set(re.findall(r'^\| \*\*([A-Za-z -]+)\*\* \|', text, re.M))


GRADED = re.compile(r'- \*\*([A-Za-z -]+)\.\*\* ')


def section_bullets(defined):
    """(file, line, under_evidence_heading) for every bullet a grade applies to.

    A bullet under an evidence heading must carry a grade. A graded bullet elsewhere
    in the section, such as one under a subsection written for a particular test, is
    checked as well, because a grade means the same wherever it is written. Under an
    evidence heading the grade opens the bullet, so a reader can scan the column. A
    bullet elsewhere counts when it carries a defined grade anywhere in it, because
    many of those open with a bold label of another kind and close with the grade.
    """
    out = []
    folder = os.path.join(SRC, 'sections')
    for name in sorted(os.listdir(folder)):
        if not name.endswith('.md'):
            continue
        for inside, line in whole_bullets(os.path.join(folder, name)):
            if inside:
                m = GRADED.match(line)
                out.append((name, line, True, m.group(1) if m else None))
                continue
            grade = carried(line, defined)
            if grade:
                out.append((name, line, False, grade))
    return out


def whole_bullets(path):
    """(under_evidence_heading, bullet) for each bullet, wrapped lines joined.

    The source is wrapped at about 95 characters, so most of a bullet sits on
    continuation lines indented by two spaces. Reading only the line that starts
    with '- ' hides every citation past the first wrap, which is most of them.
    """
    out, inside, buf, buf_inside = [], False, None, False
    for line in open(path).read().split('\n'):
        if line.startswith('### ') or line.startswith('## '):
            if buf is not None:
                out.append((buf_inside, buf))
                buf = None
            inside = line.strip() in EVIDENCE_HEADINGS
            continue
        if line.startswith('- '):
            if buf is not None:
                out.append((buf_inside, buf))
            buf, buf_inside = line, inside
            continue
        if buf is not None and line.startswith('  ') and line.strip():
            buf = buf + ' ' + line.strip()
            continue
        if buf is not None:
            out.append((buf_inside, buf))
            buf = None
    if buf is not None:
        out.append((buf_inside, buf))
    return out


def carried(line, defined):
    """The first defined grade written anywhere in a line, if there is one."""
    best = None
    for g in defined:
        at = line.find('**%s.**' % g)
        if at != -1 and (best is None or at < best[0]):
            best = (at, g)
    return best[1] if best else None


def claim_grades():
    """source citation -> grade, from the claims table."""
    out = {}
    for line in open(os.path.join(SRC, '91_claims.md')).read().split('\n'):
        if not line.startswith('| '):
            continue
        cells = [c.strip() for c in line.strip('|').split('|')]
        if len(cells) < 5:
            continue
        source, grade = cells[2], cells[4]
        if grade.startswith('**'):
            grade = grade.strip('*')
        for key in cites(source):
            out.setdefault(key, set()).add(grade)
    return out


JOURNAL = re.compile(r'\*[A-Z][^*]{3,}\*')


def preprint_only():
    """(surname, year) pairs whose sources line names a preprint and no journal."""
    out = set()
    for line in open(os.path.join(SRC, '99_sources.md')).read().split('\n'):
        if not line.startswith('- '):
            continue
        if 'arXiv:' not in line and 'bioRxiv' not in line:
            continue
        if JOURNAL.search(line) or 'doi:' in line:
            continue
        m = re.match(r'- ([A-Z][A-Za-z\u00c0-\u00ff\'-]{2,})', line)
        y = re.search(r'\((\d{4})\)', line)
        if m and y:
            out.add((m.group(1), y.group(1)))
    return out


# A surname of three letters or more, then a year within the same cell. The length
# floor keeps ordinary capitalised words from pairing with a nearby date.
LONG_NAME = re.compile(r'([A-Z][A-Za-z\u00c0-\u00ff\'-]{2,})[^|]{0,80}?\(?((?:19|20)\d\d)')
# Two-letter surnames, such as Hu or Yin, fall under that floor, so they are matched
# only in the two forms a citation actually takes, which no ordinary phrase imitates.
SHORT_NAME = re.compile(r'\b([A-Z][A-Za-z\u00c0-\u00ff])\b\s*'
                        r'(?:et al\.|&|and)?[^|]{0,30}?\(((?:19|20)\d\d)\)')


def cites(text):
    """(surname, year) pairs named in a piece of text."""
    found = set()
    for pattern in (LONG_NAME, SHORT_NAME):
        for m in pattern.finditer(text):
            found.add((m.group(1), m.group(2)))
    return found


def tally():
    """The four counts and the list of problems, so a test can read them too.

    The methods section quotes these numbers in prose, and on 18 December its
    quoted total was found to be six too high because it had been counted by
    hand. test_methods_counts_match_the_gate now holds the prose to this tally.
    """
    defined = grades_defined()
    bullets = section_bullets(defined)
    claims = claim_grades()
    unpublished = preprint_only()
    problems = []
    graded = absent = checked = elsewhere = 0

    for name, line, under_heading, grade in bullets:
        if grade is None:
            if any(a in line for a in ABSENCE):
                absent += 1
                continue
            problems.append('%s: no grade on "%s"' % (name, line[2:60]))
            continue
        if under_heading:
            graded += 1
        else:
            elsewhere += 1
        if grade not in defined:
            problems.append('%s: grade "%s" is not in the methods table' % (name, grade))
            continue
        if grade in ('Derived here', 'Recomputed here'):
            # these build on cited inputs, whose own grade is the input's, not the result's
            continue
        keys = cites(line)
        if grade in ('Peer-reviewed', 'Replicated') and keys <= unpublished and keys:
            problems.append('%s: "%s" is graded %s but every source it names is a '
                            'preprint: %s'
                            % (name, line[2:60], grade,
                               ', '.join('%s %s' % k for k in sorted(keys))))
        for key in keys:
            if key in claims and grade not in claims[key]:
                checked += 1
                problems.append('%s: %s %s graded %s here and %s in the claims table'
                                % (name, key[0], key[1], grade,
                                   ' or '.join(sorted(claims[key]))))
            elif key in claims:
                checked += 1

    return graded, elsewhere, absent, checked, problems


def main():
    graded, elsewhere, absent, checked, problems = tally()
    print('%d graded pieces of evidence under the evidence headings, %d graded '
          'elsewhere in a section, %d absences, %d source grades cross-checked'
          % (graded, elsewhere, absent, checked))
    if problems:
        for p in problems:
            print('  ' + p)
        print('gate fails')
        return 1
    print('every piece of evidence carries a defined grade and the grades agree: gate passes')
    return 0


if __name__ == '__main__':
    sys.exit(main())
