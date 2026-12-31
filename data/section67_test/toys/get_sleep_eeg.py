"""Fetch the last 30 s of every recording in the Siclari serial-awakening set.
Usage: get_sleep_eeg.py <clone of nemarDatasets/nm001100> <cache folder>
Opens no labels."""
import sys, os, glob, subprocess
from concurrent.futures import ThreadPoolExecutor
import numpy as np
src, out = sys.argv[1:3]
BASE = "https://nemar.s3.us-east-2.amazonaws.com/nm001100/objects/"
def fetch(url, a, b):
    for _ in range(4):
        r = subprocess.run(["curl", "-sS", "-f", "-m", "300", "-r", f"{a}-{b}", url], capture_output=True)
        if r.returncode == 0 and len(r.stdout) == b - a + 1: return r.stdout
    raise RuntimeError(r.stderr[:200])
def one(f):
    name = os.path.basename(f).replace("_eeg.edf", "")
    dst = os.path.join(out, name + ".npz")
    if os.path.exists(dst): return "have"
    p = os.path.realpath(f) if os.path.islink(f) else open(f).read().strip()
    url = BASE + os.path.basename(p)
    h = fetch(url, 0, 255); hb = int(h[184:192]); nrec = int(h[236:244]); dur = float(h[244:252]); ns = int(h[252:256])
    H = fetch(url, 256, hb - 1)
    def col(start, w): return [H[start*ns + i*w:start*ns + (i+1)*w].decode().strip() for i in range(ns)]
    lab = col(0, 16); pmin = np.array(col(104, 8), float); pmax = np.array(col(112, 8), float)
    dmin = np.array(col(120, 8), float); dmax = np.array(col(128, 8), float); spr = np.array(col(216, 8), int)
    rb = int(spr.sum()) * 2; k = int(round(30 / dur)); a = hb + (nrec - k) * rb
    raw = np.frombuffer(fetch(url, a, a + k * rb - 1), "<i2").reshape(k, -1)
    off = np.r_[0, np.cumsum(spr)]; n0 = np.bincount(spr).argmax()
    keep = [i for i in range(ns) if spr[i] == n0]
    x = np.stack([(raw[:, off[i]:off[i+1]].reshape(-1) - dmin[i]) * (pmax[i]-pmin[i])/(dmax[i]-dmin[i]) + pmin[i] for i in keep])
    np.savez(dst, x=x.astype("f4"), ch=[lab[i] for i in keep], fs=n0/dur, nrec=nrec, dur=dur); return "ok"
fs = sorted(glob.glob(src + "/sub-*/eeg/*_eeg.edf"))
with ThreadPoolExecutor(6) as ex:
    for i, r in enumerate(ex.map(one, fs)):
        if i % 40 == 0: print(i, r, flush=True)
print("done", len(fs))
