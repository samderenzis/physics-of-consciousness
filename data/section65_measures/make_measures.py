"""Reads the recordings and writes measures.tsv, the table that toys 65.2 to 65.4 use. Not run by the build.

The recordings are OpenNeuro ds005620 (Bajwa and others, repeated awakenings under propofol
sedation, CC BY 4.0). The first 30 s of each file was brought from 5,000 Hz down to 250 Hz and
saved as one .npy per person and level, channels by time. Give the folder that holds them:

    python data/section65_measures/make_measures.py FOLDER

The last three channels of the montage (VEOG, HEOG, EMG) are dropped, which leaves 62 scalp
channels in a back-to-front order, so a run of neighbours is a patch of scalp.
"""
import os
import sys
import zlib

import numpy as np
from scipy.signal import butter, hilbert, sosfiltfilt

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = sys.argv[1]
FS = 250.0
LEVELS = ("awake", "sed", "sed2")
PEOPLE = ("1010", "1016", "1022", "1024", "1033", "1045", "1046", "1054", "1055", "1057", "1060", "1061")
SIZES, SUBSETS, SAMPLES = (4, 8, 16, 32, 62), 20, 2500
PATCHES, PLACES = tuple(range(2, 33, 2)), 12


def rng(offset=0):
    return np.random.default_rng(offset)


def load(sub, level, lo=1.0, hi=45.0):
    """Band-passed scalp channels for one person and level, as channels x time, in tenths of a microvolt."""
    rows = open(os.path.join(HERE, "channels.tsv"), encoding="utf-8-sig").read().splitlines()[1:]
    n = sum(r.split("\t")[0] not in ("VEOG", "HEOG", "EMG") for r in rows)
    x = np.load(os.path.join(FOLDER, f"{sub}_{level}.npy"))[:n]
    sos = butter(4, [lo / (FS / 2), hi / (FS / 2)], btype="bandpass", output="sos")
    return np.asarray(sosfiltfilt(sos, x, axis=1), dtype=float)


def lag1(x):
    """Lag-1 autocorrelation of every row."""
    z = x - x.mean(axis=1, keepdims=True)
    num = (z[:, 1:] * z[:, :-1]).sum(axis=1)
    den = (z * z).sum(axis=1)
    return num / np.where(den == 0, np.nan, den)


def envelope(x):
    """Amplitude envelope of every row, from the analytic signal."""
    return np.abs(hilbert(x, axis=1))


def whiten(x, order=2):
    """Remove an AR(order) fit from every row, so the leftover is what the fit missed."""
    out = np.empty((x.shape[0], x.shape[1] - order))
    for i, row in enumerate(x):
        lags = np.column_stack([row[order - k - 1: -k - 1] for k in range(order)])
        coef, *_ = np.linalg.lstsq(lags, row[order:], rcond=None)
        out[i] = row[order:] - lags @ coef
    return out


def packed_length(bits):
    """Length in bytes of the bit sequence after deflate packing, at its highest setting.

    This stands in for Lempel-Ziv complexity, which is what deflate's first stage computes.
    A straight LZ76 count in Python takes minutes on a sequence of this length, and the two
    agree closely enough for a comparison between conditions, which is all that is asked of
    it here. The value is in bytes and is not normalised.
    """
    packed = np.packbits(bits.astype(np.uint8)).tobytes()
    return len(zlib.compress(packed, 9))


def lzc(x, rng_shuffle=None):
    """Normalised packed length of a channels x time block, binarised by each row's mean envelope.

    Columns are read in time order, every channel at one instant before the next instant,
    which is the usual way this measure is taken on multi-channel recordings. The value is
    divided by the complexity of the same bits shuffled, so 1 means as complex as noise.
    """
    env = envelope(x)
    bits = (env > env.mean(axis=1, keepdims=True)).astype(np.uint8)
    flat = bits.T.reshape(-1)
    raw = packed_length(flat)
    if rng_shuffle is None:
        return float(raw)
    shuf = flat.copy()
    rng_shuffle.shuffle(shuf)
    return float(raw) / float(packed_length(shuf))


def shrunk_correlation(x, lam=0.01):
    """Correlation matrix of the channels, pulled slightly towards the identity.

    Some sedated recordings have channels that are almost a copy of their neighbours, which
    makes the plain matrix singular and its log-determinant meaningless. Pulling it towards
    the identity by lam fixes that and costs a little of the measured information.
    """
    sd = x.std(axis=1, keepdims=True)
    sd[sd == 0] = 1.0
    z = (x - x.mean(axis=1, keepdims=True)) / sd
    c = np.cov(z)
    return (1.0 - lam) * c + lam * np.eye(c.shape[0])


