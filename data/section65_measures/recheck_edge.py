"""Second reading of the edge test in section 65: neighbours against channels picked at random.

Not run by the build. The numbers it gives stand in toy 65.4.

    python data/section65_measures/recheck_edge.py FOLDER_FOR_RECORDINGS

Fetches the first 30 s of the awake recordings (OpenNeuro ds005620, CC BY 4.0; about 40 MB a person,
kept as 250 Hz .npy files) unless they are there already, then prints for each of the twelve people the
exponent for runs of neighbouring channels and for channels in random order (mean of 20 orders).
"""
import importlib.util
import os
import re
import sys
import urllib.request

import numpy as np
from scipy.signal import decimate

BASE = "https://s3.amazonaws.com/openneuro.org/ds005620/"
TOOLS, FOLDER = os.path.dirname(os.path.abspath(__file__)), sys.argv[1]
spec = importlib.util.spec_from_file_location("make_measures", os.path.join(TOOLS, "make_measures.py"))
mm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mm)


def fetch(person):
    """The first 30 s, awake with eyes closed, brought from 5,000 Hz to 250 Hz."""
    path = os.path.join(FOLDER, f"{person}_awake.npy")
    if os.path.exists(path):
        return
    stem = f"{BASE}sub-{person}/eeg/sub-{person}_task-awake_acq-EC_eeg"
    head = urllib.request.urlopen(stem + ".vhdr", timeout=60).read().decode("utf8", "replace")
    n_ch = int(re.search(r"NumberOfChannels=(\d+)", head)[1])
    want = {"Range": f"bytes=0-{150000 * n_ch * 4 - 1}"}
    raw = urllib.request.urlopen(urllib.request.Request(stem + ".eeg", headers=want), timeout=300).read()
    x = np.frombuffer(raw, "<f4").reshape(-1, n_ch).T.astype(float)
    np.save(path, decimate(decimate(x, 10, ftype="fir", axis=1), 2, ftype="fir", axis=1))


def exponent(shared):
    return np.polyfit(np.log(mm.PATCHES), np.log(shared), 1)[0]


def curve(cov, order):
    """Information shared with the rest, for runs of channels taken in the given order."""
    c, every = cov[np.ix_(order, order)], np.arange(len(order))
    return np.array([np.mean([mm.gaussian_mi(c, every[s:s + r], np.delete(every, np.s_[s:s + r]))
                              for s in np.linspace(0, len(order) - r, mm.PLACES).astype(int)]) for r in mm.PATCHES])


if __name__ == "__main__":
    g, near, far = np.random.default_rng(3), [], []
    for person in mm.PEOPLE:
        fetch(person)
        cov = mm.shrunk_correlation(mm.load(person, "awake"))
        near.append(exponent(curve(cov, np.arange(len(cov)))))
        far.append(exponent(np.mean([curve(cov, g.permutation(len(cov))) for _ in range(20)], axis=0)))
        print(f"{person}  neighbours {near[-1]:.3f}  scattered {far[-1]:.3f}")
    print(f"middle  neighbours {np.median(near):.3f}  scattered {np.median(far):.3f}  "
          f"neighbours lower in {sum(a < b for a, b in zip(near, far))} of {len(near)}")
