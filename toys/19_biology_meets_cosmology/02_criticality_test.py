"""Level 2 - is it critical, or only a power law? The same test at any scale.
Status: [Established] (labels as in the README's label table).

ESTABLISHED STATISTICAL PHYSICS (branching processes; neuronal avalanches,
Beggs & Plenz 2003; crackling-noise scaling, Sethna, Dahmen & Myers 2001).
At the critical point of a branching process (mean offspring m = 1):
    P(S) ~ S^-tau,  tau = 3/2       (avalanche size)
    P(T) ~ T^-alpha, alpha = 2      (avalanche duration)
    <S>(T) ~ T^gamma, gamma = (alpha - 1)/(tau - 1) = 2   (scaling relation)
A power law in sizes alone is weak evidence: mixing many sub-critical
processes with different rates also gives heavy tails, and the scaling
relation can hold roughly away from the critical point too. The test is
all three exponents together: they must take the values of a known
universality class AND obey the relation.
The toy runs avalanches at m = 0.9, 1.0 and 1.1 (capped), and a mixture
of sub-critical processes with m drawn at random, fits tau, alpha and
gamma for each, and checks the scaling relation. The same three numbers
are what a claim that "the cosmos is critical like the brain" would have
to show, from dynamics (cascades in time), not from a static clustering
power law such as the galaxy correlation function xi(r) ~ r^-1.8.

RECOMPUTED HERE (second block). An electrode array sees a small fraction
of the neurons and a chosen time bin, and an avalanche is then defined as
a run of consecutive non-empty bins. The toy takes the exactly critical
process (m = 1), observes each event with probability p, rebins the
record, and refits the three exponents. Nothing about the system changes;
only the observation does. The apparent exponents move away from 3/2 and
2, which is why measured cortical exponents spread over a range and why
Fontenele et al. (2019) read them as a universality class other than
mean-field, while Carvalho et al. (2020) reproduce that spread from
subsampling and bin width inside the mean-field class. A measured
exponent is therefore a joint property of the brain and the electrode,
and only its behaviour as p and the bin width are varied can separate
the two.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, rng  # noqa: E402


def avalanches(g, m_values, cap=10 ** 5, tmax=10 ** 4):
    S, T = [], []
    for m in m_values:
        active, size, t = 1, 1, 0
        while active and t < tmax and size < cap:
            active = g.poisson(m * active)
            size += active
            t += 1
        S.append(size)
        T.append(t)
    return np.array(S), np.array(T)


def mle(x, xmin):
    x = x[x >= xmin]
    return 1 + len(x) / np.sum(np.log(x / (xmin - 0.5))), len(x)


def gamma_fit(S, T, tmin=10, tmax=300):
    sel = (T >= tmin) & (T <= tmax)
    ts = np.unique(T[sel])
    means = np.array([S[T == t].mean() for t in ts])
    return np.polyfit(np.log(ts), np.log(means), 1)[0]


def critical_stream(g, n_av, m=1.0, tmax=2000):
    """Concatenate many avalanches of one branching process into a record."""
    out = []
    for _ in range(n_av):
        active, t = 1, 0
        while active and t < tmax:
            out.append(active)
            active = int(g.poisson(m * active))
            t += 1
        out.append(0)
    return np.array(out, dtype=np.int64)


def observed_avalanches(stream, g, p=1.0, binw=1):
    """What an array that sees a fraction p of events, binned at binw, records."""
    obs = g.binomial(stream, p) if p < 1.0 else stream
    if binw > 1:
        k = (len(obs) // binw) * binw
        obs = obs[:k].reshape(-1, binw).sum(axis=1)
    S, T, s, t = [], [], 0, 0
    for v in obs:
        if v:
            s += int(v)
            t += 1
        elif t:
            S.append(s)
            T.append(t)
            s = t = 0
    if t:
        S.append(s)
        T.append(t)
    return np.array(S), np.array(T)


# Section 19's own falsifier says the exponents are falsified if they "differ by more
# than their errors". That phrasing is priced here, and it does not survive the pricing.
Z_STRICT = 2.5758293035489004      # one-sided 0.005
Z_POWER80_TOST = 1.2815515655446004  # 80 % power for an equivalence test, where both
#                                      one-sided tests have to pass


def exponent_error(tau, n):
    """Standard error of the maximum-likelihood exponent: (tau - 1) / sqrt(n)."""
    return (tau - 1.0) / np.sqrt(n)


def avalanches_for_margin(margin, tau=1.5, za=Z_STRICT, zb=Z_POWER80_TOST):
    """Avalanches an arm to call two exponents the same to within a margin.

    Each exponent has standard error (tau - 1) / sqrt(n), so the difference of two
    has (tau - 1) * sqrt(2 / n), and an equivalence test needs the margin to clear
    (za + zb) of those, which gives n = 2 ((tau - 1)(za + zb) / margin)^2.
    """
    if margin <= 0:
        return 0
    return max(2, int(np.ceil(2.0 * (((tau - 1.0) * (za + zb)) / margin) ** 2)))


def falsifier_block(rows, states):
    """What "differ by more than their errors" costs, and why it tests the electrode.

    rows: the array rows, as (seen fraction, avalanches, tau).
    states: the whole-system cases, as (name, tau).
    """
    print("\nwhat this section's own falsifier would do with these numbers")
    for seen, n, tau in rows:
        print(f"    seeing {seen * 100:6.2f} % : {n:6d} avalanches, tau = {tau:.2f},"
              f" its own error +-{exponent_error(tau, n):.4f}")
    full, sub = rows[0], rows[-1]
    shift = abs(sub[2] - full[2])
    spread = np.sqrt(exponent_error(full[2], full[1]) ** 2
                     + exponent_error(sub[2], sub[1]) ** 2)
    print(f"    The array alone moves tau by {shift:.2f} on one and the same critical")
    print(f"    process, which is {shift / spread:.0f} times the error the falsifier")
    print("    compares against. So two electrodes on one critical brain would fail it.")
    print("    Distances between the states the test is meant to tell apart:")
    critical = dict(states)["m = 1.00 (critical)"]
    for name, tau in states:
        if name != "m = 1.00 (critical)":
            print(f"      critical to {name:34s} {abs(tau - critical):.2f}")
    print(f"    The array's own shift of {shift:.2f} is as large as those distances, and"
          f" the")
    print(f"    1 % reading of {sub[2]:.2f} sits nearer the sub-critical value than the")
    print("    critical one. An equivalence test would need a margin wider than the")
    print("    array's effect, and the narrowest such margin is wider than the closest")
    print("    gap between states, though not than the widest:")
    for margin in (0.40, 0.35, 0.10, 0.05):
        print(f"      margin {margin:.2f}: {avalanches_for_margin(margin):>6d} avalanches"
              f" an arm")
    print("    Cheap in trials, useless in meaning. The falsifier cannot be rescued by")
    print("    more data, because the nuisance it has to beat is the coverage of the")
    print("    electrode and not the sampling error. Only the sweep this toy ends on,")
    print("    how the exponents move as p and the bin vary, tests the system itself.")
    return shift, spread, [avalanches_for_margin(m) for m in (0.40, 0.35, 0.10, 0.05)]


def main(quick=False):
    g = rng(1903)
    n = 20000 if quick else 100000
    cases = {"m = 0.90 (sub-critical)": np.full(n, 0.9),
             "m = 1.00 (critical)": np.full(n, 1.0),
             "m = 1.10 (super-critical, capped)": np.full(n, 1.1),
             "mixture, m ~ U(0, 0.98)": g.uniform(0, 0.98, n)}
    print(f"{'case':36s} {'tau':>6s} {'alpha':>6s} {'gamma':>6s} {'(alpha-1)/(tau-1)':>18s}")
    out = {}
    states = []
    for name, ms in cases.items():
        S, T = avalanches(g, ms)
        tau, _ = mle(S, 10)
        alpha, _ = mle(T, 10)
        gam = gamma_fit(S, T)
        out[name] = (S, T)
        states.append((name, tau))
        print(f"{name:36s} {tau:6.2f} {alpha:6.2f} {gam:6.2f} {(alpha - 1) / (tau - 1):18.2f}")
    print("critical theory: tau = 1.50, alpha = 2.00, gamma = 2.00, and the relation holds;")
    print("only m = 1 gives that set; the mixture has heavy tails and roughly obeys the relation, but with")
    print("exponents of no critical class, and the super-critical case breaks the relation")
    n_av = 20000 if quick else 80000
    stream = critical_stream(g, n_av)
    print()
    print("the same m = 1 process, seen through an array (RECOMPUTED HERE):")
    print(f"{'seen fraction p':>15s} {'bin':>4s} {'avalanches':>11s} "
          f"{'tau':>6s} {'alpha':>6s} {'gamma':>6s} {'(alpha-1)/(tau-1)':>18s}")
    views = [(1.0, 1), (0.10, 1), (0.01, 1), (1.0, 4), (0.10, 4), (0.01, 8)]
    drift = {}
    counts = {}
    for p_see, binw in views:
        S, T = observed_avalanches(stream, g, p=p_see, binw=binw)
        if len(S) < 200:
            print(f"{p_see:15.2f} {binw:4d} {len(S):11d}   a bin wider than the gaps "
                  f"merges the record into {len(S)} avalanche(s)")
            continue
        tau, _ = mle(S, 2)
        alpha, _ = mle(T, 2)
        gam = gamma_fit(S, T, tmin=2, tmax=60)
        drift[(p_see, binw)] = (tau, alpha, gam)
        counts[(p_see, binw)] = len(S)
        print(f"{p_see:15.2f} {binw:4d} {len(S):11d} {tau:6.2f} {alpha:6.2f} "
              f"{gam:6.2f} {(alpha - 1) / (tau - 1):18.2f}")
    full = drift[(1.0, 1)]
    worst = max(drift.values(), key=lambda v: abs(v[0] - full[0]))
    print(f"the process is critical in every row; seeing 1 % of it moves tau by "
          f"{abs(worst[0] - full[0]):.2f} and alpha by {abs(worst[1] - full[1]):.2f}")
    print("so an exponent measured on an array is a property of the brain AND the array;")
    print("the test that survives this is how the exponents move as p and the bin are varied")
    rows = [(seen, counts[(seen, 1)], drift[(seen, 1)][0]) for seen in (1.0, 0.10, 0.01)
            if (seen, 1) in drift]
    shift, spread, needs = falsifier_block(rows, states)
    print()
    print(f"[figure] the array moves tau by {shift:.2f}, which is {shift / spread:.0f}"
          f" times the error this section's falsifier compares against,")
    print(f"         and the narrowest margin that still absorbs it, {0.40:.2f}, costs"
          f" {needs[0]} avalanches an arm and admits the closest state")

    fig, ax = plt.subplots(1, 3, figsize=(15, 4))
    for name, (S, T) in out.items():
        bins = np.logspace(0, 5, 30)
        h, e = np.histogram(S, bins=bins, density=True)
        c = np.sqrt(e[1:] * e[:-1])
        ax[0].loglog(c[h > 0], h[h > 0], ".-", label=name)
        sel = (T >= 2) & (T <= 300)
        ts = np.unique(T[sel])
        ax[1].loglog(ts, [S[T == t].mean() for t in ts], ".", label=name)
    s = np.logspace(0.5, 4, 10)
    ax[0].loglog(s, 0.3 * s ** -1.5, "k:", label="S^-3/2")
    ax[0].set(xlabel="avalanche size S", ylabel="P(S)", title="Sizes")
    ax[0].legend(fontsize=7)
    t = np.logspace(0.3, 2.4, 10)
    ax[1].loglog(t, t ** 2, "k:", label="T^2")
    ax[1].set(xlabel="duration T", ylabel="mean size", title="Scaling relation <S>(T)")
    ax[1].legend(fontsize=7)
    labels = [f"p={k[0]:.2f}, bin={k[1]}" for k in drift]
    ax[2].plot([v[0] for v in drift.values()], [v[1] for v in drift.values()], "o")
    for lab, v in zip(labels, drift.values()):
        ax[2].annotate(lab, (v[0], v[1]), fontsize=6,
                       textcoords="offset points", xytext=(4, 3))
    ax[2].plot([1.5], [2.0], "k*", ms=12, label="mean-field 3/2, 2")
    ax[2].set(xlabel="fitted tau (size)", ylabel="fitted alpha (duration)",
              title="Same critical process,\ndifferent observation")
    ax[2].legend(fontsize=7)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
