#!/usr/bin/env python3
"""Publication gate: fail while any *verify* marker remains in docs/source/ or toys/.

  python tools/check_verify.py              # list every marker; exit 1 if any remain
  python tools/check_verify.py --count      # print only the totals
  python tools/check_verify.py --reconcile  # also compare marks in the text with marks in Sources

Markers are the italic *verify* tags used for claims that were not re-read
against the original source (Open checks). The gate scans the section docs,
the synthesis, the Sources list and the toys' code (docstrings, comments and
print strings), so a mark in a toy's printed output is caught at its source.
An occurrence inside backticks is an explanation of the mark, not a mark,
and is not counted. The gate passes only when every marker has been checked
and removed.
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARK = re.compile(r"(?<!`)\*verify\*(?!`)")
SOURCES = os.path.join("docs", "source", "99_sources.md")


def files():
    # Hand-written sources only; docs/sections/ and the README are generated copies.
    docs = sorted(glob.glob(os.path.join(ROOT, "docs", "source", "**", "*.md"), recursive=True))
    toys = sorted(glob.glob(os.path.join(ROOT, "toys", "**", "*.py"), recursive=True))
    return docs + toys


def scan():
    hits = []
    for path in files():
        with open(path, encoding="utf-8") as fh:
            for n, line in enumerate(fh, 1):
                for m in MARK.finditer(line):
                    lo = max(0, m.start() - 160)
                    hits.append((os.path.relpath(path, ROOT), n, line[lo:m.end() + 60].strip()))
    return hits


def kind(rel):
    if rel == SOURCES:
        return "sources"
    if rel.startswith("toys"):
        return "toys"
    return "text"


NAME = re.compile(r"([A-Z][A-Za-zÀ-ÿ'\-]+)(?:,? (?:[A-Z]\.)+)*(?: et al\.)?(?:,? (?:&|and) [A-Z][A-Za-zÀ-ÿ'\-]+)*[ ,]*\(?((?:1[89]|20)\d\d)")
STOP = {"The", "In", "See", "Section", "Toy", "For", "On", "A", "An"}


def keys(ctx):
    """Surname and year pairs in a marker's context."""
    return {(a, y) for a, y in NAME.findall(ctx) if a not in STOP}


def reconcile(hits):
    """Compare marks in the text and toys with marks in Sources.

    Returns (Sources entries marked but not marked anywhere in the text,
    text marks naming a source whose Sources entry is unmarked or missing,
    text marks that name no source at all).
    """
    src_keys, src_lines = {}, []
    with open(os.path.join(ROOT, SOURCES), encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("- ") and MARK.search(line):
                m = re.match(r"- ([^,(]+?),.*?\((\d{4})\)", line)
                if m:
                    src_keys[m.group(1).split()[-1]] = m.group(2)
                    src_lines.append(line)
    text_names, no_source, windows = set(), [], []
    for f, n, ctx in hits:
        if kind(f) == "sources":
            continue
        i = ctx.find("*verify*")
        windows.append(ctx)
        found = keys(ctx[max(0, i - 90):i + 60])
        if not found:
            no_source.append((f, n))
        text_names |= {a for a, y in found}
    joined_text, joined_src = " ".join(windows), " ".join(src_lines)
    only_src = sorted(k for k in src_keys if k not in joined_text)
    only_text = sorted(a for a in text_names if a not in joined_src)
    return only_src, only_text, no_source


def main():
    hits = scan()
    by_kind = {}
    for f, n, ctx in hits:
        by_kind[kind(f)] = by_kind.get(kind(f), 0) + 1
    summary = ", ".join(f"{k} {by_kind.get(k, 0)}" for k in ("text", "sources", "toys"))
    if "--count" in sys.argv:
        print(f"{len(hits)} ({summary})")
        return 1 if hits else 0
    by_file = {}
    for f, n, ctx in hits:
        by_file.setdefault(f, []).append((n, ctx))
    for f, items in by_file.items():
        print(f"{f}: {len(items)}")
        for n, ctx in items:
            print(f"  line {n}: ...{ctx[max(0, ctx.find('*verify*') - 100):ctx.find('*verify*') + 8]}")
    if "--reconcile" in sys.argv:
        only_src, only_text, no_source = reconcile(hits)
        print("\nMarked in Sources but not in the text:", ", ".join(only_src) or "none")
        print("Named next to a text mark but not marked in Sources:", ", ".join(only_text) or "none")
        print("Text marks that name no source:", ", ".join(f"{f}:{n}" for f, n in no_source) or "none")
    print(f"\n{len(hits)} verify markers remain ({summary})" if hits else "No verify markers remain: gate passes.")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
