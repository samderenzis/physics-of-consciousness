"""Every figure a published page shows must exist, and every figure must be shown.

The author asked for the figure images to go into the repository so the pages have a visual
side, which makes a broken image a visible fault rather than a silent one: a reader
sees an empty box and cannot tell whether the picture is missing or the finding is.
So this gate fails on either half of the mismatch.

It checks three things.
  1. Every image a page references resolves to a file on disk.
  2. Every figure on disk is referenced by some page, so a renamed toy does not leave
     an orphan nobody can reach.
  3. The total size stays inside a stated budget, because a repository people clone
     should not carry hundreds of megabytes of plots.

It reports the total and the largest few either way, since those are the numbers a
later session needs when the budget is next in question.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = os.path.join(ROOT, "study")
FIGURES = os.path.join(ROOT, "figures")
BUDGET_MB = 60.0  # 40 until version 1.13.0, 45 until 1.14.0 (the pictures of every tunnel), 50 until 1.16.0 (three more tunnels, finer rings), 55 until 1.17.0 (four sections, twenty toys)
IMAGE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)|<img src=\"([^\"]+)\"")


def pages():
    """Every published page that could show a figure."""
    out = [os.path.join(ROOT, "README.md")]
    if os.path.isdir(PAGES):
        out += [os.path.join(PAGES, f) for f in sorted(os.listdir(PAGES))
                if f.endswith(".md")]
    return [p for p in out if os.path.exists(p)]


def referenced():
    """Every figure path a page shows, resolved against that page's directory."""
    seen = {}
    for page in pages():
        text = open(page, encoding="utf-8").read()
        for link in (a or b for a, b in IMAGE.findall(text)):
            if link.startswith("http"):
                continue
            full = os.path.normpath(os.path.join(os.path.dirname(page), link))
            seen.setdefault(full, []).append(os.path.basename(page))
    return seen


def on_disk():
    """Every figure file the build has written."""
    out = []
    for here, _dirs, files in os.walk(FIGURES):
        out += [os.path.join(here, f) for f in files if f.endswith((".png", ".gif"))]
    return sorted(out)


def total_mb(paths):
    return sum(os.path.getsize(p) for p in paths) / (1024.0 * 1024.0)


def main():
    shown = referenced()
    files = on_disk()
    missing = sorted(p for p in shown if not os.path.exists(p))
    orphans = sorted(set(files) - set(shown))
    size = total_mb(files)

    print(f"{len(shown)} figures shown across {len(pages())} pages,"
          f" {len(files)} on disk, {size:.1f} MB in all")
    if files:
        biggest = sorted(files, key=os.path.getsize, reverse=True)[:3]
        for f in biggest:
            print(f"    largest: {os.path.relpath(f, ROOT)}"
                  f" at {os.path.getsize(f) / 1024.0:.0f} KB")

    bad = False
    if missing:
        bad = True
        print(f"{len(missing)} figure(s) shown on a page but not on disk:")
        for p in missing[:10]:
            print(f"    {os.path.relpath(p, ROOT)}, shown by {', '.join(shown[p])}")
    if orphans:
        bad = True
        print(f"{len(orphans)} figure(s) on disk that no page shows:")
        for p in orphans[:10]:
            print(f"    {os.path.relpath(p, ROOT)}")
    if size > BUDGET_MB:
        bad = True
        print(f"the figures take {size:.1f} MB, over the {BUDGET_MB:.0f} MB budget")

    if bad:
        print("gate fails")
        return 1
    print("every figure a page shows exists, every figure is shown, and the total is"
          " inside budget: gate passes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
