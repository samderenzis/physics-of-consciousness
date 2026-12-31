"""Level 3 - one wave crossing several logarithmic maps gives light, a rushing sound and a life review.
Status: [Proposed here] (labels as in the README's label table).

N1. Section 14 explains the growing light by a wave crossing one map, the
visual cortex, where distance is the logarithm of the angle from the centre of
gaze. Other maps in the brain are logarithmic too: pitch across auditory cortex
(Romani et al. 1982), and elapsed time in rat hippocampal time cells (Cao et al.
2022) and in how fast people step through their own past (Arzy et al. 2009). A
quantity q laid out as x = L ln(q/q0) turns one front at constant speed v into

    q(t) = q0 exp(v t / L)

in each. On the visual map that is a light that grows. On the pitch map it is a
sweep, and random activity spread evenly over the map is 1/f noise, the sound of
rushing water or wind. On the time map it is a run back through one's life,
recent days first, whole decades at the end.

N2. Second half: the "lost station". A receiver that holds its output steady
turns its gain up when the signal fades, g = 1/sqrt(s^2 + n^2), until it plays
its own noise. The toy finds when each sense goes over, and lets a small memory
network run with its input gone, with and without the raised gain, to see which
of the two starts it recalling by itself.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

HH_E2 = 0.75
DAY, LIFE_YEARS = 1.0, 50.0


def noise_colour(n, g):
    """Slope (dB per octave) of the sound made by even random activity over a log-pitch map."""
    f = np.geomspace(50, 12000, n)                       # units evenly spaced on the map
    amp = np.sqrt(g.exponential(1.0, n))
    edges = 50 * 2.0 ** np.arange(0, 8)
    mid = np.sqrt(edges[1:] * edges[:-1])
    dens = np.array([np.sum(amp[(f >= a) & (f < b)] ** 2) / (b - a) for a, b in zip(edges[:-1], edges[1:])])
    return mid, dens, np.polyfit(np.log2(mid), 10 * np.log10(dens), 1)[0]


def review_share(a, b, life=LIFE_YEARS, first=DAY):
    """Share of a log-swept review spent on events between a and b years ago."""
    y = 365.25
    return np.log(b * y / max(a * y, first)) / np.log(life * y / first)


def memories_needed(p_log, p_even, alpha=0.005, power=0.8):
    """Dated memories needed to tell a log sweep from an even one by their share of childhood."""
    from math import comb
    for n in range(2, 400):
        tail = np.cumsum([comb(n, k) * p_even**k * (1 - p_even) ** (n - k) for k in range(n + 1)])
        ok = np.where(tail <= alpha)[0]
        if len(ok) and sum(comb(n, k) * p_log**k * (1 - p_log) ** (n - k) for k in range(ok[-1] + 1)) >= power:
            return n
    return None


def gain_takeover(noise):
    """Time (in fade times) at which a receiver's own noise is half its output power."""
    return -np.log(noise)


def recall_run(signal, gain, g, n=240, p=12, steps=3000, noise=0.05):
    """Distinct stored memories visited by a Hopfield network whose units tire.

    The input holds the present scene, pattern 0. Gain multiplies the input and the noise alike,
    so when the input goes, only the noise is left to amplify.
    """
    P = g.choice([-1.0, 1.0], size=(p, n))
    W = P.T @ P / n
    np.fill_diagonal(W, 0)
    s, tired = P[0].copy(), np.zeros(n)
    seen = []
    for _ in range(steps):
        h = W @ s + gain * signal * P[0] - tired + 0.35 * gain * noise * g.normal(size=n)
        s = np.tanh(4 * h)
        tired += 0.02 * (1.6 * s - tired)
        m = P @ s / n
        k = int(np.argmax(m))
        if m[k] > 0.7 and (not seen or seen[-1] != k):
            seen.append(k)
    return len(set(seen)), len(seen)


