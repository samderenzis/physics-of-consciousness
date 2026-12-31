"""Closure-phase remainder, awake against sedated, OpenNeuro ds005620. Rule fixed in fixed-before-data.md.

Run get_recordings.py first. The two tables written here are the ones kept one folder up as
section52_round_trip_first.tsv and section52_round_trip_second.tsv.
"""
import os, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
EEG = sys.argv[1] if len(sys.argv) > 1 else "/tmp/eeg"
from loop_remainder import CH12, windows, remainder, coherency, BANDS
S = "1010 1016 1017 1022 1024 1033 1036 1045 1046 1054 1055 1057 1060 1061 1062 1064 1067 1068 1071 1074".split()

def load(s, c):
    z = np.load(f"{EEG}/{s}_{c}.npz"); names = list(z["names"]); x = z["x"].astype(float)
    eeg = [i for i, n in enumerate(names) if n not in ("VEOG", "HEOG", "EMG", "EOG")]
    x, names = x[eeg], [names[i] for i in eeg]
    x = x - np.median(x, 1, keepdims=True)
    sd = 1.4826 * np.median(np.abs(np.diff(x, axis=1)), 1); sd2 = 1.4826 * np.median(np.abs(x), 1)
    bad = (sd2 > 5 * np.median(sd2)) | (sd2 < 0.1 * np.median(sd2)) | (sd > 5 * np.median(sd))
    x = x - x[~bad].mean(0)
    pick = [names.index(n) for n in CH12]
    return x[pick], [CH12[i] for i, p in enumerate(pick) if bad[p]], int(bad.sum())

def halves(x):
    F, t, peak, f = windows(x)
    sd = 1.4826 * np.median(np.abs(x - np.median(x, 1, keepdims=True)), 1)
    ok = (peak < 6 * sd).all(1)
    h = (t // 10).astype(int) % 2
    return F, f, np.flatnonzero(ok & (h == 0)), np.flatnonzero(ok & (h == 1))

def one(arg):
    s, ca, cb = arg
    d = {"awake": load(s, ca), "sed": load(s, cb)}
    H = {c: halves(d[c][0]) for c in d}
    n = min(min(len(H[c][2]), len(H[c][3])) for c in H)
    row = {"person": s, "windows": 2 * n}
    for c in H:
        F, f, A, B = H[c]
        r = remainder(F[A[:n]], F[B[:n]], f)
        C = coherency(F[np.r_[A[:n], B[:n]]]); iu = np.triu_indices(12, 1)
        for b in ("theta", "alpha", "beta", "all"): row[f"R_{b}_{c}"] = r[b]
        k = (f >= 4) & (f < 30); row[f"coh_{c}"] = np.abs(C[k][:, iu[0], iu[1]]).mean()
        row[f"bad_{c}"] = "+".join(d[c][1]) or "-"; row[f"nbad_{c}"] = d[c][2]
    return row

def main(ca, cb, out):
    with ProcessPoolExecutor(4) as ex: rows = list(ex.map(one, [(s, ca, cb) for s in S if os.path.exists(f"{EEG}/{s}_{ca}.npz") and os.path.exists(f"{EEG}/{s}_{cb}.npz")]))
    keys = list(rows[0])
    with open(os.path.join(HERE, out), "w") as g:
        g.write("\t".join(keys) + "\n")
        for r in rows: g.write("\t".join(f"{r[k]:.4f}" if isinstance(r[k], float) else str(r[k]) for k in keys) + "\n")

if __name__ == "__main__":
    main("awake", "sed", "first.tsv")
    main("eo", "sed2nd", "second.tsv")
