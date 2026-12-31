"""Shared piece of section 65's toys: the table of measures worked out once from public recordings.

The recordings are OpenNeuro ds005620 (Bajwa and others, CC BY 4.0): twelve people awake, sedated
and more deeply sedated. They are too large to keep here. data/section65_measures/ holds the
script that read them, the marks fixed beforehand and what it wrote.
"""
import os

from _common import np, ROOT

LEVELS = ("awake", "sed", "sed2")


def measure(name, level):
    """One measure at one level: people down, sizes across (one column when the measure has no size)."""
    path = os.path.join(ROOT, "data", "section65_measures", "measures.tsv")
    rows = [r.split("\t") for r in open(path, encoding="utf-8").read().splitlines()[1:]]
    rows = [r for r in rows if r[0] == name and r[2] == level]
    people = sorted({r[1] for r in rows})
    sizes = sorted({int(r[3]) for r in rows})
    out = np.full((len(people), len(sizes)), np.nan)
    for r in rows:
        out[people.index(r[1]), sizes.index(int(r[3]))] = float(r[4])
    return np.array(sizes), out
