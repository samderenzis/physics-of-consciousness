"""Level 2 - is thought slow because the brain has to agree? 105 people.
Status: [Proposed here].

The theory says speed is what one agreed thought holds divided by how long the whole brain takes to
agree. If so, people whose brains settle slowly should be slower at timed tests, in step. Settling
times were worked out beforehand from public recordings of people at rest; the mark was fixed first.
"""
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ROOT, np, plt, quick_flag, rng, toy_title  # noqa: E402
from _weird import ORANGE, SOFT, faint_grid, finish  # noqa: E402


def ranks(v):
    out = np.empty(len(v))
    out[np.argsort(v, kind="stable")] = np.arange(len(v))
    return out


def link(a, b):
    return float(np.corrcoef(a, b)[0, 1])


def main(quick=False):
    print(toy_title(__file__))
    with open(os.path.join(ROOT, "data", "section91_first_tests", "settling_and_speed.tsv"), encoding="utf-8") as f:
        d = np.array([[float(v) for v in r.values()] for r in csv.DictReader(f, delimiter="\t")])
    age, female, tau, slow = d.T
    x = np.c_[np.ones(len(d)), age, age ** 2, female]

    def without_age(v):
        return ranks(v) - x @ np.linalg.lstsq(x, ranks(v), rcond=None)[0]
    a, b = without_age(tau), without_age(slow)
    r, tries = rng(0), 1000 if quick else 10000
    got = link(a, b)
    p = np.mean([link(a, r.permutation(b)) >= got for _ in range(tries)])
    half = 1.96 / np.sqrt(len(d) - 6)
    lo, hi = np.tanh(np.arctanh(got) - half), np.tanh(np.arctanh(got) + half)
    print(f"  {len(d)} people aged {age.min():.0f} to {age.max():.0f}; settling time {np.median(tau):.3f} s in the middle, {np.percentile(tau, 5):.3f} to {np.percentile(tau, 95):.3f} for nine in ten")
    print(f"  slow settling with slow answers, age and sex taken out: {got:+.2f} (from {lo:+.2f} to {hi:+.2f}), p = {p:.2f}")
    print(f"  mark fixed first: win at 0.20 with p under 0.05, loss at zero or less. Result: {'win' if got >= 0.2 and p < 0.05 else 'loss' if got <= 0 else 'undecided'}")
    print(f"  slowness goes with age far more plainly: {link(ranks(age), ranks(slow)):+.2f}")
    need = int(np.ceil((2.487 / np.arctanh(got)) ** 2 + 3))
    print(f"  If the true link is this small, {need} people would be needed to be sure of it.")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(10.5, 6.5))
    s = ax.scatter(1000 * tau, slow, c=age, cmap="Blues", s=70, edgecolor=SOFT, lw=0.6, vmin=0, vmax=75)
    ax.set_xscale("log")
    ax.set_xticks([30, 50, 100, 200, 400], ["30", "50", "100", "200", "400"])
    ax.minorticks_off()
    k = np.polyfit(np.log(tau), slow, 1)
    t = np.geomspace(tau.min(), tau.max(), 50)
    ax.plot(1000 * t, np.polyval(k, np.log(t)), color=ORANGE, lw=3)
    fig.colorbar(s, ax=ax, label="age", shrink=0.8)
    ax.set(xlabel="how long the brain takes to settle, thousandths of a second", ylabel="how slow at seven timed tests")
    faint_grid(ax)
    finish(fig, __file__, "Slow-settling brains are barely slower. The strict rule wants them slower in step", 62)


if __name__ == "__main__":
    main(quick=quick_flag())
