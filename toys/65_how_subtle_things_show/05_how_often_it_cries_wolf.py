"""Level 1 - how often each sign cries wolf.
Status: [Proposed here] for the calibration; every sign tested is [Established] physics.

A sign is only worth reading if it stays quiet when there is nothing to find. Each test in the
checklist is run here on systems that really have the thing, and on systems that have nothing
but a drifting parameter, a changing noise colour or a mixture of ordinary timescales. The
threshold is set to catch 80 % of the real cases, and the number reported is how often the
same threshold fires on the nulls.

The pass mark, fixed before the runs: a sign counts as reliable if it false-alarms on fewer
than 20 % of the nulls at the threshold that catches 80 % of the true cases.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from _common import np, plt, savefig, quick_flag, rng, toy_title  # noqa: E402

HIT_TARGET = 0.80
FALSE_ALARM_LIMIT = 0.20
# Burthe and others, 55 taxa and 126 data sets, as reported in the 2026 review of tipping
# points (arXiv:2511.01168): share of true positives and of false positives in the field.
FIELD = {"variance": (0.09, 0.53), "autocorrelation": (0.13, 0.47)}


def ar1_series(n, phi, noise, generator):
    """One AR(1) path with a given coefficient and noise level, both allowed to vary in time."""
    phi = np.broadcast_to(np.asarray(phi, dtype=float), (n,))
    noise = np.broadcast_to(np.asarray(noise, dtype=float), (n,))
    x = np.zeros(n)
    e = generator.normal(size=n)
    for t in range(1, n):
        x[t] = phi[t] * x[t - 1] + noise[t] * e[t]
    return x


def slowing_stat(x, halves=2):
    """Change in lag-1 autocorrelation between the first and last part of a series."""
    parts = np.array_split(x, halves * 2)
    def ac1(z):
        z = z - z.mean()
        return float((z[1:] * z[:-1]).sum() / max((z * z).sum(), 1e-12))
    return ac1(parts[-1]) - ac1(parts[0])


def variance_stat(x, halves=2):
    """Ratio of the variance in the last part to the first."""
    parts = np.array_split(x, halves * 2)
    return float(np.var(parts[-1]) / max(np.var(parts[0]), 1e-12))


def avalanches(x, threshold):
    """Sizes of the runs where a series stays above a threshold."""
    above = x > threshold
    sizes, run = [], 0
    for a in above:
        if a:
            run += 1
        elif run:
            sizes.append(run)
            run = 0
    if run:
        sizes.append(run)
    return np.array(sizes)


def power_law_r2(sizes):
    """How straight the sizes look on a log-log plot of their tail, the usual eyeball test."""
    if sizes.size < 30:
        return 0.0
    vals, counts = np.unique(sizes, return_counts=True)
    keep = counts > 0
    lx, ly = np.log(vals[keep]), np.log(counts[keep])
    if lx.size < 4:
        return 0.0
    coef = np.polyfit(lx, ly, 1)
    resid = ly - np.polyval(coef, lx)
    return float(1.0 - resid.var() / max(ly.var(), 1e-12))


def branching_series(n, ratio, generator):
    """A cascade whose events multiply by `ratio` on average: a power law exactly at 1."""
    out = np.zeros(n)
    active = 1.0
    for t in range(n):
        active = generator.poisson(max(active * ratio, 0.0)) if active > 0 else 0.0
        if active == 0 and generator.random() < 0.05:
            active = 1.0
        out[t] = active
    return out


def mixture_series(n, generator):
    """Three ordinary timescales added together. No criticality anywhere in it."""
    parts = [ar1_series(n, phi, 1.0, generator) for phi in (0.3, 0.8, 0.97)]
    return sum(parts)


def rate_at(stats_true, stats_null, target):
    """Threshold catching `target` of the true cases, and the share of nulls it also catches."""
    thr = float(np.quantile(stats_true, 1.0 - target))
    return thr, float(np.mean(np.asarray(stats_null) >= thr))


def main(quick=False):
    runs = 60 if quick else 300
    n = 1200 if quick else 3000
    generator = rng(5)
    print(toy_title(__file__))
    print(f"  {runs} runs of each kind, {n} steps each")

    ramp = np.linspace(0.5, 0.985, n)
    true_slow = [slowing_stat(ar1_series(n, ramp, 1.0, generator)) for _ in range(runs)]
    nulls = {
        "a drifting mean, nothing else": [
            slowing_stat(ar1_series(n, 0.8, 1.0, generator) + np.linspace(0, 5, n))
            for _ in range(runs)],
        "noise that grows, no edge": [
            slowing_stat(ar1_series(n, 0.8, np.linspace(0.5, 3.0, n), generator))
            for _ in range(runs)],
        "a slower rhythm takes over": [
            slowing_stat(ar1_series(n, 0.8, 1.0, generator) * np.linspace(1, 0.2, n)
                         + ar1_series(n, 0.99, 1.0, generator) * np.linspace(0.2, 1, n))
            for _ in range(runs)],
    }
    results = {}
    print("  SIGN 1, slowing down (lag-1 autocorrelation rises)")
    for name, st_null in nulls.items():
        thr, fa = rate_at(true_slow, st_null, HIT_TARGET)
        results[f"slowing / {name}"] = fa
        print(f"    threshold {thr:+.3f} catches 80 % of real edges; it also fires on "
              f"{fa * 100:4.0f} % of '{name}'")

    print("  SIGN 2, variance rises")
    true_var = [variance_stat(ar1_series(n, ramp, 1.0, generator)) for _ in range(runs)]
    var_nulls = {
        "noise that grows, no edge": [
            variance_stat(ar1_series(n, 0.8, np.linspace(0.5, 3.0, n), generator))
            for _ in range(runs)],
        "a drifting mean, nothing else": [
            variance_stat(ar1_series(n, 0.8, 1.0, generator) + np.linspace(0, 5, n))
            for _ in range(runs)],
    }
    for name, st_null in var_nulls.items():
        thr, fa = rate_at(true_var, st_null, HIT_TARGET)
        results[f"variance / {name}"] = fa
        print(f"    threshold {thr:.2f} times catches 80 % of real edges; it also fires on "
              f"{fa * 100:4.0f} % of '{name}'")

    print("  SIGN 3, a power law in the sizes of events")
    reps = max(runs // 6, 10)
    true_pl = [power_law_r2(avalanches(branching_series(n, 1.0, generator), 0.5))
               for _ in range(reps)]
    null_pl = [power_law_r2(avalanches(mixture_series(n, generator), 1.5))
               for _ in range(reps)]
    sub_pl = [power_law_r2(avalanches(branching_series(n, 0.8, generator), 0.5))
              for _ in range(reps)]
    thr, fa = rate_at(true_pl, null_pl, HIT_TARGET)
    results["power law / three ordinary timescales"] = fa
    _thr2, fa2 = rate_at(true_pl, sub_pl, HIT_TARGET)
    results["power law / a cascade that dies out"] = fa2
    print(f"    straightness of {thr:.3f} catches 80 % of truly critical cascades; it also "
          f"fires on {fa * 100:.0f} % of three ordinary timescales added together, and on "
          f"{fa2 * 100:.0f} % of cascades that are plainly dying out")

    print("  SIGN 4, the index keeps growing as parts are added")
    def growth(coupled):
        sizes = np.array([4, 8, 16, 32, 64])
        vals = []
        for s in sizes:
            field = generator.normal(size=(s, 400))
            if coupled:
                field = np.cumsum(field, axis=0) / np.sqrt(np.arange(1, s + 1))[:, None]
            vals.append(float(np.mean(np.abs(np.corrcoef(field)[np.triu_indices(s, 1)]))) * s)
        return float((vals[-1] - vals[-2]) / max(vals[-1], 1e-12))
    true_growth = [growth(True) for _ in range(reps)]
    null_growth = [growth(False) for _ in range(reps)]
    thr, fa = rate_at(true_growth, null_growth, HIT_TARGET)
    results["still growing / parts that are not linked at all"] = fa
    print(f"    a last step of {thr:.3f} catches 80 % of genuinely linked systems; it also "
          f"fires on {fa * 100:.0f} % of systems whose parts are not linked at all, because the "
          "index itself grows with the number of parts")

    print("  measured in the field, for comparison (Burthe and others, 126 ecological records)")
    for name, (tp, fp) in FIELD.items():
        print(f"    {name}: true positives {tp * 100:.0f} %, false positives {fp * 100:.0f} %")

    weak = {k: v for k, v in results.items() if v >= FALSE_ALARM_LIMIT}
    print(f"  signs that miss the {FALSE_ALARM_LIMIT * 100:.0f} % mark: {len(weak)} of "
          f"{len(results)}")
    for k, v in sorted(weak.items(), key=lambda kv: -kv[1]):
        print(f"    {k}: {v * 100:.0f} %")

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(12.5, 5.4))
    keys = list(results)
    vals = [results[k] * 100 for k in keys]
    cols = ["#c62828" if v >= FALSE_ALARM_LIMIT * 100 else "#2e7d32" for v in vals]
    ax.barh(np.arange(len(keys)), vals, color=cols)
    ax.axvline(FALSE_ALARM_LIMIT * 100, color="k", ls="--", lw=1, label="pass mark")
    ax.set_yticks(np.arange(len(keys)))
    ax.set_yticklabels(keys, fontsize=7)
    ax.set_xlabel("% of null systems the sign fires on, at 80 % hits")
    ax.set_title("How often each sign cries wolf", fontsize=10)
    ax.legend(fontsize=8)
    ax.grid(axis="x", alpha=0.3)

    ax2.hist(true_slow, bins=25, alpha=0.65, color="#2e7d32", label="really approaching an edge")
    ax2.hist(nulls["a slower rhythm takes over"], bins=25, alpha=0.65, color="#c62828",
             label="a slower rhythm takes over")
    ax2.set_xlabel("rise in lag-1 autocorrelation")
    ax2.set_ylabel("runs")
    ax2.set_title("This false alarm stays away from the real thing", fontsize=10)
    ax2.legend(fontsize=8)
    savefig(fig, __file__)
    return {"false_alarms": results, "weak": sorted(weak)}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  {len(result['weak'])} of {len(result['false_alarms'])} tests miss the mark: "
          f"{', '.join(result['weak'])}")
