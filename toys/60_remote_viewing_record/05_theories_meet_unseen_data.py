"""Level 5 - four theories built on the first half of a real record, tested on the half set aside.
Status: [Proposed here].

The record is one person's 5,671 separate two-picture tries (Kolodziejzyk 2012;
data/section60_tries.txt).
Every number in FROZEN was fixed on tries 1 to 2,661 and written down before the
rest were opened. The bars show how much better or worse than pure luck each
theory predicts each half, as a log likelihood: above zero beats luck.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import datetime as dt  # noqa: E402
import re  # noqa: E402

from _common import ROOT, np, plt, savefig, quick_flag, rng  # noqa: E402

FIRST = 2661
FROZEN = {"the same small lift\non every try": (0.04378,), "rare clear moments\nthe viewer can feel": (0.31916, 5.20591),
          "a memory of the future\nthat fades with the wait": (0.05793, 34.544), "a leak that\nslowly closes": (0.05837, 4423.26)}


def load():
    day = lambda s: dt.datetime.strptime(s, "%m/%d/%y")  # noqa: E731
    rows = []
    for ln in open(os.path.join(ROOT, "data", "section60_tries.txt"), encoding="utf-8"):
        if ln.strip() and ln[0] != "#":
            dates, s = ln.split()
            a, b = map(day, dates.split(">"))
            rows += [((b - a).days, float(c), r == "+") for c, r in re.findall(r"(\d*\.?\d+)([+-])", s)]
    wait, sure, right = map(np.array, zip(*rows))
    return wait, sure, right


def chances(wait, sure):
    i = np.arange(len(wait))
    (e,), (a, k), (A, tau), (L, T) = FROZEN.values()
    return dict(zip(FROZEN, (np.full(len(wait), 0.5 + e), 0.5 + 0.5 * np.clip(a * (sure / 3)**k, 0, 0.98),
                             0.5 + A * np.exp(-wait / tau), 0.5 + L * np.exp(-i / T))))


def main(quick=False):
    wait, sure, right = load()
    half = np.arange(len(right)) < FIRST
    print("THEORIES FROM REAL DATA, TESTED ON UNSEEN DATA")
    for name, m in (("first part", half), ("set aside", ~half)):
        n, h, s = m.sum(), right[m].sum(), sure[m] > 2.5
        z = (h - n / 2) / np.sqrt(n / 4)
        print(f"  {name:10s} {h:,} right of {n:,} = {h / n:.2%}, z {z:+.2f};  very sure: {right[m][s].sum()} of {s.sum()} = {right[m][s].mean():.1%}")
    gain = {}
    for name, p in chances(wait, sure).items():
        ll = np.log(np.where(right, p, 1 - p) / 0.5)
        gain[name] = (ll[half].sum(), ll[~half].sum())
        print(f"  {name.replace(chr(10), ' '):48s} gain over luck: first part {gain[name][0]:+6.2f}, set aside {gain[name][1]:+6.2f}")
    g, runs, n2 = rng(5), 2000 if quick else 100000, int((~half).sum())
    even = g.binomial(n2, 0.5 + FROZEN["the same small lift\non every try"][0], runs)
    print(f"  if the first-half lift were real, the second half would do this badly in {np.mean(even <= right[~half].sum()):.4f} of {runs:,} repeats")
    fig, (a, b) = plt.subplots(1, 2, figsize=(14, 5.8), gridspec_kw={"width_ratios": [1, 1.25]})
    n = np.arange(1, len(right) + 1)
    run = 100 * np.cumsum(right) / n
    a.fill_between(n[99:], 50 - 98 / np.sqrt(n[99:]), 50 + 98 / np.sqrt(n[99:]), color="0.9")
    a.plot(n[99:], run[99:], color="#257de0", lw=1.8)
    a.axvline(FIRST, color="0.4", ls=":", lw=1)
    a.text(FIRST - 60, 60.4, "theories built here", ha="right", fontsize=10.5, color="0.3")
    a.text(FIRST + 60, 60.4, "tested here", fontsize=10.5, color="0.3")
    a.text(5600, 48.0, "range luck allows", ha="right", fontsize=10.5, color="0.45")
    a.set(xlabel="tries so far", ylabel="right so far (%)", ylim=(45, 61.5))
    y = np.arange(len(gain))[::-1]
    v = np.array(list(gain.values()))
    b.barh(y + 0.19, v[:, 0], 0.36, color="0.72", label="on the half it was built from")
    b.barh(y - 0.19, v[:, 1], 0.36, color="#257de0", label="on the half set aside")
    for yy, (u, w) in zip(y, v):
        b.text(u + 0.4, yy + 0.19, f"{u:+.1f}", va="center", fontsize=10.5, color="0.35")
        b.text(max(w, 0) + 0.4, yy - 0.19, f"{w:+.1f}", va="center", fontsize=10.5, color="#257de0")
    b.axvline(0, color="0.3", lw=1)
    b.set_yticks(y, list(gain), fontsize=11)
    b.set(xlabel="better than luck (right of the line) or worse (left)", xlim=(-9, 23))
    b.legend(frameon=False, loc="lower right", fontsize=10.5)
    for x in (a, b):
        x.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)
    return gain


if __name__ == "__main__":
    main(quick=quick_flag())
