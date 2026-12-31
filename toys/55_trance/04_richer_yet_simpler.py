"""Level 4 - a richer trance with a simpler brain signal.
Status: [Contested].

Lempel-Ziv variety counts how many different patterns a signal holds. It is
often used as a stand-in for how rich experience is. In 27 people the trance
reports were about three times as long as the resting ones, while the variety
of the signal fell overall and its background spectrum became flatter. The toy
makes signals with a chosen background steepness and a chosen share of a steady
10 Hz rhythm and measures their variety, to see what could make it fall while
the background flattens. The right panel lists what the variety did across
ways of changing the mind, beside what people said about the content.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402
from scipy.signal import hilbert  # noqa: E402

BLUE, ORANGE, GREY = "#257de0", "#f47230", "0.6"
RATE, SECONDS = 250, 12
WORDS = {"rest": 0.27, "imagining a trance": 0.55, "trance": 0.79}   # report length as a share of the person's longest, Vanhaudenhuyse 2024
STATES = [("psychedelic drugs", 1, "richer"), ("fast breathing", 1, "richer"), ("meditation, monks", 1, "not asked"),
          ("deep absorption, 1 person", 1, "emptier"), ("self-started trance", -1, "richer"), ("shamanic drumming (gamma)", -1, "richer")]


def signal(gen, slope, share):
    """Noise with power falling as 1/f^slope from 1 to 45 Hz, plus a wandering 10 Hz rhythm holding `share` of the variance."""
    n = RATE * SECONDS
    f = np.fft.rfftfreq(n, 1 / RATE)
    amp = np.zeros_like(f)
    band = (f >= 1) & (f <= 45)
    amp[band] = f[band] ** (-slope / 2)
    x = np.fft.irfft(amp * np.exp(2j * np.pi * gen.random(f.size)), n)
    phase = np.cumsum(2 * np.pi * (10 + gen.normal(0, 4, n)) / RATE)
    r = np.sin(phase)
    return np.sqrt(1 - share) * x / x.std() + np.sqrt(share) * r / r.std()


def variety(x, gen):
    """Lempel-Ziv phrases in the envelope cut at its mean, over the count for the same symbols shuffled."""
    s = (np.abs(hilbert(x)) > np.abs(hilbert(x)).mean()).astype("U1")

    def phrases(sym):
        seen, w = set(), ""
        for ch in sym:
            w += ch
            if w not in seen:
                seen.add(w)
                w = ""
        return len(seen)

    s = np.where(s == "T", "1", "0")
    return phrases(s) / phrases(gen.permutation(s))


def main(quick=False):
    reps = 6 if quick else 60
    slopes, shares = np.array([0.8, 1.0, 1.2, 1.4, 1.6]), (0.0, 0.3, 0.6)
    Z = np.zeros((len(shares), len(slopes)))
    for i, sh in enumerate(shares):
        for j, b in enumerate(slopes):
            g = rng(100 + 10 * i + j)
            Z[i, j] = np.mean([variety(signal(g, b, sh), g) for _ in range(reps)])
    print("VARIETY OF MADE-UP SIGNALS (shuffled signal = 1)")
    print("  background steepness        " + "  ".join(f"{b:.1f}" for b in slopes))
    for sh, row in zip(shares, Z):
        print(f"  10 Hz rhythm {100 * sh:3.0f} % of power   " + "  ".join(f"{v:.3f}" for v in row))
    j1, j0 = 2, 1
    print(f"  flattening the background from 1.2 to 1.0 changes variety from {Z[0, j1]:.3f} to {Z[0, j0]:.3f} with no rhythm")
    print(f"  the same flattening with a strong rhythm appearing (0 to 60 %) takes it from {Z[0, j1]:.3f} to {Z[2, j0]:.3f}")
    print(f"REPORT LENGTH: trance {WORDS['trance']:.2f} against rest {WORDS['rest']:.2f}, {WORDS['trance'] / WORDS['rest']:.1f} times as long; imagining a trance {WORDS['imagining a trance']:.2f}")
    against = [s for s, v, c in STATES if (v < 0 and c == "richer") or (v > 0 and c == "emptier")]
    fit = [s for s, v, c in STATES if v > 0 and c == "richer"]
    print(f"VARIETY AS A GAUGE OF RICHNESS: fits {len(fit)} ({', '.join(fit)}), fails {len(against)} ({', '.join(against)})")

    fig, ax = plt.subplots(1, 2, figsize=(14, 5.8), gridspec_kw={"width_ratios": [1, 1.1]})
    a = ax[0]
    for row, sh, col in zip(Z, shares, (BLUE, GREY, ORANGE)):
        a.plot(slopes, row, "o-", color=col, lw=2.4)
        a.text(0.77, row[0], f"{100 * sh:.0f} % rhythm" if sh else "no rhythm", color=col, fontsize=11, va="center", ha="left")
    a.annotate("", xy=(1.0, Z[2, 1]), xytext=(1.2, Z[0, 2]), arrowprops=dict(arrowstyle="->", color="0.25", lw=1.6))
    a.text(0.95, 0.612, "arrow: a flatter background\nplus a strong rhythm,\nand variety falls", fontsize=10.5, va="center", color="0.25")
    a.set(xlim=(1.7, 0.42), xticks=slopes, xlabel="steepness of the background (flatter to the right)", ylabel="variety of the signal")
    a.set_title("What could make the variety fall", fontsize=12.5, loc="left")
    b = ax[1]
    for i, (name, v, c) in enumerate(STATES):
        ok = v > 0 and c == "richer"
        col = GREY if c == "not asked" else (BLUE if ok else ORANGE)
        b.text(0, i, "\u25b2" if v > 0 else "\u25bc", ha="center", va="center", fontsize=22, color=col)
        b.text(1, i, c, ha="center", va="center", fontsize=12, color=col)
        b.text(1.75, i, {True: "fits", False: "does not fit"}[ok] if c != "not asked" else "", va="center", fontsize=11, color=col)
    b.set_yticks(range(len(STATES)), [s[0] for s in STATES], fontsize=11.5)
    b.set_xticks([0, 1], ["variety of\nthe signal", "what people say\nabout the content"], fontsize=11)
    b.xaxis.tick_top()
    b.tick_params(length=0)
    b.set(xlim=(-0.5, 2.6), ylim=(len(STATES) - 0.4, -0.6))
    b.spines[:].set_visible(False)
    a.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
