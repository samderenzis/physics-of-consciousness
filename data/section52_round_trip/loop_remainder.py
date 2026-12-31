"""Shared measure for the round-trip proposal: the part of a triangle's phase that no private delay explains."""
import numpy as np
from itertools import combinations

CH12 = "F7 Fz F8 T7 C3 C4 T8 P7 Pz P8 O1 O2".split()
BANDS = {"theta": (4, 8), "alpha": (8, 13), "beta": (13, 30)}


def windows(x, fs=250.0, sec=2.0):
    """Half-overlapping Hann windows; returns spectra (window, channel, frequency), start times, peaks."""
    n = int(sec * fs)
    starts = np.arange(0, x.shape[1] - n + 1, n // 2)
    seg = np.stack([x[:, s:s + n] for s in starts])
    seg = seg - seg.mean(-1, keepdims=True)
    peak = np.abs(seg).max(-1)
    return np.fft.rfft(seg * np.hanning(n), axis=-1), starts / fs, peak, np.fft.rfftfreq(n, 1 / fs)


def coherency(F):
    """Complex coherency (frequency, channel, channel) from spectra (window, channel, frequency)."""
    S = np.einsum("wif,wjf->fij", F, F.conj())
    d = np.sqrt(np.einsum("fii->fi", S).real)
    return S / (d[:, :, None] * d[:, None, :])


def remainder(FA, FB, freqs, bands=BANDS):
    """R per band from two independent halves. Zero for any per-place delay, and for noise on average."""
    CA, CB = coherency(FA), coherency(FB)
    tri = np.array(list(combinations(range(CA.shape[1]), 3)))
    a, b, c = tri.T
    TA = CA[:, a, b] * CA[:, b, c] * CA[:, c, a]
    TB = CB[:, a, b] * CB[:, b, c] * CB[:, c, a]
    out = {}
    for name, (lo, hi) in bands.items():
        k = (freqs >= lo) & (freqs < hi)
        q = (TA[k].imag * TB[k].imag).sum() / (np.abs(TA[k]) * np.abs(TB[k])).sum()
        out[name] = np.sign(q) * np.sqrt(abs(q))
    out["all"] = np.mean([out[b_] for b_ in bands])
    return out
