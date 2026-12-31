"""Every source entry that states a research figure says how the source was read.

A figure in the sources list is only as good as the reading behind it. An entry that
gives a count of subjects or an effect size without saying whether the paper was read in
full, read in abstract, or not read at all invites a later session to treat it as
checked. This gate requires each such entry to say which it was.

It does not check whether the figure is right, which needs the paper, and it does not
object to an entry that carries only citation data.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCES = os.path.join(ROOT, "docs", "source", "99_sources.md")

# A research figure of the entry's own, as against a volume, page or year.
CLAIM = re.compile(
    r"\b\d[\d,.]*\s*(?:per cent|trials|patients|subjects|participants|studies|cases|"
    r"readings|sessions|mediums|groups|flocking events)\b|"
    r"\b(?:Z|p|P|d|g|r)\s*=\s*[\d.]|\beffect size of\b", re.I)

# How the entry says it was read.
PROVENANCE = re.compile(
    r"read in full|abstract read|not read here|read through|read by title|"
    r"according to pubmed|read here|secondary|unverified|could not be read|"
    r"recorded from a search|provenance", re.I)


BACKLOG = 60

GRADES_THAT_ASSERT_A_READING = ("Peer-reviewed", "Replicated")


def silent_entries():
    """Claims rows graded as read whose source entry never says how it was read.

    The check above only looks at entries that state a figure themselves, so an entry
    can state nothing and still carry a section's figures on its authority: that is how
    the Transparent Psi entry escaped it. This counts the gap and fails only if it grows,
    because writing a provenance note for a paper nobody has re-read would be worse than
    leaving the gap visible. The backlog itself is open check 52.
    """
    sources = os.path.join(ROOT, "docs", "source", "99_sources.md")
    claims = os.path.join(ROOT, "docs", "source", "91_claims.md")
    index = {}
    with open(sources, encoding="utf-8") as fh:
        for line in fh:
            if not line.startswith("- "):
                continue
            m = re.match(r"- ([A-Z][A-Za-z\u00c0-\u024f'\u2013-]+)", line)
            if m:
                index.setdefault(m.group(1), []).append(line.strip())
    out = set()
    with open(claims, encoding="utf-8") as fh:
        for row in fh:
            if not row.startswith("| "):
                continue
            cells = [c.strip() for c in row.split("|")]
            if len(cells) < 7 or cells[5] not in GRADES_THAT_ASSERT_A_READING:
                continue
            years = re.findall(r"\b(?:19|20)\d\d\b", cells[3])
            for m in re.finditer(r"\b([A-Z][A-Za-z\u00c0-\u024f'-]{3,})\b", cells[3]):
                # One surname can head several entries, so the ones whose year the row gives come
                # first. Until version 1.13.0 only the first entry under a name was ever read.
                named = index.get(m.group(1), [])
                named = sorted(named, key=lambda e: not any(y in e for y in years))
                for entry in named:
                    if not PROVENANCE.search(entry):
                        out.add((cells[1], m.group(1)))
                    break
    return sorted(out)


def main():
    entries = [l.strip() for l in open(SOURCES, encoding="utf-8") if l.startswith("- ")]
    with_figures = [e for e in entries if CLAIM.search(e)]
    silent = [e for e in with_figures if not PROVENANCE.search(e)]
    if silent:
        print(f"{len(silent)} source entries state a figure without saying how they were read:")
        for e in silent:
            print(f"  {e[:110]}")
        return 1
    print(f"All {len(with_figures)} source entries that state a research figure say how the "
          f"source was read, out of {len(entries)} entries. Gate passes.")
    backlog = silent_entries()
    if len(backlog) > BACKLOG:
        print(f"{len(backlog)} claims rows graded as read cite a source entry that never says")
        print(f"how the paper was read, up from {BACKLOG}. Either say how the new one was read,")
        print("or grade the claim by what the study can actually show.")
        for sec, name in backlog[:20]:
            print(f"  section {sec}: {name}")
        return 1
    print(f"{len(backlog)} claims rows graded as read cite an entry that does not say how it")
    print(f"was read, which is open check 52 and is not above the recorded {BACKLOG}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
