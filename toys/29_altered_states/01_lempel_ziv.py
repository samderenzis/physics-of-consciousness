"""Level 1 - Lempel-Ziv complexity of signals from four brain states.
Status: [Established] (labels as in the README's label table).

Schartner et al. (2017) found that the Lempel-Ziv complexity of MEG signals
rises under psilocybin, ketamine and LSD, above normal waking, while sleep and
anaesthesia lower it (Casali et al. 2013 use a related measure, PCI). The
recipe: take each channel's amplitude envelope (Hilbert transform), binarise
it at its median, and count the distinct phrases the LZ76 parser finds
(Kaspar and Schuster 1987), normalised by n / log2(n). Here four signal
generators stand in for the states, differing in spectral slope (1/f^alpha
with alpha 2.4, 2.0, 1.4 and 1.0) and in a 1 Hz slow oscillation present
only in anaesthesia and NREM sleep. Complexity is computed per channel, as
in Schartner's single-channel measure. The ordering is built into the
generators; what the toy shows is that the measure reads it back out, and
how large the gaps are.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

FS = 250


def hilbert_envelope(x):
    n = x.size
    X = np.fft.fft(x)
    h = np.zeros(n)
    h[0] = 1
    if n % 2 == 0:
        h[n // 2] = 1
        h[1:n // 2] = 2
    else:
        h[1:(n + 1) // 2] = 2
    return np.abs(np.fft.ifft(X * h))


def lz76(s):
    """Kaspar-Schuster count of LZ76 phrases in a 0/1 sequence."""
    n = len(s)
    c, l, i, k, kmax = 1, 1, 0, 1, 1
    while True:
        if s[i + k - 1] == s[l + k - 1]:
            k += 1
            if l + k > n:
                c += 1
                break
        else:
            kmax = max(k, kmax)
            i += 1
            if i == l:
                c += 1
                l += kmax
                if l + 1 > n:
                    break
                i, k, kmax = 0, 1, 1
            else:
                k = 1
    return c


def lz_norm(x):
    env = hilbert_envelope(x - x.mean())
    b = (env > np.median(env)).astype(int).tolist()
    n = len(b)
    return lz76(b) / (n / np.log2(n))


def coloured(n, alpha, g):
    """Noise with power spectrum 1/f^alpha."""
    f = np.fft.rfftfreq(n, 1 / FS)
    f[0] = f[1]
    spec = g.normal(size=f.size) + 1j * g.normal(size=f.size)
    x = np.fft.irfft(spec / f ** (alpha / 2), n)
    return x / x.std()


def generate(state, n_ch, n, g):
    t = np.arange(n) / FS
    shared = {"anaesthesia": 0.95, "NREM sleep": 0.7, "waking": 0.3, "psychedelic": 0.15}[state]
    alpha = {"anaesthesia": 2.4, "NREM sleep": 2.0, "waking": 1.4, "psychedelic": 1.0}[state]
    common = coloured(n, alpha, g)
    if state in ("anaesthesia", "NREM sleep"):
        common = common + 2.0 * np.sin(2 * np.pi * 1.0 * t)          # slow oscillation
    common /= common.std()
    out = []
    for _ in range(n_ch):
        own = coloured(n, alpha, g)
        out.append(np.sqrt(shared) * common + np.sqrt(1 - shared) * own)
    return np.array(out)


STATES = ["anaesthesia", "NREM sleep", "waking", "psychedelic"]


def main(quick=False):
    g = rng(2901)
    print(f"check: LZ of a random 0/1 string of length 2000, normalised: "
          f"{lz76(g.integers(0, 2, 2000).tolist()) / (2000 / np.log2(2000)):.2f} (should be close to 1)")
    n_ch, n = (4, 1000) if quick else (8, 2500)
    vals = {}
    for s in STATES:
        reps = [np.mean([lz_norm(ch) for ch in generate(s, n_ch, n, g)]) for _ in range(3 if quick else 10)]
        vals[s] = reps
        print(f"{s:12s}: mean normalised LZ complexity {np.mean(reps):.3f} (sd over runs {np.std(reps):.3f})")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.bar(STATES, [np.mean(vals[s]) for s in STATES], yerr=[np.std(vals[s]) for s in STATES],
           color=["tab:gray", "tab:blue", "tab:green", "tab:purple"])
    ax.set(ylabel="normalised LZ complexity", title="Lempel-Ziv complexity reads back the built-in ordering")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
