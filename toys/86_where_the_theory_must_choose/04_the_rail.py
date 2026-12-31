"""Level 4 - A base that shapes and never pushes: looking for the one thing that is the same in everyone.

Status: [Proposed here] Made-up people. Nobody has measured six felt qualities this well.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import AQUA, BLUE, GREEN, ORANGE, RED, faint_grid, finish  # noqa: E402


def people(r, n, rail, error):
    x = 1 + .20 * r.normal(size=(n, 6))                    # six felt qualities, each differing by 20 % between people
    if rail is not None:
        x -= np.outer((x - 1) @ rail, rail)                # the rail: one mixture is the same in everybody
    return x + error * r.normal(size=x.shape)


def stiffness(x):
    v = np.linalg.eigvalsh(np.cov(x.T))
    return v[0] / v[1]                                     # stiffest mixture against the next stiffest


def main(quick=False):
    r = rng(8104)
    reps = 60 if quick else 400
    ns, errs = [20, 40, 60, 100, 200], [.02, .05, .10, .15]
    seen = {}
    for e in errs:
        for n in ns:
            bar = np.quantile([stiffness(people(r, n, None, e)) for _ in range(reps)], .05)
            hit = 0
            for _ in range(reps):
                w = r.normal(size=6)
                hit += stiffness(people(r, n, w / np.linalg.norm(w), e)) < bar
            seen[e, n] = hit / reps
        print(f"measuring error {100*e:.0f} %: found in " + ", ".join(f"{100*seen[e, n]:.0f} % of tries with {n} people" for n in ns))
    fig, (a, b) = plt.subplots(1, 2, figsize=(11.5, 5.2))
    w = np.array([.8, .6, 0, 0, 0, 0])
    x = people(r, 150, w, .02)
    a.scatter(x[:, 0], x[:, 1], s=26, color=BLUE, alpha=.7)
    a.set_xlabel("one felt quality")
    a.set_ylabel("another")
    a.set_title("Each dot is a person. They differ,\nbut only along one line")
    a.set_aspect("equal")
    for c, e in zip((GREEN, AQUA, ORANGE, RED), errs):
        b.plot(ns, [100 * seen[e, n] for n in ns], "-o", color=c)
    b.text(66, 72, "15 % error", color=RED)
    b.text(27, 52, "10 %", color=ORANGE)
    b.text(30, 101, "2 and 5 %", color=GREEN, va="bottom", fontsize=12)
    b.set_xlim(10, 210)
    b.set_xticks(ns)
    b.set_ylim(0, 112)
    b.set_xlabel("people measured")
    b.set_ylabel("rail found, % of tries")
    faint_grid(b)
    finish(fig, __file__, "A silent rail could be found: something felt that differs less between people than their brains do.", 64)


if __name__ == "__main__":
    main(quick=quick_flag())
