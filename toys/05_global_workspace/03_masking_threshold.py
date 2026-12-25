"""Level 3 - visibility under masking: a sharp threshold in "seen" reports.
Status: [Contested] (labels as in the README's label table).

A target drives the workspace (input I = 0.3) for d ms, then a mask replaces
it (I = 0). Noise is added to the dynamics. Because the unit is bistable, a
trial is "seen" if activity has crossed into the self-sustaining ignited
state before the mask arrives (x > 0.5 at 500 ms). For comparison, a linear
leaky detector with Gaussian readout noise sees the same input. The workspace
gives a steeper psychometric curve (narrow 10-90 % range), which is what GNW
reads in masking studies as the all-or-none signature.

Three later blocks test whether that reading holds, and it does not. The
linear detector's 10-90 width has a closed form proportional to its readout
noise, so it can be made as steep as wanted; a noise sweep shows the bistable
width is proportional to its own dynamical noise in the same way. Steepness
therefore compares two chosen noise levels and nothing else. What does
separate the two mechanisms is the trial-by-trial distribution: matched to the
same psychometric width, the workspace puts no trials at intermediate activity
and the linear detector puts nearly all of them there.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def S(z, T=0.08):
    return 1 / (1 + np.exp(-z / T))


Z90 = 1.2815515655446004      # the standard normal's 90th percentile


def final_activity(dur_ms, n, gen, dt=1e-3, tau=0.02, sig=0.25):
    """Activity of n noisy trials 500 ms after target onset."""
    x = np.zeros(n)
    for k in range(500):
        I = 0.3 if k < dur_ms else 0.0
        x += dt / tau * (-x + S(x + I - 0.5)) + sig * np.sqrt(dt) * gen.normal(size=n)
    return x


def p_seen_gnw(dur_ms, n, gen, dt=1e-3, tau=0.02, sig=0.25):
    return (final_activity(dur_ms, n, gen, dt=dt, tau=tau, sig=sig) > 0.5).mean()


def linear_width(noise, tau_ms=100.0, crit=0.3):
    """Closed form for the linear detector's 10-90 width in target duration.

    Its internal variable is y(d) = 1 - exp(-d/tau) read against a criterion
    with Gaussian noise, so the 10-90 range spans 2 Z90 noise in y. Converting
    to duration at the criterion, where dy/dd = (1 - crit)/tau, gives the width
    below. It is proportional to the readout noise, so the slope of the
    psychometric curve carries no information the noise does not already fix.
    """
    return 2.0 * Z90 * noise * tau_ms / (1.0 - crit)


def noise_for_width(target_ms, tau_ms=100.0, crit=0.3):
    """The readout noise that makes the linear detector exactly this steep."""
    return target_ms * (1.0 - crit) / (2.0 * Z90 * tau_ms)


def p_seen_linear(dur_ms, tau_ms=100.0, crit=0.3, noise=0.15):
    y = 1 - np.exp(-dur_ms / tau_ms)               # leaky integrator of the target
    z = (y - crit) / noise
    return 0.5 * (1 + np.tanh(z * 0.7978845608 * (1 + 0.044715 * z * z)))   # Gaussian CDF approx


def width(durs, p):
    lo = np.interp(0.1, p, durs)
    hi = np.interp(0.9, p, durs)
    return hi - lo


def main(quick=False):
    gen = rng(13)
    n = 300 if quick else 1500
    durs = np.arange(10, 130, 10 if quick else 5)
    p_g = np.array([p_seen_gnw(d, n, gen) for d in durs])
    p_l = np.array([p_seen_linear(d) for d in durs])
    for d, a, b in zip(durs, p_g, p_l):
        print(f"target {d:3d} ms: P(seen) workspace = {a:.2f}   linear detector = {b:.2f}")
    print(f"10-90 % range: workspace {width(durs, np.maximum.accumulate(p_g)):.0f} ms, "
          f"linear {width(durs, p_l):.0f} ms")
    w_gnw = width(durs, np.maximum.accumulate(p_g))

    # 1. Is the linear detector's steepness a fact about it, or a chosen number?
    print(f"Linear detector: closed-form 10-90 width {linear_width(0.15):.1f} ms at a readout noise "
          f"of 0.15, against {width(durs, p_l):.0f} ms measured here.")
    assert abs(linear_width(0.15) - width(durs, p_l)) < 4.0, "the closed form must match the sweep"
    matched = noise_for_width(w_gnw)
    print(f"A readout noise of {matched:.3f} instead would make it exactly as steep as the workspace "
          f"({w_gnw:.0f} ms), and anything smaller would make it steeper. The width is proportional to "
          f"the noise, so this comparison was never a test.")
    assert abs(linear_width(matched) - w_gnw) < 1e-9

    # 2. The bistable width scales with its own noise in the same way.
    sigs = (0.15, 0.25, 0.35) if quick else (0.15, 0.20, 0.25, 0.35, 0.50)
    wide = np.arange(5, 200, 10 if quick else 5)
    ws = []
    for s in sigs:
        g2 = rng(13)
        ps = np.array([p_seen_gnw(d, n, g2, sig=s) for d in wide])
        ws.append(width(wide, np.maximum.accumulate(ps)))
        print(f"  workspace at dynamical noise {s:.2f}: 10-90 width {ws[-1]:5.1f} ms "
              f"({ws[-1] / s:5.1f} ms per unit noise)")
    ratio = np.array(ws) / np.array(sigs)
    print(f"Width per unit noise varies by {100 * (ratio.max() / ratio.min() - 1):.0f} % across a "
          f"{sigs[-1] / sigs[0]:.1f}-fold range of noise, so both mechanisms have a width set by their "
          f"own noise and neither slope is a signature of anything.")
    assert ratio.max() / ratio.min() < 1.25, "the bistable width is near-proportional to its noise"

    # 3. What does separate them: where single trials end up, at matched width.
    g3 = rng(7)
    d50 = float(np.interp(0.5, np.maximum.accumulate(p_g), durs))
    xs_gnw = final_activity(round(d50), n if quick else 4000, g3)
    y = 1 - np.exp(-d50 / 100.0)
    xs_lin = np.clip(y + matched * rng(8).normal(size=n if quick else 4000), 0, 1)
    mid_g = float(np.mean(np.abs(xs_gnw - 0.5) < 0.3))
    mid_l = float(np.mean(np.abs(xs_lin - 0.5) < 0.3))
    print(f"At the {d50:.0f} ms half-way point, with both matched to a {w_gnw:.0f} ms width: "
          f"{100 * mid_g:.2f} % of workspace trials end at intermediate activity (0.2 to 0.8) "
          f"against {100 * mid_l:.2f} % of linear-detector trials.")
    assert mid_g < 0.02 < mid_l, "the trial distribution, not the slope, is the discriminator"
    print("So a continuous visibility rating separates these mechanisms and a psychometric slope "
          "does not, which is what the all-or-none rating studies in this section actually test.")

    fig, (ax, bx, cx) = plt.subplots(1, 3, figsize=(15, 4))
    ax.plot(durs, p_g, "o-", label="workspace ignition (bistable)")
    ax.plot(durs, p_l, "s--", label="linear detector")
    ax.set(xlabel="target duration before mask (ms)", ylabel="P(reported seen)", title="Masking psychometric curve")
    ax.legend()
    bx.plot(sigs, ws, "o-", label="workspace (measured)")
    bx.plot(sigs, [linear_width(s) for s in sigs], "s--", label="linear (closed form)")
    bx.set(xlabel="that mechanism's own noise", ylabel="10-90 width (ms)",
           title="Both widths are proportional to noise")
    bx.legend()
    bins = np.linspace(0, 1, 26)
    cx.hist(xs_gnw, bins=bins, alpha=0.6, label="workspace")
    cx.hist(xs_lin, bins=bins, alpha=0.6, label="linear, matched width")
    cx.axvspan(0.2, 0.8, color="C7", alpha=0.15)
    cx.set(xlabel="reported visibility at the half-way point", ylabel="trials",
           title="Where single trials end up (shaded: intermediate)")
    cx.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
