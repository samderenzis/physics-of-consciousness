"""Tests T2 and T3. Usage: python wordle_tests.py tweets.csv   (the public posts: github.com/arushi2527/Wordle-Tweet-Data-Analysis,
a copy of the Kaggle set 'wordle-tweets'). Reads puzzle, time, score. Account names are used only to keep one post a person a puzzle,
and nothing about any person is written out. Writes wordle_tide.tsv and wordle_later.tsv beside this file."""
import csv, re, sys, os, datetime as dt
from concurrent.futures import ProcessPoolExecutor
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))


def load(path):
    rows = []
    for r in csv.DictReader(open(path, newline="", encoding="utf-8")):
        m = re.search(r"Wordle\s+(\d+)\s+([1-6X])/6", r["tweet_text"])
        if m and int(m[1]) == int(r["wordle_id"]):
            rows.append((int(m[1]), dt.datetime.fromisoformat(r["tweet_date"]).timestamp(), 7 if m[2] == "X" else int(m[2]), r["tweet_username"]))
    rows.sort(key=lambda x: x[1])
    seen, keep = set(), []
    for w, t, s, u in rows:
        if (w, u) not in seen:
            seen.add((w, u)); keep.append((w, t, s))
    a = np.array(keep); o = np.lexsort((a[:, 1], a[:, 0]))
    return a[o, 0].astype(int), a[o, 1], a[o, 2]


def residual(W, T, S):
    R = np.full(len(S), np.nan)
    for w in np.unique(W):
        i = np.where(W == w)[0]; t, s = T[i], S[i]; c = np.r_[0, np.cumsum(s)]
        lo, hi = np.searchsorted(t, t - 900), np.searchsorted(t, t + 900, "right"); k = hi - lo; ok = k >= 60
        R[i[ok]] = s[ok] - ((c[hi] - c[lo]) - s)[ok] / (k[ok] - 1)
    return R


def alike(W, T, R, a, b):
    """How alike two strangers' scores are when they posted between a and b seconds apart, same puzzle."""
    num = m = 0.
    for w in np.unique(W):
        i = np.where(W == w)[0]; t, r = T[i], R[i]; c = np.r_[0, np.cumsum(r)]
        lo = np.searchsorted(t, t + a) if a > 0 else np.arange(len(t)) + 1
        hi = np.maximum(np.searchsorted(t, t + b), lo)
        num += (r * (c[hi] - c[lo])).sum(); m += (hi - lo).sum()
    return num / m / R.var()


def shuffles(args):
    W, T, R, seed, n = args
    g = np.random.default_rng(seed); key = W * 10**7 + (T // 900).astype(int) % 10**7; order = np.argsort(key, kind="stable"); D = []
    for _ in range(n):
        r = np.empty_like(R); r[order] = R[np.lexsort((g.random(len(R)), key))]
        D.append(alike(W, T, r, 0, 60) - alike(W, T, r, 600, 1200))
    return D


def planted(args):
    """Add a made-up tide: the same nudge for everyone who posts within the same stretch of `span` seconds."""
    W, T, S, seed, size, span = args
    g = np.random.default_rng(seed); u, inv = np.unique((T // span).astype(int), return_inverse=True)
    x = S + size * g.normal(size=len(u))[inv]; R = residual(W, T, x); ok = ~np.isnan(R)
    return alike(W[ok], T[ok], R[ok], 0, 60) - alike(W[ok], T[ok], R[ok], 600, 1200)


if __name__ == "__main__":
    W, T, S = load(sys.argv[1]); R = residual(W, T, S); ok = ~np.isnan(R); w, t, r = W[ok], T[ok], R[ok]
    with ProcessPoolExecutor(4) as ex:
        D = np.array(sum(ex.map(shuffles, [(w, t, r, k, 100) for k in range(4)]), []))
        jobs = [(W, T, S, k, size, span) for span in (60, 300) for size in (.02, .03, .05, .1) for k in range(6)]
        P = np.array(list(ex.map(planted, jobs))).reshape(2, 4, 6)
    near, far = alike(w, t, r, 0, 60), alike(w, t, r, 600, 1200); d = near - far
    half = [alike(w[h], t[h], r[h], 0, 60) - alike(w[h], t[h], r[h], 600, 1200) for h in (w % 2 == 1, w % 2 == 0)]
    with open(os.path.join(HERE, "wordle_tide.tsv"), "w") as f:
        print("what\tvalue", file=f)
        for k, v in dict(posts=len(r), sd=r.std(), difference=d, odd=half[0], even=half[1], shuffled_mean=D.mean(), shuffled_sd=D.std(),
                         p=(np.sum(D >= d) + 1) / (len(D) + 1), upper95=d - D.mean() + 1.645 * D.std(), passline=D.mean() + 2.326 * D.std()).items():
            print(f"{k}\t{v:.6g}", file=f)
        for a, b in ((0, 5), (5, 15), (15, 60), (60, 120), (120, 300), (300, 600), (600, 1200)):
            print(f"lag_{a}_{b}\t{alike(w, t, r, a, b):.6g}", file=f)
        for i, span in enumerate((60, 300)):
            for j, size in enumerate((.02, .03, .05, .1)):
                print(f"planted_{span}s_{size}\t{P[i, j].mean():.6g}", file=f)
    rows = []
    for x in np.unique(W):
        i = np.where(W == x)[0]; tt, s = T[i], S[i]; h = (tt // 3600).astype(int); u, c = np.unique(h, return_counts=True); busy = u[c >= 50]
        if not len(busy): continue
        info = []
        for b in np.split(busy, np.where(np.diff(busy) > 3)[0] + 1):
            m = (h >= b[0]) & (h <= b[-1])
            if m.sum() >= 300: info.append((tt[m].mean(), s[m].mean(), s[m].std() / m.sum()**.5, m.sum()))
        if len(info) >= 2 and info[-1][0] - info[0][0] >= 8 * 3600:
            A, B = info[0], info[-1]
            z = (dt.datetime(2021, 6, 19, tzinfo=dt.timezone.utc) + dt.timedelta(days=int(x))).timestamp()
            rows.append((x, (A[0] - z) / 3600, (B[0] - z) / 3600, A[1], B[1], B[1] - A[1], (A[2]**2 + B[2]**2)**.5, A[3], B[3]))
    with open(os.path.join(HERE, "wordle_later.tsv"), "w") as f:
        print("puzzle\tearly_hour_utc\tlate_hour_utc\tearly_mean\tlate_mean\tchange\terror\tearly_posts\tlate_posts", file=f)
        for q in rows: print("\t".join(f"{v:.4g}" if isinstance(v, float) else str(int(v)) for v in q), file=f)
