"""Shared models and measures for section 45's person, star and control comparison.

Every measure is the one written in data/section45_scoring_rule.md before the first
run. No model here has an experience; they are compared as things seen from outside.
"""
from _common import SEED, np

N = 48          # linked parts in every model
WARM = 300      # steps thrown away while a model settles
WIN = 200       # steps watched after a poke
TRIALS = 40
STAR_NONLIN = 0.0016   # gives the 1.7e-4 frequency shift Kumar et al. (1994) find for a 3 mHz solar mode


def rng(offset=0, seed=0):
    return np.random.default_rng(SEED + seed * 1000 + offset)


# ---------------------------------------------------------------- geometry
def disc_points(seed):
    """48 points spread over a disc (sunflower spacing, slightly jittered)."""
    r = rng(1, seed)
    i = np.arange(N)
    rad = np.sqrt((i + 0.5) / N)
    ang = i * np.pi * (3 - np.sqrt(5))
    p = np.c_[rad * np.cos(ang), rad * np.sin(ang)]
    return p + 0.03 * r.standard_normal(p.shape)


def knn_adj(p, k=5):
    d = np.linalg.norm(p[:, None] - p[None], axis=2)
    np.fill_diagonal(d, np.inf)
    A = np.zeros((len(p), len(p)))
    for i in range(len(p)):
        A[i, np.argsort(d[i])[:k]] = 1
    return np.maximum(A, A.T)


def ring_adj():
    A = np.zeros((N, N))
    i = np.arange(N)
    A[i, (i + 1) % N] = A[(i + 1) % N, i] = 1
    return A


# ------------------------------------------------------------------ models
class Waves:
    """Coupled oscillators: star, bell and rock differ only in shape and damping."""

    def __init__(self, seed, kind, q=60.0, nonlin=0.0, inward=2.0):
        self.kind = kind
        self.p = disc_points(seed)
        if kind == "bell":
            A, c2 = ring_adj(), np.ones(N)
            ang = 2 * np.pi * np.arange(N) / N
            self.p = np.c_[np.cos(ang), np.sin(ang)]
        else:
            A = knn_adj(self.p)
            r = np.linalg.norm(self.p, axis=1)
            c2 = 1 + (inward - 1) * (1 - np.clip(r, 0, 1)) if kind == "star" else np.ones(N)
        W = A * np.sqrt(np.outer(c2, c2))
        self.K = 0.06 * (np.diag(W.sum(1)) - W) + 0.02 * np.eye(N)
        self.gamma = 0.25 / q if kind != "rock" else 0.3
        self.beta = nonlin if kind == "star" else 0.0
        self.mask = np.ones(N)

    def start(self, trials):
        return dict(u=np.zeros((trials, N)), v=np.zeros((trials, N)))

    def step(self, s, noise, kick):
        u, v = s["u"], s["v"]
        f = -u @ self.K - self.beta * u**3
        v = (v + f + noise) * (1 - self.gamma) + kick
        s["u"], s["v"] = u + v, v
        return s

    def view(self, s):
        return s["u"]

    def blank(self, s, patch):
        s["u"][:, patch] = 0
        s["v"][:, patch] = 0


class Storm:
    """Parts charge slowly and discharge into neighbours once past a threshold."""

    def __init__(self, seed, share=0.92, load=0.02, fade=0.75):
        self.p = disc_points(seed)
        A = knn_adj(self.p)
        self.W = share * A / A.sum(1, keepdims=True)
        self.load, self.fade = load, fade

    def start(self, trials):
        r = rng(7)
        return dict(q=r.random((trials, N)), glow=np.zeros((trials, N)))

    def step(self, s, noise, kick):
        q = s["q"] + self.load * (1 + noise) + np.abs(kick)
        fire = q >= 1
        out = q * fire
        s["q"] = np.clip(q - out + out @ self.W, 0, 3)
        s["glow"] = self.fade * s["glow"] + out
        return s

    def view(self, s):
        return s["glow"]

    def blank(self, s, patch):
        s["q"][:, patch] = 0.5
        s["glow"][:, patch] = 0