def main(quick=False):
    g = rng(41)
    folds = [("light, 0.5 to 90 deg", np.log((90 + HH_E2) / (0.5 + HH_E2))),
             ("pitch, 50 Hz to 12 kHz", np.log(12000 / 50)),
             ("past, 1 day to 50 years", np.log(LIFE_YEARS * 365.25 / DAY))]
    print("N1: how many e-folds one front has to cross on each map")
    for name, k in folds:
        print(f"  {name:26s} {k:.2f}")
    mid, dens, slope = noise_colour(4000 if quick else 40000, g)
    print(f"even random activity on the pitch map sounds like noise falling {-slope:.2f} dB per octave "
          f"(1/f noise falls {10 * np.log10(2):.2f}, the hiss of an untuned set 0)")
    y1, child = review_share(0, 1), review_share(LIFE_YEARS - 20, LIFE_YEARS)
    even = 20 / LIFE_YEARS
    print(f"a front sweeping a {LIFE_YEARS:.0f}-year life spends {100 * y1:.0f} % of the review on the last year "
          f"and {100 * child:.1f} % on the first 20 years; an even review gives childhood {100 * even:.0f} %")
    n_mem = memories_needed(child, even)
    print(f"  telling the two apart takes about {n_mem} dated memories (alpha 0.005, power 0.8)")

    print("N2: a sense goes over to its own noise after ln(1/noise) fade times:")
    for name, nz in (("noise 3 % of signal", 0.03), ("noise 1 % of signal", 0.01), ("noise 0.1 % of signal", 0.001)):
        print(f"  {name:22s} {gain_takeover(nz):.1f} fade times, gain by then {1 / np.sqrt(2) / nz:.0f} times")
    steps = 1200 if quick else 3000
    cases = (("senses on", 1.0, 1.0), ("senses gone, gain unchanged", 0.0, 1.0), ("senses gone, gain up 20 times", 0.0, 20.0))
    runs = {name: [recall_run(sig, gain, rng(42 + k), steps=steps) for k in range(3 if quick else 12)]
            for name, sig, gain in cases}
    print("  a memory network whose units tire, 12 stored scenes, mean of the runs:")
    for name, r in runs.items():
        print(f"    {name:30s} {np.mean([x[0] for x in r]):.1f} different scenes recalled, {np.mean([x[1] for x in r]):.0f} recalls")
    print("  losing the input is what starts the recall; the raised gain adds little, so the life review is only half explained")

    fig, axes = plt.subplots(2, 2, figsize=(12.5, 8.2))
    t = np.linspace(0, 1, 400)
    ax = axes[0, 0]
    ax.plot(100 * t, (0.5 + HH_E2) * np.exp(t * folds[0][1]) - HH_E2, color="#257de0", lw=2.2)
    ax.set(title="On the map of sight: a light that grows", xlabel="share of the front's crossing (%)",
           ylabel="radius of the light (degrees)", xlim=(0, 100), ylim=(0, 92))
    ax = axes[0, 1]
    ax.semilogx(mid, 10 * np.log10(dens / dens[0]), "o-", color="#f47230", lw=2, ms=7, label="even activity on the pitch map")
    ax.semilogx(mid, 10 * np.log10(mid[0] / mid), "--", color="#191919", lw=1, label="1/f noise (rushing water, wind)")
    ax.axhline(0, color="#c2c2c2", lw=1)
    ax.text(mid[-1], 0.5, "hiss of an untuned set", fontsize=8, color="#666666", ha="right")
    ax.set(title="On the map of pitch: a rushing sound", xlabel="pitch (Hz)", ylabel="loudness per Hz (dB)", ylim=(-24, 3))
    ax.legend(fontsize=8, frameon=False, loc="lower left")
    ax = axes[1, 0]
    years = np.exp(t * folds[2][1]) * DAY / 365.25
    ax.plot(100 * t, years, color="#00a888", lw=2.2)
    ax.axhline(1, color="#c2c2c2", lw=1, ls="--")
    ax.text(2, 1.8, f"{100 * y1:.0f} % of the review is the last year", fontsize=8, color="#666666")
    ax.set(title="On the map of the past: a life run backwards", xlabel="share of the front's crossing (%)",
           ylabel="how long ago (years)", xlim=(0, 100), ylim=(0, 52))
    ax = axes[1, 1]
    means = [np.mean([x[0] for x in runs[name]]) for name, _, _ in cases]
    ax.barh([2, 1, 0], means, height=0.5, color=["#8a8a8a", "#6a4ce2", "#6a4ce2"])
    for y, m in zip([2, 1, 0], means):
        ax.text(m + 0.06, y, f"{m:.1f}", va="center", fontsize=9)
    ax.set_yticks([2, 1, 0], ["senses on", "senses gone,\ngain unchanged", "senses gone,\ngain up 20 times"], fontsize=9)
    ax.set(title="Senses lost: memories start playing by themselves", xlabel="different scenes recalled, of 12 stored (simulated)",
           xlim=(0, 4))
    for a in axes.flat:
        a.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
