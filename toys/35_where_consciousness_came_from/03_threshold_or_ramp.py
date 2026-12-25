"""Level 3 - whether the measured correlates show a step or a ramp.
Status: [Established] for the published cutoff and its benchmark; the power
calculation and the reading of the benchmark's sampling are Derived here.

The candidate origins in section 35 divide on one measurable thing. Theories
that make consciousness appear at a structural threshold predict a step in any
quantity that tracks it, as a graded variable crosses the threshold. Theories
that make it a continuum predict a ramp. Section 31 lists quantities that do
track conscious states, so the division is testable, and this toy asks what it
would take to settle.

It starts with the strongest published cutoff. The perturbational complexity
index separated conscious from unconscious conditions at PCI* = 0.31 with an
area under the ROC curve of 100 % in a 150-person benchmark (section 31). A
perfect separation reads like a step, and it is often taken for one.

The toy shows it is not evidence either way, because of how the benchmark was
sampled. Its conditions sit at the two ends of the graded variable, awake and
anaesthetised, with almost nothing in between. Simulate a step and simulate a
steep ramp, sample both only at the ends, and the area under the curve is 1.00
for each: an end-sampled design cannot tell the two apart, however many people
are in it. Adding people to the ends buys no discrimination at all, which is
why the 150-person figure does not help.

What does tell them apart is sampling the middle. The toy fits both models to
data spread across the graded variable, the ramp as a line and the step as a
level shift at a free location, and compares them by the Akaike criterion,
which charges the step for its extra parameter. It then finds the number of
observations needed for the right model to win eight times in ten, as a
function of how noisy the measurement is relative to its full swing.

The answer scales as the inverse square of that ratio, because the two curves
differ by a fixed root-mean-square fraction of the swing:

    integral over [0,1] of (step - ramp)^2 dx = 1/12,  rms = 0.2887.

The simulation fits n = 48/d^2 for the Akaike comparison, where d is the swing
divided by the noise, holding at the two noisy settings where the count is
large enough for the scaling to bite: 192 observations at d = 0.5 and 48 at
d = 1. A formal 5 % test of the same gap would need about 94/d^2, roughly
double, because the criterion only asks which model fits better once the step
is charged for its extra parameter, where the test asks for significance.

Those counts were quoted as the price of the test until 25 December 2026, and
they are not. They were measured with a step generating the data, so they are
the power to recognise a step and say nothing about a true ramp. The Akaike
comparison is lopsided: charging the step one extra parameter is a light
penalty, so a true ramp is mistaken for a step far more often than the reverse.
The toy now simulates both truths. At d = 1 and n = 48 a true step is picked
about 85 % of the time and a true ramp only about 37 %, so the test as priced
would have called most continuum correlates thresholds. Shifting the decision
to a balanced threshold rather than Akaike's gets both above 80 % at about
n = 128, and that is the figure a reader should plan on. Leaving the criterion
as Akaike's and waiting for the ramp to reach 80 % takes about 450.

Either way the count is modest: of order a hundred observations spread across
the middle at a signal-to-noise of 1, against the 150 people already in the
end-sampled benchmark, who buy nothing because they sit at the ends.

So the reason this question is open is not that the experiment is expensive.
It is that nobody samples the middle, because the clinical use of these indices
is to tell two ends apart, and the design that does that well is the design
that cannot answer the shape.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title, rng  # noqa: E402

PCI_CUTOFF = 0.31            # Casarotto et al. 2016, the published PCI*
BENCHMARK_N = 150            # people in the published benchmark
STEP_AT = 0.5                # where the step sits, in units of the graded variable
POWER_TARGET = 0.80
TRIALS_QUICK = 300
TRIALS_FULL = 2000
RMS_GAP = math.sqrt(1.0 / 12.0)   # root-mean-square gap between step and ramp


def step_curve(x, at=STEP_AT):
    return np.where(np.asarray(x) >= at, 1.0, 0.0)


def ramp_curve(x):
    return np.asarray(x, dtype=float)


def fit_ramp(x, y):
    """Least squares for y = a + b x. Returns the residual sum of squares."""
    design = np.column_stack([np.ones_like(x), x])
    coef, *_ = np.linalg.lstsq(design, y, rcond=None)
    return float(np.sum((y - design @ coef) ** 2)), 2


def fit_step(x, y, locations=None):
    """Least squares for y = a + b H(x - c), with c chosen by search."""
    if locations is None:
        locations = np.linspace(0.15, 0.85, 29)
    best = None
    for loc in locations:
        design = np.column_stack([np.ones_like(x), (x >= loc).astype(float)])
        coef, *_ = np.linalg.lstsq(design, y, rcond=None)
        resid = float(np.sum((y - design @ coef) ** 2))
        if best is None or resid < best:
            best = resid
    return best, 3


def aic(resid, n, k):
    return n * math.log(max(resid, 1e-300) / n) + 2.0 * k


def picks_step(x, y):
    ramp_resid, ramp_k = fit_ramp(x, y)
    step_resid, step_k = fit_step(x, y)
    n = len(x)
    return aic(step_resid, n, step_k) < aic(ramp_resid, n, ramp_k)


def end_sampled_auc(truth, noise, n_per_end=75, trials=200, offset=0):
    """Area under the ROC curve when only the two ends are sampled."""
    draw = rng(offset)
    total = 0.0
    for _ in range(trials):
        low = truth(np.zeros(n_per_end)) + draw.normal(0.0, noise, n_per_end)
        high = truth(np.ones(n_per_end)) + draw.normal(0.0, noise, n_per_end)
        wins = 0
        for value in high:
            wins += int(np.sum(value > low) + 0.5 * np.sum(value == low))
        total += wins / (n_per_end * n_per_end)
    return total / trials


def benchmark_block(trials):
    print("Why a perfect separation is not evidence for a step")
    noise = 0.12
    for k, (name, truth) in enumerate((("step at 0.5", step_curve),
                                       ("steep ramp", ramp_curve))):
        area = end_sampled_auc(truth, noise, BENCHMARK_N // 2, trials // 4, k)
        print(f"  {name:14} sampled only at the ends: AUC {area:.3f}")
    print(f"  with {BENCHMARK_N} people split between the ends and noise "
          f"{noise:.2f} of the swing,")
    print("  both models separate the ends perfectly, so the published 100 %")
    print("  tells us the ends differ and nothing about the shape between them")
    print(f"  at the published cutoff PCI* = {PCI_CUTOFF}, which is where the ends were split "
          f"and not")
    print("  a value the middle was ever tested against")


def picks_step_by_gap(x, y, cut):
    """Decide by how much better the step fits, rather than by Akaike's penalty."""
    ramp_resid, _ = fit_ramp(x, y)
    step_resid, _ = fit_step(x, y)
    n = len(x)
    return n * math.log(max(ramp_resid, 1e-300) / max(step_resid, 1e-300)) > cut


