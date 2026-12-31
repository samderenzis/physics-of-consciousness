"""Level 4 - the effect shrinks as the scoring leaves less to choose afterwards.
Status: [Contested].

Left: the Princeton programme's 653 trials (Dunne & Jahn 2003), five ways of
scoring in the order they were brought in, with 95 % ranges of 1.96 / sqrt(n).
Right: a check on Escola-Gascon et al. (2023). For fair random draws the spread
of scores out of 32 is fixed by arithmetic, sqrt(32 p (1 - p)), and both groups
reported far less than that. The cause is unknown.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

PEAR = [("scored after\nthe fact", 59, 0.754), ("first fixed\nyes/no list", 168, 0.354), ("later use of\nsame list", 109, 0.124),
        ("four-step\nanswers", 167, 0.134), ("ten-step\nanswers", 150, -0.009)]
GROUPS = [("non-believers", 347, 8.31, 1.768), ("believers", 287, 10.09, 1.889)]
TRIES = 32


def main(quick=False):
    n = np.array([p[1] for p in PEAR])
    es = np.array([p[2] for p in PEAR])
    se = 1 / np.sqrt(n)
    print(f"PRINCETON, {n.sum()} TRIALS")
    for (name, k, e), s in zip(PEAR, se):
        print(f"  {name.replace(chr(10), ' '):28s} n {k:3d}  effect {e:+.3f} +- {1.96 * s:.3f}  z {e / s:+.2f}")
    late = (es[2:] * n[2:]).sum() / n[2:].sum()
    print(f"  last three pooled: {late:+.3f}, z {late * np.sqrt(n[2:].sum()):+.2f}")
    print("SPREAD CHECK, 32 four-way choices per person")
    g, runs, low = rng(4), 500 if quick else 20000, []
    for name, k, mean, sd in GROUPS:
        fair = np.sqrt(TRIES * (mean / TRIES) * (1 - mean / TRIES))
        sims = np.array([g.binomial(TRIES, mean / TRIES, k).std(ddof=1) for _ in range(runs)])
        low.append((name, sd, fair, sims.min()))
        print(f"  {name:14s} average {mean} (luck 8), reported spread {sd}, fair draws need {fair:.2f}; lowest in {runs:,} pretend groups {sims.min():.2f}")
    fig, (a, b) = plt.subplots(1, 2, figsize=(13.5, 5.6), gridspec_kw={"width_ratios": [1.7, 1]})
    a.errorbar(range(5), es, 1.96 * se, fmt="o", ms=9, color="#257de0", capsize=4, lw=2)
    a.axhline(0, color="0.5", lw=1)
    a.set_xticks(range(5), [p[0] for p in PEAR], fontsize=10.5)
    a.set(ylabel="effect per trial", xlabel="scoring method, oldest to newest")
    a.set_title("Princeton: tighter scoring, smaller effect", loc="left", fontsize=12)
    for i, (name, sd, fair, _) in enumerate(low):
        b.plot([i, i], [sd, fair], color="0.8", lw=6, zorder=0)
        b.plot(i, fair, "o", ms=11, color="0.45")
        b.plot(i, sd, "o", ms=11, color="#c0392b")
        b.text(i + 0.09, fair, "what fair draws give", va="center", fontsize=10.5, color="0.35")
        b.text(i + 0.09, sd, "what was reported", va="center", fontsize=10.5, color="#c0392b")
    b.set_xticks([0, 1], [x[0] for x in low], fontsize=11)
    b.set(xlim=(-0.4, 1.95), ylim=(1.5, 2.9), ylabel="spread of scores between people")
    b.set_title("2023 study: scores too alike", loc="left", fontsize=12)
    for x in (a, b):
        x.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)
    return late


if __name__ == "__main__":
    main(quick=quick_flag())
