"""Level 2 - felt time as the ageing of a glass: life counted in firsts.
Status: [Proposed here] (labels as in the README's label table).

In a glass that has been left alone, real rearrangements behave like records: the n-th try is a new
record with chance 1/n, so their number grows as the logarithm of age (established for records, a
working picture for glasses). If felt time counts such firsts, a span D at age A holds ln(A/(A-D)) of
them, close to D/A, and the effect of age on felt speed must grow in step with the span asked about.
The survey numbers are group means from Gagnon-Harvey and others (2021), 894 people aged 15 and up.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, GREEN, INK, MUTED, ORANGE, clean  # noqa: E402

AGE = np.array([15.42, 23.16, 40.11, 68.98])  # mean age of each group
N = np.array([146, 370, 233, 145])
SPANS = np.array([1 / 365, 7 / 365, 1 / 12, 1, 3, 5, 10])
NAMES = ["yesterday", "week", "month", "1 year", "3 years", "5 years", "10 years"]
MEAN = np.array([[4.78, 5.18, 5.39, 5.77], [5.32, 5.88, 5.82, 6.19], [5.47, 6.24, 6.08, 6.25], [5.79, 6.11, 6.00, 6.15],
                 [5.29, 5.85, 5.87, 6.17], [5.23, 5.81, 5.99, 6.31], [4.03, 4.43, 5.39, 5.97]])
SD = np.array([[1.89, 1.72, 1.68, 1.70], [1.79, 1.48, 1.59, 1.31], [1.80, 1.27, 1.45, 1.32], [1.50, 1.33, 1.53, 1.35],
               [1.59, 1.44, 1.49, 1.35], [1.53, 1.39, 1.44, 1.24], [1.77, 1.93, 1.66, 1.44]])


def firsts(age, span):
    """Expected new records in the last span years at a given age (records happen at rate 1/t)."""
    return np.log(age / (age - span))


def age_effect(keep):
    """Slope of each rating against minus 1/age, over the 10-year slope, with its error."""
    out = []
    for y, s in zip(MEAN[:, keep], SD[:, keep]):
        w, x = N[keep] / s**2, -1 / AGE[keep]
        d = x - (w * x).sum() / w.sum()
        out.append(((w * d * y).sum() / (w * d * d).sum(), 1 / np.sqrt((w * d * d).sum())))
    b, e = np.array(out).T
    return b / b[-1], np.hypot(e, b / b[-1] * e[-1]) / b[-1]


def main(quick=False):
    print(toy_title(__file__), "\n")
    lives, days = (300, 4000) if quick else (3000, 20000)
    r = rng(901).random((lives, days))
    best = np.maximum.accumulate(r, axis=1)
    new = np.concatenate([np.ones((lives, 1), bool), best[:, 1:] > best[:, :-1]], axis=1).cumsum(1).mean(0)
    print(f"  Random tries with no plan at all: {new[99]:.2f} firsts after 100 tries, {new[-1]:.2f} after {days}. Theory: {0.5772 + np.log(100):.2f} and {0.5772 + np.log(days):.2f}.")
    print("\n  Firsts held by the last ten years and the last year, at two ages:")
    for a in (20, 70):
        print(f"  age {a}: ten years {firsts(a, 10):.3f}, one year {firsts(a, 1):.4f}")
    print(f"  From 20 to 70 the last ten years lose {firsts(20, 10) - firsts(70, 10):.2f} firsts and the last year {firsts(20, 1) - firsts(70, 1):.3f}.")
    print(f"  Half of all the firsts between ages 3 and 80 are in by age {np.sqrt(3 * 80):.1f}.")
    al, ae = age_effect(slice(None))
    ad, de = age_effect(slice(1, None))
    w = N / SD[-1] ** 2
    full = []
    for keep in (slice(None), slice(1, None)):
        x, y = -1 / AGE[keep], [-firsts(AGE[keep], d) for d in (5, 10)]
        q = w[keep] * (x - (w[keep] * x).sum() / w[keep].sum())
        full.append((q * y[0]).sum() / (q * y[1]).sum())
    print(f"\n  With the full logarithm in place of span over age, five years should score {full[0]:.2f} (15 and up) and {full[1]:.2f} (18 and up).")
    print("\n  Effect of age on felt speed, as a share of its effect on the last ten years")
    print("  span        predicted   seen, 15 and up    seen, 18 and up")
    for k, name in enumerate(NAMES):
        print(f"  {name:10s} {SPANS[k] / 10:8.2f}   {al[k]:6.2f} +- {ae[k]:.2f}     {ad[k]:6.2f} +- {de[k]:.2f}")
    print()
    if quick:
        return
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.7), gridspec_kw={"width_ratios": [1, 1.25]})
    n = np.arange(1, days + 1)
    ax[0].semilogx(n, new, color=BLUE, lw=2.4)
    ax[0].semilogx(n, 0.5772 + np.log(n), color=INK, lw=1, ls=(0, (4, 3)))
    ax[0].text(3, 7.6, "blue: counted in random tries\ndashed: the logarithm", fontsize=9.5, color=INK, va="center")
    clean(ax[0], "tries so far (log scale)", "firsts so far", "Firsts come thick, then thin")
    x = np.arange(len(NAMES))
    ax[1].plot(x, SPANS / 10, color=INK, lw=1.6, ls=(0, (4, 3)), zorder=2)
    ax[1].errorbar(x - 0.09, al, ae, fmt="o", ms=8, color=BLUE, mec="white", capsize=0, lw=2, zorder=3)
    ax[1].errorbar(x + 0.09, ad, de, fmt="s", ms=7, color=ORANGE, mec="white", capsize=0, lw=2, zorder=3)
    ax[1].axhline(1, color=GREEN, lw=1.4)
    ax[1].text(-0.35, 1.03, "if every span shrank alike", fontsize=9.5, color=INK)
    ax[1].text(1.0, 0.78, "blue: age 15 and up\norange: age 18 and up\ndashed: predicted by the glass", fontsize=9.5, color=INK, va="center")
    ax[1].text(0.95, -0.17, "short spans: seen, not predicted", fontsize=9.5, color=MUTED, ha="center")
    ax[1].set_xticks(x)
    ax[1].set_xticklabels(NAMES, fontsize=9)
    ax[1].set_ylim(-0.25, 1.25)
    clean(ax[1], "span people were asked about", "effect of age on felt speed (10 years = 1)", "The survey follows the line for long spans")
    fig.suptitle("Time may speed up with age because life is counted in firsts", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
