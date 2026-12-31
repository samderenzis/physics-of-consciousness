"""Level 4 - two borrowed shapes: one spreading rule on two layouts, and a threshold that is not a jump.
Status: [Proposed here] for the use made of them; both kinds of model are established physics.

Part 1. In one picture of star birth (Seiden & Schulman 1990) a young cluster sets off its
neighbours with some probability, and a galaxy sits near the point where the spreading only just
survives. A brain avalanche is described the same way. The difference is who the neighbours are:
in a flat disc only the ones beside you, in a brain also far ones along long fibres. Theory for
near neighbours in a plane gives sizes 1.268 and durations 1.451; for far links 1.5 and 2.

Part 2. Section 35 sets a step against a ramp. Black hole formation shows a third shape: below a
critical strength no hole forms, and just above it the mass grows from zero as (strength - critical)
to the power 0.374 (Choptuik 1993). What would a step-or-ramp test say if that were the truth?
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, savefig  # noqa: E402

PC_PLANE = 0.287338          # bond directed percolation, 2+1 dimensions, 4 neighbours
TAU = {"plane": 1.268, "far": 1.5}
ALPHA = {"plane": 1.451, "far": 2.0}
GAMMA = 0.374


def outbreaks(r, layout, trials, tmax, p=None):
    """Start each trial from one lit site. Return sizes, durations."""
    p = p if p is not None else (PC_PLANE if layout == "plane" else 0.25)
    size, dur = np.ones(trials), np.full(trials, tmax)
    if layout == "far":
        # every lit site tries four partners that are never already lit
        z = np.ones(trials, dtype=np.int64)
        for t in range(1, tmax + 1):
            z2 = r.binomial(4 * z, p)
            dur[(z2 == 0) & (z > 0)] = t
            z = z2
            size += z
            if not z.any():
                break
        return size, dur
    W = 2 * tmax + 3
    who, x, y = np.arange(trials), np.full(trials, tmax + 1), np.full(trials, tmax + 1)
    alive = np.ones(trials, bool)
    dx, dy = np.array([1, -1, 0, 0]), np.array([0, 0, 1, -1])
    for t in range(1, tmax + 1):
        lit = r.random((len(who), 4)) < p
        i, d = np.nonzero(lit)
        code = np.unique((who[i].astype(np.int64) * W + x[i] + dx[d]) * W + y[i] + dy[d])
        y, rest = code % W, code // W
        x, who = rest % W, rest // W
        counts = np.bincount(who, minlength=trials)
        dur[alive & (counts == 0)] = t
        alive = counts > 0
        size += counts
        if not alive.any():
            break
    return size, dur


def tail_slope(v, lo, hi):
    """Exponent of P(v), from the share of outbreaks at least as big at two points."""
    a, b = np.mean(v >= lo), np.mean(v >= hi)
    return 1 - np.log(b / a) / np.log(hi / lo)


def survival(v, xs):
    s = np.sort(v)
    return 1 - np.searchsorted(s, xs) / len(s)


def third(x, c=0.5):
    return np.where(x > c, np.clip((x - c) / (1 - c), 0, 1) ** GAMMA, 0.0)


def sse_step(x, y):
    """Best single jump, its place and both levels free (y may hold many runs)."""
    n = x.size
    cs, cs2 = np.cumsum(y, 1), np.sum(y * y, 1, keepdims=True)
    k = np.arange(1, n)
    return (cs2 - cs[:, :-1] ** 2 / k - (cs[:, -1:] - cs[:, :-1]) ** 2 / (n - k)).min(1)


def sse_line(x, y):
    A = np.c_[np.ones_like(x), x]
    P = A @ np.linalg.pinv(A)
    return ((y - y @ P.T) ** 2).sum(1)


def sse_third(x, y):
    best = np.full(len(y), np.inf)
    for c in np.linspace(0.1, 0.9, 41):
        best = np.minimum(best, sse_line(third(x, c), y))
    return best


def spreading(r, quick):
    """Outbreaks under one rule on two layouts."""
    tmax = 200 if quick else 600
    n = {"plane": 6_000 if quick else 24_000, "far": 200_000 if quick else 1_000_000}
    res = {k: outbreaks(r, k, n[k], tmax) for k in ("plane", "far")}
    print("One spreading rule, two layouts, each at its own tipping point")
    print("  layout                          sizes (theory)     durations (theory)")
    got = {}
    for k, label in (("plane", "flat disc, near neighbours"), ("far", "brain-like, far links")):
        s, d = res[k]
        a = tail_slope(s, 30, 3000 if k == "far" else 3000)
        b = tail_slope(d, 10, tmax // 3)
        got[k] = (a, b)
        print(f"  {label:30s} {a:5.2f} ({TAU[k]:.2f})        {b:5.2f} ({ALPHA[k]:.2f})")
    assert abs(got["plane"][0] - 1.268) < 0.06 and abs(got["far"][0] - 1.5) < 0.05
    print("  so the same rule gives different numbers, because the wiring differs")

    print("How finely balanced it has to be (flat disc): chance an outbreak lasts 100 steps")
    for f in (0.90, 0.97, 1.0, 1.03, 1.10):
        s, d = outbreaks(r, "plane", 4000, 100, PC_PLANE * f)
        print(f"  spreading chance {100 * (f - 1):+4.0f} % from the tipping point: {100 * np.mean(d >= 100):5.1f} %")
    return res


def third_shape(r, quick):
    """What a step-or-ramp test says when the truth is neither."""
    runs = 300 if quick else 3000
    x0 = np.linspace(0, 1, 200_001)
    step, ramp = (x0 > 0.5) * 1.0, x0
    print(f"distance from the third shape: to a step {np.sqrt(np.mean((third(x0) - step) ** 2)):.3f}, to a ramp {np.sqrt(np.mean((third(x0) - ramp) ** 2)):.3f}")
    print("If the truth is a threshold that grows from zero, what does a step-or-ramp test say?")
    print("  observations   says step   says ramp   |  finds the third shape when it is on the list")
    for n in (48, 128, 450, 1000):
        x = np.linspace(0, 1, n)
        y = third(x) + r.normal(0, 0.5, (runs, n))     # the full height is twice the noise
        aic = [n * np.log(s / n) + 2 * k for s, k in ((sse_step(x, y), 3), (sse_line(x, y), 2), (sse_third(x, y), 3))]
        s = np.mean(aic[0] < aic[1])
        t = np.mean((aic[2] < aic[0]) & (aic[2] < aic[1]))
        print(f"  {n:12d}   {100 * s:8.1f} %  {100 * (1 - s):8.1f} %   |  {100 * t:5.1f} %")
    return x0, step, ramp


def main(quick=False):
    res = spreading(rng(43), quick)
    x0, step, ramp = third_shape(rng(44), quick)

    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.5, 4.6))
    for k, col, lab in (("plane", "#2a78d6", "flat disc: only neighbours"), ("far", "#e0662f", "brain-like: far links too")):
        s = res[k][0]
        xs = np.logspace(0, 4, 60)
        ax.loglog(xs, survival(s, xs), color=col, lw=2, label=lab)
    ax.set_xlabel("size of the outbreak (sites lit)")
    ax.set_ylabel("share of outbreaks at least this big")
    ax.legend(frameon=False, fontsize=9, loc="lower left")
    bx.plot(x0, step, color="#8a8a86", lw=2, label="step: off, then fully on")
    bx.plot(x0, ramp, color="#2a78d6", lw=2, label="ramp: a little at a time")
    bx.plot(x0, third(x0), color="#e0662f", lw=2.5, label="threshold that grows from zero (black holes)")
    bx.set_xlabel("the thing being turned up")
    bx.set_ylabel("what appears")
    bx.set_xticks([])
    bx.set_yticks([0, 1], ["nothing", "full"])
    bx.legend(frameon=False, fontsize=9, loc="upper left")
    ax.grid(color="#e6e6e2", lw=0.8)
    for a in (ax, bx):
        a.set_axisbelow(True)
        a.spines[["top", "right"]].set_visible(False)
    bx.set_ylim(-0.05, 1.5)
    bx.set_title("A sharp threshold does not have to be a jump", fontsize=11, loc="left")
    fig.suptitle("[Proposed here] Two shapes borrowed from stars and holes", fontsize=12, x=0.01, ha="left")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