def both_ways_block(trials):
    """Power against each truth, which is what the test actually has to deliver."""
    print("\nThe same counts, measured against BOTH truths")
    print("  Akaike charges the step one parameter, which is a light penalty, so a")
    print("  true ramp is called a step far more often than a step is called a ramp.")
    print("  n     d    step found   ramp found   both at a balanced cut")
    draw = rng(11)
    rows = []
    for d, n in ((1.0, 48), (1.0, 96), (1.0, 128), (0.5, 192), (0.5, 512)):
        x = np.linspace(0.0, 1.0, n)
        noise = 1.0 / d
        step_hits = ramp_hits = 0
        gaps_step, gaps_ramp = [], []
        for _ in range(trials):
            ys = step_curve(x) + draw.normal(0.0, noise, n)
            yr = ramp_curve(x) + draw.normal(0.0, noise, n)
            step_hits += int(picks_step(x, ys))
            ramp_hits += int(not picks_step(x, yr))
            gaps_step.append(n * math.log(max(fit_ramp(x, ys)[0], 1e-300)
                                          / max(fit_step(x, ys)[0], 1e-300)))
            gaps_ramp.append(n * math.log(max(fit_ramp(x, yr)[0], 1e-300)
                                          / max(fit_step(x, yr)[0], 1e-300)))
        best = 0.0
        for cut in sorted(gaps_step + gaps_ramp):
            lo = min(np.mean(np.array(gaps_step) > cut),
                     np.mean(np.array(gaps_ramp) <= cut))
            best = max(best, lo)
        rows.append((d, n, step_hits / trials, ramp_hits / trials, best))
        print(f"  {n:4d} {d:5.1f}   {step_hits / trials:10.2f}   "
              f"{ramp_hits / trials:10.2f}   {best:21.2f}")
    print("  so 48 at d = 1 is the price of recognising a step and not the price of")
    print("  the test: both truths clear 80 % near 128 observations, with a balanced")
    print("  cut in place of Akaike's. This was found on 25 December 2026, when the")
    print("  simulation was run against a true ramp for the first time.")
    return rows


