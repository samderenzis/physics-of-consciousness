"""Level 1 - the core of "ignition": one self-exciting population with two stable states.
Status: [Contested] (labels as in the README's label table).

Fixed points of x = S(w x + I - theta), S(z) = 1 / (1 + exp(-z / T)), are
found for a range of input I. With strong recurrent weight w there is a band
of I where a low (unconscious) and a high (ignited) state coexist. GNW
attributes the all-or-none character of conscious access to this bistability.

A second block derives how long ignition takes. Above the fold the low state
is gone, but the flow still has to squeeze through the bottleneck the vanished
pair left behind, so the time to reach x = 0.5 diverges as the drive
approaches the fold from above. The passage time is computed by quadrature,
tau * integral dx / (-x + S(w x + I - theta)), which is exact for the
noiseless unit, and the fitted exponent is compared with the -1/2 that a fold
(saddle-node) must give. Inverting it turns a measured access latency into a
statement about how far above its own threshold the drive sits.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

T_GAIN = 0.08          # sigmoid temperature (dimensionless)
W_REC = 1.0            # recurrent weight (dimensionless)
THETA = 0.5            # threshold of the unit (dimensionless)
TAU = 0.020            # membrane-and-synapse time constant, s (as in toys 5.2 to 5.5)
X_IGNITED = 0.5        # activity counted as ignited (dimensionless)

_trapz = getattr(np, "trapezoid", None) or np.trapz


def S(z, T=T_GAIN):
    return 1 / (1 + np.exp(-z / T))


def fixed_points(I, w=W_REC, theta=THETA):
    xs = np.linspace(0, 1, 20001)
    g = S(w * xs + I - theta) - xs
    idx = np.where(np.sign(g[:-1]) != np.sign(g[1:]))[0]
    return np.unique(np.round(xs[idx], 3))


def fold_input(w=W_REC, theta=THETA, T=T_GAIN, upper=False):
    """Closed form for the input at which a stable and an unstable branch merge.

    At a fold the curve x = S(w x + I - theta) is tangent to the diagonal, so
    w S'(z) = 1. With S' = S (1 - S) / T that is S (1 - S) = T / w, a quadratic
    whose two roots are the lower and upper tangency. Needs 4 T < w: below that
    the gain is too low for the unit to be bistable at any input.
    """
    disc = 1.0 - 4.0 * T / w
    if disc <= 0:
        return None
    s = (1.0 + np.sqrt(disc)) / 2.0 if upper else (1.0 - np.sqrt(disc)) / 2.0
    z = T * np.log(s / (1.0 - s))
    return z - w * s + theta      # x at the fold equals s


def passage_time(I, x0=0.0, x1=X_IGNITED, n=200001, tau=TAU):
    """Time for the noiseless unit to run from x0 to x1 under constant drive I.

    dx/dt = (-x + S(w x + I - theta)) / tau is separable, so the time is the
    integral of dx over the velocity. Returns nan if the flow stalls on the way,
    which is what happens below the fold: the low fixed point is still there.
    """
    xs = np.linspace(x0, x1, n)
    v = (-xs + S(W_REC * xs + I - THETA)) / tau
    if np.min(v) <= 0:
        return np.nan
    return float(_trapz(1.0 / v, xs))


def drive_for_latency(target_s, i_c, lo=1e-6, hi=1.0, rounds=40, n=40001):
    """How far above the fold the drive must sit to ignite in target_s seconds."""
    for _ in range(rounds):
        mid = np.sqrt(lo * hi)
        if passage_time(i_c + mid, n=n) > target_s:
            lo = mid
        else:
            hi = mid
    return float(np.sqrt(lo * hi))


def latency_block(quick=False):
    i_c = fold_input()
    i_c_up = fold_input(upper=True)
    print(f"Fold at I = {i_c:+.6f} (closed form), its partner at I = {i_c_up:+.6f}; "
          f"activity there x = {(1.0 - np.sqrt(1.0 - 4.0 * T_GAIN / W_REC)) / 2.0:.4f}")
    assert abs(i_c + i_c_up) < 1e-12, "the two folds of this symmetric unit must be +-I_c"
    assert abs(max(fixed_points(i_c - 0.01)) - max(fixed_points(i_c + 0.01))) < 0.01
    assert len(fixed_points(i_c - 0.02)) == 3 and len(fixed_points(i_c + 0.02)) == 1, \
        "three fixed points below the fold, one above"
    assert np.isnan(passage_time(i_c - 0.02)), "below the fold the flow must stall"

    eps = 10.0 ** np.linspace(-4, -1, 7 if quick else 13)
    lat = np.array([passage_time(e + i_c, n=40001 if quick else 200001) for e in eps])
    for e, t in zip(eps, lat):
        print(f"  drive {100 * e / i_c:7.3f} % above the fold: ignites in {1e3 * t:8.1f} ms")
    k = 4 if not quick else 3
    near = np.polyfit(np.log(eps[:k]), np.log(lat[:k]), 1)[0]
    whole = np.polyfit(np.log(eps), np.log(lat), 1)[0]
    print(f"Fitted exponent: {near:+.3f} over the closest {k} points, {whole:+.3f} over all "
          f"{len(eps)} (three decades). A fold must give -1/2 in the limit.")
    assert abs(near + 0.5) < 0.03, "close to the fold the exponent must be -1/2"
    assert whole < near, "fitting over a wide range reads steeper than the true law"

    print("Reading a measured access latency back as a distance from threshold:")
    for ms in (100, 200, 300, 500):
        e = drive_for_latency(ms / 1000.0, i_c)
        print(f"  {ms:3d} ms of ignition needs the drive {100 * e / i_c:5.2f} % above the fold")
    wide = drive_for_latency(0.100, i_c) / drive_for_latency(0.500, i_c)
    print(f"The whole 100 to 500 ms range of reported access latencies fits in a band "
          f"{wide:.0f} times wide in distance from threshold, and under "
          f"{100 * drive_for_latency(0.100, i_c) / i_c:.0f} % of the threshold itself.")

    # What an experiment in the human range would actually fit, and how well it
    # has to know the threshold to fit it. The asymptotic -1/2 is not reachable:
    # latencies of 100 to 500 ms sit too far above the fold for the limit to hold.
    win_ms = (500, 400, 300, 200, 150, 100)
    win = np.array([drive_for_latency(ms / 1000.0, i_c) for ms in win_ms])
    win_lat = np.array([passage_time(e + i_c) for e in win])
    win_exp = np.polyfit(np.log(win), np.log(win_lat), 1)[0]
    print(f"Across that window the fitted exponent is {win_exp:+.3f}, not -1/2: an experiment "
          f"covering 100 to 500 ms should expect about {win_exp:+.2f}.")
    assert -0.70 < win_exp < -0.55, "the measurable window must read steeper than the limit"
    print("How precisely the threshold has to be known to recover that:")
    for rel in (0.001, 0.01, 0.03):
        got = []
        for s in (-1, 1):
            shifted = win - s * rel * i_c
            keep = shifted > 0
            got.append(np.polyfit(np.log(shifted[keep]), np.log(win_lat[keep]), 1)[0]
                       if keep.sum() >= 3 else np.nan)
        print(f"  threshold off by {100 * rel:4.1f} %: exponent reads {got[0]:+.2f} to {got[1]:+.2f}")
    assert np.isfinite(win_exp)
    return i_c, eps, lat


def main(quick=False):
    Is = np.linspace(-0.5, 0.5, 201)
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4))
    for I in Is:
        fps = fixed_points(I)
        ax.plot([I] * len(fps), fps, "k.", ms=2)
    for I in [-0.3, -0.1, 0.0, 0.1, 0.3]:
        print(f"I = {I:+.1f}: fixed points at x = " + ", ".join(f"{x:.3f}" for x in fixed_points(I)))
    i_c, eps, lat = latency_block(quick=quick)
    for s in (-1, 1):
        ax.axvline(s * i_c, color="C3", lw=1, ls=":")
    ax.set(xlabel="input I", ylabel="activity x at fixed points",
           title="Bistability (middle branch unstable)")

    bx.loglog(eps, 1e3 * lat, "o-", label="passage time to x = 0.5")
    ref = 1e3 * lat[0] * (eps / eps[0]) ** -0.5
    bx.loglog(eps, ref, "--", color="C3", label="slope -1/2 (fold)")
    bx.axhline(300, color="C7", lw=1, ls=":")
    bx.set(xlabel="drive above the fold, I - I_c", ylabel="time to ignite (ms)",
           title="Critical slowing at the fold (dotted line: 300 ms)")
    bx.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
