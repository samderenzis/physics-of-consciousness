"""Shared piece of the surgery-recording toys: the tables worked out once from VitalDB.

VitalDB (Lee and others 2022, CC BY 4.0), read from PhysioNet v1.0.0, is 6,388 surgical cases
and about 100 GB, too large to keep here. data/section97_surgery/ holds the programs that read
it, the rules fixed beforehand, and the four tables they wrote: one row per patient, one row
per patient for the hysteresis, one row per patient for the measures binned around the
crossing, and a one-in-eight sample of the single windows.
"""
import os

from _common import np, ROOT

DIR = os.path.join(ROOT, "data", "section97_surgery")


def table(name):
    """One of the four tables, as a list of dicts with numbers where they parse."""
    path = os.path.join(DIR, name + ".tsv")
    lines = open(path, encoding="utf-8").read().splitlines()
    head = lines[0].split("\t")
    out = []
    for line in lines[1:]:
        row = {}
        for k, v in zip(head, line.split("\t")):
            try:
                row[k] = float(v) if v not in ("", "nan") else np.nan
            except ValueError:
                row[k] = np.nan
        out.append(row)
    return out


def column(rows, key):
    """One column of a table as an array, missing values kept as nan."""
    return np.array([r.get(key, np.nan) for r in rows], dtype=float)


def with_both(rows, a, b):
    """The rows where two columns are both present."""
    return [r for r in rows if np.isfinite(r.get(a, np.nan)) and np.isfinite(r.get(b, np.nan))]


def share_and_change(rows, before, after):
    """How often the measure rises, and the median change as a share of the first value."""
    a, b = column(rows, before), column(rows, after)
    return float((b > a).mean()), float(np.median((b - a) / np.abs(a)))


BINS = np.arange(-360, 361, 60.0)
BIN_MID = (BINS[:-1] + BINS[1:]) / 2


def aligned_median(rows, prefix, least=20):
    """Median over patients of one measure in each bin around the crossing, awake = 1."""
    med, lo, hi, n = [], [], [], []
    for i in range(len(BIN_MID)):
        x = column(rows, f"{prefix}_{i}")
        x = x[np.isfinite(x)]
        n.append(len(x))
        if len(x) < least:
            med.append(np.nan), lo.append(np.nan), hi.append(np.nan)
        else:
            med.append(float(np.median(x)))
            lo.append(float(np.percentile(x, 25)))
            hi.append(float(np.percentile(x, 75)))
    return np.array(med), np.array(lo), np.array(hi), np.array(n)