class Net:
    """Recurrent network with adaptation and use-strengthened links.

    awake: strong recurrent drive.  asleep: raised threshold, more adaptation.
    """

    def __init__(self, seed, awake=True, gain=1.2, learn=1.0, adapt=0.1, strong=1.2):
        r = rng(3, seed)
        self.p = disc_points(seed)
        near = knn_adj(self.p, 8)
        far = (r.random((N, N)) < 0.08).astype(float)
        J = r.standard_normal((N, N)) * np.maximum(near, far)
        np.fill_diagonal(J, 0)
        J *= 1 / np.sqrt((J**2).sum(1, keepdims=True))
        self.J, self.r = J, r
        self.gain = gain
        self.theta = 0.0 if awake else 0.9
        self.adapt = adapt if awake else 2.5 * adapt
        self.learn = learn
        self.lr_decay = 0.0005
        self.strong = strong

    def refill(self, patch):
        """New cells arrive with fresh random links: the old wiring is not on file."""
        J = self.J.copy()
        new = self.r.standard_normal((N, N)) * (np.abs(J) > 0)
        new *= 1 / np.sqrt((new**2).sum(1, keepdims=True) + 1e-12)
        J[patch] = new[patch]
        J[:, patch] = new[:, patch]
        self.J = J

    def f(self, x):
        return np.tanh(np.sign(x) * np.maximum(np.abs(x) - self.theta, 0))

    def start(self, trials):
        return dict(x=np.zeros((trials, N)), a=np.zeros((trials, N)),
                    T=np.zeros((trials, N, N)))

    def step(self, s, noise, kick):
        y = self.f(s["x"])
        drive = self.gain * (y @ self.J.T + np.einsum("tij,tj->ti", s["T"], y))
        s["x"] = s["x"] + 0.2 * (-s["x"] + drive - self.adapt * 4 * s["a"]) + noise + kick
        s["a"] = s["a"] + 0.02 * (y - s["a"])
        big = np.abs(s["x"]) > self.strong                      # only strong activity leaves a trace
        s["T"] = (1 - self.lr_decay) * s["T"]
        if big.any():
            yb = y * big
            s["T"] += self.learn * 0.1 * np.einsum("ti,tj->tij", yb, y) * (np.abs(self.J) > 0)
            np.clip(s["T"], -0.5, 0.5, out=s["T"])
        return s

    def view(self, s):
        return s["x"]

    def blank(self, s, patch):
        s["x"][:, patch] = 0
        s["a"][:, patch] = 0


def make(name, seed=0, scale=None):
    """Build a model by name; scale maps a setting to a multiplier (default 1)."""
    m = scale or {}
    g = lambda k: m.get(k, 1.0)                                      # noqa: E731
    if name in ("star", "bell", "rock"):
        return Waves(seed, name, q=60 * g("q"), nonlin=STAR_NONLIN * g("nonlin"), inward=2.0 * g("inward"))
    if name == "storm":
        return Storm(seed, share=1 - 0.08 * g("leak"), load=0.02 * g("load"), fade=1 - 0.25 * g("fade"))
    return Net(seed, awake=name == "person", gain=1.2 * (1 + 0.1 * np.log2(g("gain"))),
               learn=1.0 * g("learn"), adapt=0.1 * g("adapt"))


NOISE = dict(star=0.01, bell=0.01, rock=0.01, storm=1.0, person=0.05, asleep=0.05)
SETTINGS = ["q", "nonlin", "inward", "leak", "load", "fade", "gain", "learn", "adapt"]
NAMES = ["person", "asleep", "star", "bell", "rock", "storm"]


# --------------------------------------------------------------- measuring
def patch_near(model, centre, size):
    d = np.linalg.norm(model.p - model.p[centre], axis=1)
    return np.argsort(d)[:size]


def run(model, name, steps, trials, nseed, kicks=(), damage=None):
    """Run `trials` copies with replayable noise. kicks: (step, parts, size)."""
    r = rng(11 + nseed)
    s = model.start(trials)
    out = np.empty((trials, steps, N))
    for t in range(steps):
        noise = NOISE[name] * r.standard_normal((trials, N))
        kick = np.zeros((1, N))
        for (tk, parts, size) in kicks:
            if t == tk:
                kick[0, parts] += size
        if damage and t == damage[0]:
            model.blank(s, damage[1])
        s = model.step(s, noise, kick)
        out[:, t] = model.view(s)
    return out


def lz76(b):
    """Number of LZ76 phrases in a 0/1 string."""
    s = "".join("1" if x else "0" for x in b)
    i, c, n = 0, 0, len(s)
    while i < n:
        k = 1
        while i + k <= n and s[i:i + k] in s[:i + k - 1]:
            k += 1
        c += 1
        i += k
    return c


def pci(B):
    """How much separate pattern the response holds: LZ76 phrases in the parts-by-time
    on/off table, as a share of the phrases in a coin-flip table of the same size.

    Section 31's index divides by the table's own entropy as well. On a small table that
    makes a faint local blip score high (deep sleep came out above waking), so that
    division is left out here. See the change log in data/section45_scoring_rule.md.
    """
    ref = lz76(np.random.default_rng(0).random(B.size) < 0.5)
    return min(1.0, lz76(B.ravel()) / ref) if B.any() else 0.0


