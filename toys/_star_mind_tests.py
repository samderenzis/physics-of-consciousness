"""The tests of data/section54_fixed_tests.md, one function each, shared by the toys of section 54.

Every star gets the same events and noise.
"""
from scipy.stats import spearmanr

from _common import np
from _star_mind import (Body, N, Star, auc, effort, energy, hushed, life, rng, shake)

WARM = 400
NAMES = [0, 1, 2, 3, 4, 5, "busy", "borrowed", "timer", "habit", "dull"]
SAY = {0: "0 plain", 1: "1 senses", 2: "2 remembers", 3: "3 has a picture", 4: "4 uses the picture",
       5: "5 checks the picture", "busy": "busy, no picture", "borrowed": "borrowed picture",
       "timer": "timer trick", "habit": "practised habit", "dull": "dull (more friction)"}


def build(star, name):
    """(body, mind) for one kind of star."""
    if name == "borrowed":
        other = Star(star.seed + 50, star.body.s, tune_reflex=False)
        return star.body, star.mind(4, other.pic)
    if name == "dull":
        b = Body(star.seed, star.body.s)
        return b, None                                  # friction is set in dull_body()
    return star.body, star.mind(name)


def dull_body(star, target, seed=401):
    """Star 0 with friction raised until it is as calm as star 4 in a normal life."""
    lo, hi = 0.0, np.log(300)
    for _ in range(12):
        mid = (lo + hi) / 2
        b = Body(star.seed, star.body.s)
        b.gamma *= np.exp(mid)
        if shake(star.body, life(b, None, 6, 3000, seed)) > target:
            lo = mid
        else:
            hi = mid
    b = Body(star.seed, star.body.s)
    b.gamma *= np.exp((lo + hi) / 2)
    return b


def peak(o, t0, w=4):
    """Loudest alarm anywhere in the body in the first few steps the news can be in."""
    return o["alarm"][t0:t0 + w].max((0, 2))


def sensitivity(b, m, seed, T=200):
    """Faintest outside hit noticed 9 times in 10 at 1 false alarm in 20, in units of normal jitter."""
    if m is None:
        return np.inf
    te, r = WARM, rng(21, seed)
    site = r.integers(0, N, T)
    quiet = peak(life(b, m, T, te + b.d + 6, 500 + seed, hits=False), te + b.d)
    thr = np.quantile(quiet, 0.95)
    sizes = np.geomspace(0.02, 8, 14)
    got = np.array([(peak(life(b, m, T, te + b.d + 6, 500 + seed, hits=False, hit_at=[(te, site)], size=z),
                          te + b.d) > thr).mean() for z in sizes])
    if got.max() < 0.9:
        return np.inf
    k = np.argmax(got >= 0.9)
    if k == 0:
        return 5 * sizes[0]
    f = (0.9 - got[k - 1]) / (got[k] - got[k - 1])
    return float(5 * np.exp(np.log(sizes[k - 1]) + f * np.log(sizes[k] / sizes[k - 1])))


def mine_or_not(b, m, seed, T=240):
    """Chance of telling an outside hit from its own flare; also split by plain and on-top hits."""
    if m is None:
        return 0.5, 0.5, 0.5
    te, r = WARM, rng(22, seed)
    a, h = r.integers(0, N, T), r.integers(0, N, T)
    none = np.full(T, -1)
    both = np.arange(T) % 3 == 0
    go = lambda own, hit, k: peak(life(b, m, T, te + b.d + 6, 600 + k + seed, hits=False, flares=False,   # noqa: E731
                                       own_at=[(te, own)], hit_at=[(te, hit)]), te + b.d)
    neg = go(a, none, 0)
    pos = go(np.where(both, a, -1), h, 7)
    return auc(pos, neg), auc(pos[~both], neg), auc(pos[both], neg)


def ringing(b, m, seed, T=40, W=1500):
    """Ringing left by an identical push that is its own flare, or comes from outside."""
    te, site = WARM, rng(23, seed).integers(0, N, T)
    kw = dict(hits=False, flares=False, rest=True)
    b = hushed(b)
    base = life(b, m, T, te + W, 700 + seed, **kw)
    E, path = [], []
    for ev in ("own_at", "hit_at"):
        o = life(b, m, T, te + W, 700 + seed, **kw, **{ev: [(te, site)]})
        e = energy(b, (o["u"] - base["u"])[te:], (o["v"] - base["v"])[te:])
        E.append(e.sum())
        path.append(e.mean(1))
    return E[1] / E[0], np.array(path)


def steadiness(b, m, b0, seed, T=16, L=5000):
    o = life(b, m, T, L, 800 + seed)
    s0 = shake(b0, life(b0, None, T, L, 800 + seed), 500)
    # measured in the plain star's units so that a dull star is judged on the same scale
    b_ = b0
    return 1 - shake(b_, o, 500) / s0, effort(b0, o)


