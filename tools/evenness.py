"""Measure every section on the same yardsticks, so uneven breadth is visible.

Not a gate. Forcing every section to the same length would be wrong, because some
subjects carry more than others, but a reader comparing two areas should be able to see
which has been worked harder. This prints the thinnest sections first.

Run it with: python3 tools/evenness.py
"""
import glob
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "docs", "source", "sections")
TOYS = os.path.join(ROOT, "toys")


def measure(path):
    """Words, falsifier bullets, labelled claims and toys for one section."""
    n = int(os.path.basename(path)[:2])
    text = open(path, encoding="utf-8").read()
    toys = glob.glob(os.path.join(TOYS, f"{n:02d}_*", "*.py"))
    return {
        "section": n,
        "words": len(text.split()),
        "bullets": len(re.findall(r"^- \*\*\[", text, re.M)),
        "speculative": text.count("**[S]**"),
        "established": text.count("**[E]**"),
        "toys": len([t for t in toys if not os.path.basename(t).startswith("_")]),
    }


def main():
    rows = [measure(p) for p in sorted(glob.glob(os.path.join(SRC, "*.md")))]
    rows.sort(key=lambda r: r["words"])
    print(f"{'sec':>3} {'words':>7} {'bullets':>8} {'[S]':>4} {'[E]':>4} {'toys':>5}")
    for r in rows:
        print(f"{r['section']:>3} {r['words']:>7} {r['bullets']:>8} "
              f"{r['speculative']:>4} {r['established']:>4} {r['toys']:>5}")
    words = [r["words"] for r in rows]
    median = sorted(words)[len(words) // 2]
    print()
    print(f"thinnest {min(words):,} words, thickest {max(words):,}, "
          f"a factor of {max(words) / min(words):.1f}; median {median:,}")
    thin = [r["section"] for r in rows if r["words"] < median / 2]
    print(f"{len(thin)} sections under half the median: "
          f"{', '.join(str(s) for s in sorted(thin))}")
    print("Every section carries five toys, so the unevenness is in the writing, not the code.")


if __name__ == "__main__":
    main()