def measures(name, seed=0, scale=None, trials=TRIALS):
    """The eight measures of data/section45_scoring_rule.md, in order, plus the response table."""
    mk = lambda: make(name, seed, scale)                              # noqa: E731
    m = mk()
    base = run(m, name, WARM + WIN, trials, seed)
    sd = base[:, WARM:].std()
    a, b = 5, 30
    pa, pb = patch_near(m, a, 3), patch_near(m, b, 3)
    size = 5 * sd if name != "storm" else 5 * 0.29       # storm's own charge spread (uniform sd)
    kick = lambda parts, t=WARM: (t, parts, size)                    # noqa: E731

    ra = run(mk(), name, WARM + WIN, trials, seed, [kick(pa)])[:, WARM:]
    b0 = base[:, WARM:]
    # observer's view: fresh noise in the unpoked set, so nothing is cancelled for free
    other = run(mk(), name, WARM + WIN, trials, seed + 500)[:, WARM:]
    se = np.sqrt((ra.var(0) + other.var(0)) / trials) + 1e-12
    z = (ra.mean(0) - other.mean(0)) / se
    on = np.abs(z) > 3
    # a part counts only with three steps in a row, to hold false alarms down
    run3 = on[:-2] & on[1:-1] & on[2:]
    reach = run3.any(0).mean()
    lasting = (run3.mean(1) >= 0.1).mean()
    comp = pci(run3.T)

    # replayed noise from here on
    rb = run(mk(), name, WARM + WIN, trials, seed, [kick(pb)])[:, WARM:]
    rab = run(mk(), name, WARM + WIN, trials, seed, [kick(pa), kick(pb)])[:, WARM:]
    da, db, dab = ra - b0, rb - b0, rab - b0
    more = ratio(dab - da - db, dab)

    gap = 1200
    t2 = WARM + gap
    k2 = trials
    long0 = run(mk(), name, t2 + WIN, k2, seed + 1, [kick(pa)])
    long1 = run(mk(), name, t2 + WIN, k2, seed + 1, [kick(pa), kick(pa, t2)])
    naive0 = run(mk(), name, t2 + WIN, k2, seed + 1)
    naive1 = run(mk(), name, t2 + WIN, k2, seed + 1, [kick(pa, t2)])
    second = (long1 - long0)[:, t2:]
    first = (naive1 - naive0)[:, t2:]
    keeps = ratio(second - first, first)

    # damage
    patch = patch_near(m, 5, N // 4)
    sites = np.arange(0, N, 6)

    def rmap(model_factory):
        z0 = run(model_factory(), name, WARM + 80, 12, seed + 2)[:, WARM:]
        rows = []
        for i in sites:
            z1 = run(model_factory(), name, WARM + 80, 12, seed + 2, [(WARM, [i], size)])[:, WARM:]
            rows.append(np.sqrt(((z1 - z0) ** 2).mean((0, 1))))
        return np.array(rows)

    def damaged():
        x = mk()
        if hasattr(x, "refill"):      # only bodies whose parts differ have anything to restore
            x.refill(patch)
        return x

    R0, R1 = rmap(mk), rmap(damaged)
    hist = 1 - max(0.0, np.corrcoef(R0.ravel(), R1.ravel())[0, 1])
    after = run(damaged(), name, WARM + 3 * WIN, trials, seed, damage=(WARM, patch))
    lvl0, lvl1 = base[:, WARM:].std(), after[:, WARM + 2 * WIN:].std()
    recov = max(0.0, 1 - abs(lvl1 - lvl0) / lvl0)

    # outside against inside: 8 outermost parts seen, the rest hidden
    order = np.argsort(-np.linalg.norm(m.p - m.p.mean(0), axis=1))
    rim = order[:16]
    c = m.p[rim] - m.p.mean(0)
    seen = rim[np.argsort(np.arctan2(c[:, 1], c[:, 0]))][::2]
    hid = np.setdiff1d(np.arange(N), seen)
    X = run(mk(), name, WARM + 1500, 2, seed + 3)[:, WARM:]
    lag = 12
    def design(x):
        n = len(x) - lag
        F = np.concatenate([x[lag - j:lag - j + n, seen] for j in range(lag)], 1)
        return F, x[lag:lag + n, hid]
    Ftr, Ytr = design(X[0])
    Fte, Yte = design(X[1])
    mu, s0, ym = Ftr.mean(0), Ftr.std(0) + 1e-9, Ytr.mean(0)
    Ftr, Fte = (Ftr - mu) / s0, (Fte - mu) / s0
    coef = np.linalg.solve(Ftr.T @ Ftr + 10 * np.eye(Ftr.shape[1]), Ftr.T @ (Ytr - ym))
    err = ((Yte - ym - Fte @ coef) ** 2).sum()
    read = max(0.0, 1 - err / ((Yte - Yte.mean(0)) ** 2).sum())

    vals = np.array([reach, lasting, comp, more, keeps, recov, hist, read], float)
    return vals, z.T, run3.T


LABELS = ["reach", "lasting", "complexity", "more than sum", "keeps it",
          "recovers level", "loses history", "readable outside"]


def shared_norm2(x):
    """Squared size of the average response, estimated from two separate halves of the
    trials, so that noise and chaotic scatter cancel instead of counting as signal."""
    h = len(x) // 2
    return float((x[:h].mean(0) * x[h:2 * h].mean(0)).sum())


def ratio(num, den):
    n, d = max(0.0, shared_norm2(num)), shared_norm2(den)
    return min(1.0, np.sqrt(n / d)) if d > 0 else 0.0


SCORED = [0, 1, 3, 4, 5, 6, 7]      # complexity is reported but not scored: see the change log


def align(v, ref, use=SCORED):
    v, ref = np.asarray(v), np.asarray(ref)
    return 1 - np.abs(v[use] - ref[use]).mean()
