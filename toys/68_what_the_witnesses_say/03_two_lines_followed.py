"""Level 2 - Two lines followed past the last account: the light, and visits from the dead.

Status: [Speculative]
The first fits a line (on the log-odds scale) to how often people tell of the light, using every step of
closeness to death except the last, checks it on the last step, then follows it one step further, where
nobody has come back to tell. The second uses the share of visits that came within an hour and a day of
the death to guess the share within a year. A third line, from the bereaved asked over a year, is tested on
other studies and fails.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _account_tools import BLUE, INK, MUTED, NEAR_DEATH, ORANGE, accounts, clean, fit_logit, wilson  # noqa: E402

STEPS = ("no danger", "felt danger", "ill or hurt", "unconscious\nor critical", "heart stopped,\ndeclared dead", "beyond:\nno accounts")
CASES = 337
HOUR, DAY, YEAR = 1.0, 24.0, 8766.0
SEEN = ((HOUR, 0.07), (DAY, 0.14), (YEAR, 0.51))
GRIMBY = ((1, 82), (3, 71), (12, 52))                                 # months after the death, percent with contact
OTHERS = (("Parkes", 1, 73), ("Lindstrom", 1.2, 74), ("Kamp", 8, 41.9), ("Parkes", 12, 55), ("Lindstrom", 12, 67))


def points(rows, feature):
    """Closeness (0 to 4) and yes or no for each person whose closeness is known."""
    use = [r for r in rows if r["near"] != ""]
    return np.array([int(r["near"]) for r in use]), np.array([r[feature + "_T"] == "y" for r in use])


def line(fit, x):
    """The fitted share and its 95 % range at closeness x."""
    a, b, cov = fit
    v = np.column_stack([np.ones_like(x), x])
    mid, sd = a + b * x, np.sqrt(np.einsum("ij,jk,ik->i", v, cov, v))
    return tuple(1 / (1 + np.exp(-(mid + s * sd))) for s in (0, -1.96, 1.96))


def light(quick, ax):
    """The light against closeness to death, checked on the last step and followed past it."""
    everyone = accounts(NEAR_DEATH + ("OBE",))
    x, y = points(everyone, "light")
    for n in range(5):
        print(f"  step {n}: {y[x == n].sum()} of {(x == n).sum()} = {100 * y[x == n].mean():.0f} %")
    early = fit_logit(x[x < 4], y[x < 4])
    mid, lo, hi = line(early, np.array([4.0]))
    print(f"  line from steps 0 to 3 expects {100 * mid[0]:.0f} % at step 4 (range {100 * lo[0]:.0f} to"
          f" {100 * hi[0]:.0f}); seen {100 * y[x == 4].mean():.0f} %")
    full = fit_logit(x, y)
    mid, lo, hi = line(full, np.array([5.0]))
    print(f"  one step past the last account: {100 * mid[0]:.0f} % (range {100 * lo[0]:.0f} to {100 * hi[0]:.0f})")
    xn, yn = points(accounts(NEAR_DEATH), "light")
    a, b, cov = fit_logit(xn, yn)
    print(f"  near-death collection alone: slope {b:.2f} a step, range {b - 1.96 * cov[1, 1] ** .5:.2f}"
          f" to {b + 1.96 * cov[1, 1] ** .5:.2f} (start {a:.2f})")
    xt, yt = points(accounts(NEAR_DEATH), "border")
    a, b, cov = fit_logit(xt, yt)
    print(f"  the border, same people: slope {b:.2f} a step, range {b - 1.96 * cov[1, 1] ** .5:.2f}"
          f" to {b + 1.96 * cov[1, 1] ** .5:.2f} (start {a:.2f})")
    if quick:
        return
    g = np.linspace(0, 5, 200)
    mid, lo, hi = line(full, g)
    ax.fill_between(g, 100 * lo, 100 * hi, color=BLUE, alpha=0.14, lw=0)
    ax.plot(g[g <= 4], 100 * mid[g <= 4], color=BLUE, lw=2)
    ax.plot(g[g >= 4], 100 * mid[g >= 4], color=BLUE, lw=2, ls="--")
    for n in range(5):
        k, m = y[x == n].sum(), (x == n).sum()
        w = wilson(k, m)
        ax.plot([n, n], [100 * w[0], 100 * w[1]], color=MUTED, lw=1.5)
        ax.plot(n, 100 * k / m, "o", ms=10, color=ORANGE)
        ax.text(n + 0.09, 100 * k / m + (4 if k == 0 else -6), f"{k} of {m}", fontsize=9, color=INK)
    ax.axvspan(4.5, 5.4, color="#f2f2f2", lw=0, zorder=0)
    ax.set_xticks(range(6), STEPS, fontsize=8.5)
    ax.set_xlim(-0.3, 5.4)
    ax.set_ylim(0, 102)
    clean(ax, "how close to death, by the person's own account", "percent who tell of a light",
          "Dots: people. Line: fitted. Dashed: followed past the last account")


def power(p1, p2):
    """Constant and exponent of share = c * hours**k through two points."""
    k = np.log(p2[1] / p1[1]) / np.log(p2[0] / p1[0])
    return p1[1] / p1[0] ** k, k


def visits(quick, ax):
    """How visits from the dead thin out with time."""
    c, k = power(*SEEN[:2])
    print(f"  through the first hour and the first day: share = {c:.2f} x hours^{k:.3f}")
    print(f"  expects {100 * c * YEAR ** k:.0f} % within a year; collected {100 * SEEN[2][1]:.0f} %")
    draw = np.random.default_rng(7)
    first = draw.binomial(CASES, 0.07, 4000)
    day = first + draw.binomial(CASES - first, (0.14 - 0.07) / (1 - 0.07))
    fits = [power((HOUR, a / CASES), (DAY, b / CASES)) for a, b in zip(first, day)]
    guess = np.clip([a * YEAR ** b for a, b in fits], 0, 1)
    lo, hi = np.percentile(guess, [2.5, 97.5])
    print(f"  range from {CASES} cases: {100 * lo:.0f} to {100 * hi:.0f} %")
    end = (1 / c) ** (1 / k) / YEAR
    print(f"  followed on, the line reaches every case after {end:.0f} years")
    rate = lambda t: c * k * t ** (k - 1)  # noqa: E731
    print(f"  cases per hour: the first day's end has {rate(DAY) / rate(YEAR):.0f} times the pace of the year's end")
    m, s = np.log([g[0] for g in GRIMBY]), np.array([g[1] for g in GRIMBY])
    slope, start = np.polyfit(m, s, 1)
    print(f"  bereaved asked: {start:.0f} % minus {-slope:.1f} for each e-fold of months")
    for name, month, pct in OTHERS:
        print(f"    {name:10s} month {month:4.1f}: line says {start + slope * np.log(month):.0f} %, found {pct:.0f} %")
    miss = np.mean([abs(start + slope * np.log(mo) - p) for _, mo, p in OTHERS])
    print(f"  average miss {miss:.0f} points: not followed further")
    if quick:
        return
    t = np.logspace(0, np.log10(end * YEAR), 200)
    band = np.array([np.clip(a * t ** b, 0, 1) for a, b in fits[:1500]])
    ax.fill_between(t, *(100 * np.percentile(band, [2.5, 97.5], axis=0)), color=BLUE, alpha=0.14, lw=0)
    ax.plot(t[t < YEAR], 100 * c * t[t < YEAR] ** k, color=BLUE, lw=2)
    ax.plot(t[t >= YEAR], 100 * c * t[t >= YEAR] ** k, color=BLUE, lw=2, ls="--")
    for (h, p), word, col in zip(SEEN, ("used: first hour", "used: first day", "test: first year"), (MUTED, MUTED, ORANGE)):
        ax.plot(h, 100 * p, "o", ms=10, color=col)
        ax.annotate(f"{word}, {100 * p:.0f} %", (h, 100 * p), xytext=(8, -14), textcoords="offset points", fontsize=9, color=INK)
    ax.set_xscale("log")
    ax.set_xticks([1, 24, 720, YEAR, 10 * YEAR], ["1 hour", "1 day", "1 month", "1 year", "10 years"])
    ax.minorticks_off()
    ax.set_ylim(0, 102)
    clean(ax, "time since the person died", "percent of collected cases so far", "A line from the first day lands on the first year")


def main(quick=False):
    print(toy_title(__file__), "\n")
    fig = None if quick else plt.figure(figsize=(8.6, 10))
    g = None if quick else fig.add_gridspec(2, 1)
    light(quick, None if quick else fig.add_subplot(g[0]))
    visits(quick, None if quick else fig.add_subplot(g[1]))
    if quick:
        return
    fig.suptitle("Dots are counts, lines are fits, dashes go past the last account", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