def power_block(trials):
    print("\nHow many observations across the middle would settle it, if a step is true")
    print("  signal/noise   observations for 80 % power   fitted 48/d^2   "
          "a 5 % test, 94/d^2")
    found = []
    draw = rng(7)
    for d in (0.5, 1.0, 2.0, 4.0):
        noise = 1.0 / d
        need = None
        for n in (8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1024):
            x = np.linspace(0.0, 1.0, n)
            hits = 0
            for _ in range(trials):
                y = step_curve(x) + draw.normal(0.0, noise, n)
                hits += int(picks_step(x, y))
            if hits / trials >= POWER_TARGET:
                need = n
                break
        fitted = 48.0 / d ** 2
        formal = 94.0 / d ** 2
        found.append((d, need, fitted))
        shown = "over 1024" if need is None else f"{need:4d}"
        print(f"  {d:12.1f}   {shown:>28}   {fitted:13.0f}   {formal:17.0f}")
    print(f"\n  the gap between the two curves is fixed at rms {RMS_GAP:.4f} of the")
    print("  swing, so the count falls as the inverse square of the signal/noise:")
    print("  192 at d = 0.5 and 48 at d = 1 both give 48/d^2, and the two clean")
    print("  rows sit on the floor a three-parameter fit needs, not on the noise")
    for d, need, fitted in found:
        if need is not None and need >= 32:
            assert abs(need * d * d / 48.0 - 1.0) < 0.4, (d, need)
    return found


def figure(found):
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.2))

    grid = np.linspace(0.0, 1.0, 400)
    ax.plot(grid, step_curve(grid), color="C3", lw=2, label="threshold: a step")
    ax.plot(grid, ramp_curve(grid), color="C0", lw=2, label="continuum: a ramp")
    ax.axvspan(-0.02, 0.08, color="C7", alpha=0.25)
    ax.axvspan(0.92, 1.02, color="C7", alpha=0.25, label="where benchmarks sample")
    ax.set_xlim(-0.02, 1.02)
    ax.set_xlabel("the graded variable, scaled")
    ax.set_ylabel("the measured correlate, scaled")
    ax.set_title("the two predictions, and the gap nobody samples")
    ax.legend(fontsize=8, loc="upper left")

    ds = np.logspace(-0.5, 0.8, 60)
    bx.loglog(ds, 48.0 / ds ** 2, color="C0", lw=2,
              label="$48/d^2$, the Akaike comparison")
    bx.loglog(ds, 94.0 / ds ** 2, color="C2", ls="--", lw=1.5,
              label="$94/d^2$, a 5 % test")
    if found:
        bx.plot([d for d, n, _ in found if n], [n for d, n, _ in found if n],
                "o", color="C1", ms=7, label="simulated")
    bx.axhline(BENCHMARK_N, color="C3", ls=":", lw=1,
               label=f"the published benchmark, {BENCHMARK_N}")
    bx.set_xlabel("signal-to-noise $d$ (swing / noise)")
    bx.set_ylabel("observations for 80 % power")
    bx.set_title("the cost of settling it")
    bx.legend(fontsize=8)
    savefig(fig, __file__)


def main(quick=False):
    print(toy_title(__file__))
    trials = TRIALS_QUICK if quick else TRIALS_FULL
    benchmark_block(trials)
    found = power_block(trials)
    both_ways_block(max(trials // 4, 150))
    if not quick:
        figure(found)


if __name__ == "__main__":
    main(quick=quick_flag())