def gaussian_mi(cov, idx_a, idx_b):
    """Mutual information in nats between two sets of channels, from their covariance."""
    a = np.ix_(idx_a, idx_a)
    b = np.ix_(idx_b, idx_b)
    both = np.ix_(np.concatenate([idx_a, idx_b]), np.concatenate([idx_a, idx_b]))
    _, la = np.linalg.slogdet(cov[a])
    _, lb = np.linalg.slogdet(cov[b])
    _, lab = np.linalg.slogdet(cov[both])
    return 0.5 * (la + lb - lab)


def phase_randomise(x, generator):
    """Same spectrum in every channel, independent random phases, so coupling is gone."""
    f = np.fft.rfft(x, axis=1)
    phases = generator.uniform(0, 2 * np.pi, size=f.shape)
    phases[:, 0] = 0.0
    out = np.fft.irfft(np.abs(f) * np.exp(1j * phases), n=x.shape[1], axis=1)
    return out


def gap_curve(sub, generator):
    """The index at each size for awake and sedated, and for spectrum-matched surrogates.

    The index rises with the number of channels whatever the recording says, because more
    channels make each instant's pattern longer and so less repetitive. The surrogate has
    every channel's spectrum and no coupling between channels, so it carries that rise and
    nothing else.
    """
    xs = {lv: load(sub, lv)[:, :SAMPLES] for lv in ("awake", "sed")}
    sur = {lv: phase_randomise(x, generator) for lv, x in xs.items()}
    n_ch = xs["awake"].shape[0]
    out = {lv: np.zeros(len(SIZES)) for lv in xs}
    out_s = {lv: np.zeros(len(SIZES)) for lv in xs}
    for j, size in enumerate(SIZES):
        picks = [generator.choice(n_ch, size=size, replace=False)
                 for _ in range(1 if size >= n_ch else SUBSETS)]
        for lv in xs:
            out[lv][j] = np.mean([lzc(xs[lv][p], rng_shuffle=rng(7)) for p in picks])
            out_s[lv][j] = np.mean([lzc(sur[lv][p], rng_shuffle=rng(7)) for p in picks])
    return out["awake"], out["sed"], out_s["awake"], out_s["sed"]


def mi_curve(x):
    """Mutual information between a run of neighbouring channels and all the re

    Taken from the correlation matrix, pulled 1 % towards the identity so that near-copied
    channels cannot make it singular.
    """
    cov = shrunk_correlation(x)
    n_ch = cov.shape[0]
    out = np.zeros(len(PATCHES))
    for j, r in enumerate(PATCHES):
        starts = np.linspace(0, n_ch - r, min(PLACES, n_ch - r + 1)).astype(int)
        vals = []
        for s in starts:
            region = np.arange(s, s + r)
            rest = np.setdiff1d(np.arange(n_ch), region)
            vals.append(gaussian_mi(cov, region, rest))
        out[j] = float(np.mean(vals))
    return out


def main():
    out = open(os.path.join(HERE, "measures.tsv"), "w", encoding="utf-8")
    print("measure\tperson\tlevel\tsize\tvalue", file=out)

    def put(measure, sub, level, size, value):
        print(f"{measure}\t{sub}\t{level}\t{size}\t{value:.6g}", file=out)
    for sub in PEOPLE:
        for lv in LEVELS:
            x = load(sub, lv)
            put("lag1", sub, lv, 0, np.nanmedian(lag1(x)))
            put("variance", sub, lv, 0, np.nanmedian(np.var(x, axis=1)))
            put("lag1_envelope", sub, lv, 0, np.nanmedian(lag1(envelope(x))))
            put("lag1_after_fit", sub, lv, 0, np.nanmedian(lag1(whiten(x))))
            for r, v in zip(PATCHES, mi_curve(x)):
                put("shared", sub, lv, r, v)
    generator = rng(11)
    for sub in PEOPLE:
        for r, v in zip(PATCHES, mi_curve(phase_randomise(load(sub, "awake"), generator))):
            put("shared_unlinked", sub, "awake", r, v)
    generator = rng(31)
    for sub in PEOPLE:
        awake, sed, sur_a, sur_s = gap_curve(sub, generator)
        for j, size in enumerate(SIZES):
            put("index", sub, "awake", size, awake[j])
            put("index", sub, "sed", size, sed[j])
            put("index_unlinked", sub, "awake", size, sur_a[j])
            put("index_unlinked", sub, "sed", size, sur_s[j])
    out.close()


if __name__ == "__main__":
    main()