def changed(b, m, b0, seed, kind, T=12, L=5000, tc=2000, pats=3):
    """Soft body ('soften') or false readings ('garble'): noticed? steadier than the plain star after?"""
    r = rng(24, seed)
    before, after, st, st0, dbt, er = [], [], [], [], [], []
    for k in range(pats):
        patch = b.patch(r.integers(0, N))
        kw = {kind: (tc, patch)}
        o = life(b, m, T, L, 1000 + 10 * k + seed, keep_err=m is not None and m.level in (3, 4, 5), **kw)
        o0 = life(b0, None, T, L, 1000 + 10 * k + seed, **kw)
        st.append(shake(b0, o, tc + 1000))
        st0.append(shake(b0, o0, tc + 1000))
        if m is not None:
            stat = lambda a, c: np.sort(np.median(o["alarm"][a:c], 0), 1)[:, -12:].mean(1)       # noqa: E731,B023
            before.append(np.r_[stat(tc - 900, tc - 600), stat(tc - 300, tc)])
            after.append(stat(tc + b.d + 50, tc + b.d + 350))
        if o["err"] is not None:
            cut = lambda x: x[500:].reshape((L - 500) // 100, 100, T, N).mean(1).ravel()          # noqa: E731
            dbt.append(cut(o["doubt"]))
            er.append(cut(o["err"]))
    a = auc(np.concatenate(after), np.concatenate(before)) if before else 0.5
    rho = float(spearmanr(np.concatenate(dbt), np.concatenate(er))[0]) if dbt else 0.0
    return a, 1 - np.mean(st) / np.mean(st0), rho


def watcher_features(b, m, b0, seed, T=60, W=1500):
    """What someone seeing only 8 surface parts can measure in one window."""
    o = life(b, m, T, WARM + W, 2000 + seed)
    seen = np.argsort(-b0.r)[:8]
    x = np.diff(o["u"][WARM:][:, :, seen], axis=0) / b0.sv                          # speed, as for the Sun
    var = (x**2).mean(0)
    f = [np.log(var).mean(1), np.log(var).std(1), np.log((x**4).mean(0) / var**2).mean(1)]
    for lag in (1, 2, 4, 8, 16, 32, 64, 128):
        f.append(((x[lag:] * x[:-lag]).mean(0) / var).mean(1))
    return np.array(f).T


def tell_apart(FA, FB):
    """Trained on half the windows, tested on the other half (0.5 = cannot tell)."""
    h = len(FA) // 2
    A, B = FA[:h], FB[:h]
    mu, sd = np.r_[A, B].mean(0), np.r_[A, B].std(0) + 1e-9
    z = lambda x: (x - mu) / sd                                                    # noqa: E731
    C = np.cov(np.r_[z(A) - z(A).mean(0), z(B) - z(B).mean(0)].T) + 0.05 * np.eye(A.shape[1])
    w = np.linalg.solve(C, z(A).mean(0) - z(B).mean(0))
    return auc(z(FA[h:]) @ w, z(FB[h:]) @ w)


def lz76(b):
    s = "".join("1" if x else "0" for x in b)
    i, c, n = 0, 0, len(s)
    while i < n:
        k = 1
        while i + k <= n and s[i:i + k] in s[:i + k - 1]:
            k += 1
        c += 1
        i += k
    return c


def richness(b, m, seed, T=40, W=200):
    """The study's section 31 measure (PCI) on the average answer to one hit, and how much of the body answers."""
    te, site = WARM, np.full(T, int(rng(25, seed).integers(0, N)))
    kw = dict(hits=False, flares=False)
    a = life(b, m, T, te + W, 3000 + seed, hit_at=[(te, site)], **kw)["u"][te:]
    c = life(b, m, T, te + W, 3500 + seed, **kw)["u"][te:]
    z = (a.mean(1) - c.mean(1)) / (np.sqrt((a.var(1) + c.var(1)) / T) + 1e-12)
    on = np.abs(z) > 3
    on = on[:-2] & on[1:-1] & on[2:]
    B = on.T
    L, p = B.size, B.mean()
    if p in (0, 1):
        return 0.0, float(p)
    H = -p * np.log2(p) - (1 - p) * np.log2(1 - p)
    return min(1.0, lz76(B.ravel()) * np.log2(L) / (L * H)), float(on.any(0).mean())


KEYS = ["faintest", "mine", "mine_plain", "mine_ontop", "ratio", "steady", "effort", "notices",
        "steady_soft", "steady_garble", "doubt", "vs_plain", "vs_dull", "pci", "reach"]


def all_tests(star, names=NAMES, quick=False, watch=True, dull=None):
    """Every test for every star; returns {name: {key: value}}."""
    b0, sd = star.body, star.seed
    f = 0.5 if quick else 1
    if dull is None and ("dull" in names or watch):
        dull = dull_body(star, shake(b0, life(b0, star.mind(4), 6, 3000, 401)))
    feats, res = {}, {}
    if watch:
        feats["ref0"] = watcher_features(b0, None, b0, sd + 90)
        feats["refd"] = watcher_features(dull, None, b0, sd + 91)
    for n in names:
        b, m = build(star, n)
        if n == "dull":
            b = dull
        v = dict(faintest=sensitivity(b, m, sd, int(200 * f)))
        v["mine"], v["mine_plain"], v["mine_ontop"] = mine_or_not(b, m, sd, int(240 * f))
        v["ratio"] = ringing(b, m, sd, int(40 * f))[0]
        v["steady"], v["effort"] = steadiness(b, m, b0, sd, int(16 * f))
        v["notices"], v["steady_soft"], r1 = changed(b, m, b0, sd, "soften")
        _, v["steady_garble"], r2 = changed(b, m, b0, sd, "garble")
        v["doubt"] = r2
        v["doubt_soft"] = r1
        if watch:
            F = watcher_features(b, m, b0, sd)
            v["vs_plain"], v["vs_dull"] = tell_apart(F, feats["ref0"]), tell_apart(F, feats["refd"])
        v["pci"], v["reach"] = richness(b, m, sd, int(40 * f))
        res[n] = v
    return res


def verdict(v):
    """The rule fixed in advance: A, B, C make 'acts self-aware'; D adds 'knows it has a picture'."""
    A, B, C = v["mine"] >= 0.90, v["ratio"] >= 1.25, v["notices"] >= 0.90
    D = v["doubt"] >= 0.50 and v["steady_garble"] > 0
    return A, B, C, D
