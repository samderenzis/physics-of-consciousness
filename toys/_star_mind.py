"""The model star, its six minds and the comparison stars.

Shared by the toys of section 54. Every test is the one written in
data/section54_fixed_tests.md before the first run. The body is a star of 48
linked parts on a disc, as in section 45, with three settings taken from the real Sun: how fast sound goes at each depth, how long
a sound wave takes from edge to centre, and how long the ringing lasts.
Nothing here has an experience. The models are compared by what they do.
"""
import os

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")     # small matrices: one thread is faster
from _common import SEED, np  # noqa: E402

N = 48
I2 = np.eye(2 * N)

# ------------------------------------------------------------ the real Sun
# large frequency separation 135.1 uHz: sound crosses the Sun in 1/135.1e-6 s
SUN_CROSS_S = 1 / 135.1e-6
SUN_EDGE_TO_CENTRE_S = SUN_CROSS_S / 2
SUN_LINEWIDTH_HZ = 1.0e-6                       # typical width of a 3 mHz mode
SUN_RING_S = 1 / (np.pi * SUN_LINEWIDTH_HZ)     # amplitude falls by e in this time
# sound speed (km/s) at r/R in the standard solar model: Bahcall, Pinsonneault &
# Basu 2001, Table 13 (arXiv astro-ph/0010346)
SUN_C = np.array([[0.01, 505.7], [0.05, 510.1], [0.10, 507.8], [0.15, 487.0], [0.20, 455.0],
                  [0.25, 421.0], [0.30, 389.8], [0.35, 362.7], [0.40, 338.9], [0.45, 317.9],
                  [0.50, 299.0], [0.55, 281.7], [0.60, 265.1], [0.65, 248.3], [0.70, 229.5],
                  [0.75, 203.5], [0.80, 176.1], [0.85, 147.6], [0.90, 116.2], [0.95, 77.8]])


def sun_sound_speed(r):
    """km/s at fractional radius r."""
    return np.interp(r, SUN_C[:, 0], SUN_C[:, 1])


def rng(offset=0, seed=0):
    return np.random.default_rng(SEED + seed * 1000 + offset)


# ------------------------------------------------------------------- body
def disc_points(seed):
    r = rng(1, seed)
    i = np.arange(N)
    rad, ang = np.sqrt((i + 0.5) / N), i * np.pi * (3 - np.sqrt(5))
    p = np.c_[rad * np.cos(ang), rad * np.sin(ang)]
    return p + 0.03 * r.standard_normal(p.shape)


def knn(p, k=5):
    d = np.linalg.norm(p[:, None] - p[None], axis=2)
    np.fill_diagonal(d, np.inf)
    A = np.zeros((N, N))
    for i in range(N):
        A[i, np.argsort(d[i])[:k]] = 1
    return np.maximum(A, A.T)


DEFAULT = dict(ring=1.0, delay=1.0, blur=1.0, flare=1.0, push=1.0, effort=1.0, fade=1.0, bend=1.0)


class Body:
    """48 linked parts that ring; `s` multiplies the default settings."""

    def __init__(self, seed=0, s=None):
        self.s = s = {**DEFAULT, **(s or {})}
        self.p = disc_points(seed)
        self.A = knn(self.p)
        self.r = np.clip(np.linalg.norm(self.p, axis=1), 0, 1)
        self.c = sun_sound_speed(np.minimum(self.r, 0.95))
        W = self.A * np.outer(self.c, self.c)
        L = np.diag(W.sum(1)) - W
        self.scale = 0.9 / np.linalg.eigvalsh(L)[-1]       # fastest wiggle: about 6.6 steps
        self.W = W * self.scale
        self.hold = 0.002                                   # gravity-like pull back to rest
        self.K = self.stiff(self.W)
        self.d0 = self.travel()                             # steps for sound, edge to centre
        self.step_s = SUN_EDGE_TO_CENTRE_S / self.d0
        self.gamma = 2 * self.step_s / SUN_RING_S / s["ring"]
        self.noise = 0.01
        w = np.sqrt(np.linalg.eigvalsh(self.K))
        self.sv = self.noise / np.sqrt(2 * self.gamma)      # normal jitter, speed
        self.su = self.sv * np.sqrt(np.mean(1 / w**2))      # normal jitter, position
        self.beta = 0.003 * s["bend"] * np.diag(self.K).mean() / self.su**2
        self.d = max(1, int(round(self.d0 * s["delay"])))
        self.blur = 0.01 * s["blur"] * self.su
        self.kick = 5 * self.sv
        self.flare_p = 1 / 300 * s["flare"]
        self.hit_p = 1 / 600
        self.amax = 0.5 * self.sv * s["push"]
        self.rho = 1.0 * s["effort"]
        self.sites = np.argsort(np.linalg.norm(self.p[:, None] - self.p[None], axis=2), axis=1)[:, :3]

    def stiff(self, W):
        return np.diag(W.sum(1)) - W + self.hold * np.eye(N)

    def soft(self, patch):
        """The changed body: every link touching the patch at 60 % strength."""
        W = self.W.copy()
        W[patch] *= 0.6
        W[:, patch] *= 0.6
        W[np.ix_(patch, patch)] /= 0.6
        return self.stiff(W)

    def patch(self, centre, size=N // 4):
        return np.argsort(np.linalg.norm(self.p - self.p[centre], axis=1))[:size]

    def travel(self):
        """First strong arrival at the centre of a push at the edge."""
        e, c = np.argsort(-self.r)[:6], np.argmin(self.r)
        ts = []
        for i in e:
            u, v = np.zeros(N), np.zeros(N)
            v[i] = 1
            h = []
            for _ in range(150):
                v = v - self.K @ u
                u = u + v
                h.append(abs(u[c]))
            h = np.array(h)
            ts.append(np.argmax(h > 0.5 * h.max()))
        return float(np.median(ts))


# ------------------------------------------------- learning a picture of itself
def learn_rows(body, y, act, rows, lag=2):
    """Each part learns, from the star's own late readings, how it moves next.

    y: (steps, runs, N) readings; act: the star's own pushes (flares + control).
    Predicts the next change of reading from the reading here and next door, the
    last change here, and the star's own push. Readings a little further back
    are used as a cross-check (instruments) so reading noise does not bias it.
    Returns rows of (K-like links, keep factor, push effect).
    """
    out = {}
    dy = y[1:] - y[:-1]
    for i in rows:
        nb = np.flatnonzero(body.A[i])
        idx = np.r_[i, nb]
        t = np.arange(lag + 1, len(dy))
        X = np.concatenate([y[t][:, :, idx], dy[t - 1][:, :, [i]], act[t][:, :, [i]]], 2)
        Z = np.concatenate([y[t - lag][:, :, idx], dy[t - 1 - lag][:, :, [i]], act[t][:, :, [i]]], 2)
        Y = dy[t][:, :, i]
        X, Z, Y = X.reshape(-1, X.shape[2]), Z.reshape(-1, Z.shape[2]), Y.ravel()
        sc = X.std(0) + 1e-9
        G = (Z / sc).T @ (X / sc)
        co = np.linalg.solve(G + 1e-6 * len(Y) * np.eye(len(sc)), (Z / sc).T @ Y) / sc
        res = Y - X @ co
        out[i] = (idx, co, res.std())
    return out


class Picture:
    """What the star believes about its own body: v' = keep v - K u + push, u' = u + v'."""

    def __init__(self, K, keep, b):
        self.K, self.keep, self.b = K, keep, b

    def copy(self):
        return Picture(self.K.copy(), self.keep.copy(), self.b.copy())

    def put(self, rows):
        for i, (idx, co, _) in rows.items():
            self.K[i] = 0
            self.K[i, idx] = -co[:-2]
            self.keep[i] = np.clip(co[-2], 0.5, 1.0)
            self.b[i] = co[-1]

    def matrices(self):
        E = np.eye(N)
        Av = np.c_[-self.K, np.diag(self.keep)]
        A = np.r_[np.c_[E, np.zeros((N, N))] + Av, Av]
        B = np.r_[np.diag(self.b), np.diag(self.b)]
        return A, B


def riccati(A, G, H, steps=30):
    """Fixed point of P = A' P (I + G P)^-1 A + H by doubling."""
    for _ in range(steps):
        M = np.linalg.solve(I2 + G @ H, np.c_[A, G])
        A1, G1 = M[:, :2 * N], M[:, 2 * N:]
        Hn = H + A.T @ H @ A1
        G = G + A @ G1 @ A.T
        A = A @ A1
        G, Hn = (G + G.T) / 2, (Hn + Hn.T) / 2
        if not np.isfinite(Hn).all():
            raise FloatingPointError("no steady picture")
        done = np.abs(Hn - H).max() < 1e-9 * np.abs(Hn).max()
        H = Hn
        if done:
            break
    return H


def filter_gain(body, pic, R):
    """How much to believe each reading; returns gain, expected surprise, expected error."""
    A, _ = pic.matrices()
    q = body.noise**2
    J = np.r_[np.eye(N), np.eye(N)]
    Q = q * J @ J.T + 1e-10 * I2
    C = np.c_[np.eye(N), np.zeros((N, N))]
    P = riccati(A.T, C.T @ np.diag(1 / R) @ C, Q)
    S = P[:N, :N] + np.diag(R)
    L = np.linalg.solve(S, P[:N]).T
    Pf = P - L @ P[:N]
    return L, np.sqrt(np.diag(S)), np.diag(Pf)[:N]


def act_gain(body, pic):
    """The steadiest pushes for the effort, worked out on the picture."""
    A, B = pic.matrices()
    ks, E = np.linalg.eigh((pic.K + pic.K.T) / 2)
    H = np.zeros((2 * N, 2 * N))                         # the goal: little energy, as the picture counts it
    H[:N, :N], H[N:, N:] = (E * np.maximum(ks, 1e-4)) @ E.T, np.eye(N)
    H = H / 2 / body.sv**2
    r = body.rho / body.sv**2
    X = riccati(A, B @ B.T / r, H)
    return np.linalg.solve(r * np.eye(N) + B.T @ X @ B, B.T @ X @ A)


def ahead(pic, F, d):
    """Pushes straight from the late picture: F applied after rolling d steps forward."""
    A, B = pic.matrices()
    G, M = [], F.copy()
    for _ in range(d):                                    # newest push first
        G.append(M @ B)
        M = M @ A
    return M, np.concatenate(G, 1)


def infancy(body, seed=0, runs=4, steps=6000):
    """The star watches itself, flares included, and learns its picture."""
    o = life(body, None, runs, steps, 900 + seed, hits=False)
    y, d = o["y"], body.d
    a = np.zeros_like(y)
    a[d - 1:] = o["own"][:steps - d + 1]          # line each push up with the late reading of it
    rows = learn_rows(body, y, a, range(N))
    pic = Picture(np.zeros((N, N)), np.ones(N), np.ones(N))
    pic.put(rows)
    return pic


# ------------------------------------------------------------------- minds
class Mind:
    """level 1-5, or 'busy'/'timer'. pic: the picture used at level 3 and up."""

    def __init__(self, body, level, pic=None, g=(0, 0), k=0.0, seed=0, first_try=False):
        self.b, self.level, self.pic = body, level, pic
        self.g, self.k, self.first_try = g, k, first_try
        self.R0 = np.full(N, body.blur**2)
        self.uses = level in (4, 5)
        if level in (3, 4, 5):
            self.set_gain(pic, self.R0)
            if self.uses:
                self.F = act_gain(body, pic)
                self.Fd, self.Fp = ahead(pic, self.F, body.d)
        if level == "habit":
            self.table = self.practise(body, pic)
        if level == "busy":
            r = rng(5, seed)
            m = 200
            self.J = 1.6 * r.standard_normal((m, m)) / np.sqrt(m)
            self.Win = r.standard_normal((m, N)) / np.sqrt(N)
            self.Wout = r.standard_normal((N, m)) / np.sqrt(m)
            self.gain = 1.0

    @staticmethod
    def practise(body, pic, n=150):
        """A memorised string of pushes for each of the 48 places a flare can start (copied from star 4)."""
        still = Body.__new__(Body)
        still.__dict__.update(body.__dict__)
        still.noise, still.sv, still.su, still.blur = 1e-9, body.sv, body.su, 0.0
        tutor = Mind(body, 4, pic)
        o = life(still, tutor, N, n, 1, hits=False, flares=False, own_at=[(0, np.arange(N))], rest=True)
        return o["act"].transpose(1, 0, 2) / body.kick

    def set_gain(self, pic, R):
        self.L, self.sd, self.Pf = filter_gain(self.b, pic, R)
        self.AB = pic.matrices()

    def start(self, T, r):
        b, s = self.b, {}
        s["field"] = np.ones((T, N))
        s["z"] = np.zeros((T, 2 * N))
        if self.level == "busy":
            s["h"] = 0.1 * r.standard_normal((T, len(self.J)))
        if self.level == 5:
            s["wrong"] = np.ones((T, N))
            s["minds"] = [dict(pic=self.pic.copy(), born=self.pic, R=self.R0.copy(), L=self.L, sd=self.sd, Pf=self.Pf,
                               AB=self.AB, Fd=self.Fd, Fp=self.Fp, distrust=np.zeros(N, bool), relearned=0)
                          for _ in range(T)]
            s["stack"] = None
        return s


# --------------------------------------------------------------- one life
def smooth(x, k):
    c = np.cumsum(np.concatenate([np.zeros((1,) + x.shape[1:]), x]), 0)
    return (c[k:] - c[:-k]) / k


def life(body, mind, T, steps, seed, hits=True, flares=True, own_at=(), hit_at=(), soften=None,
         garble=None, size=1.0, keep_err=False, rest=False):
    """Run T copies of one star. Same seed, same noise and same events, whatever the mind.

    own_at / hit_at: list of (step, array of T sites or -1). soften, garble: (step, patch).
    """
    r = rng(11 + seed)
    ev = rng(77 + seed)
    gr = rng(177 + seed)
    d, K, gam = body.d, body.K, body.gamma
    lvl = mind.level if mind else 0
    # begin in the body's own normal state, so no long warm-up is needed
    w2, V = np.linalg.eigh(K)
    u = (r.standard_normal((T, N)) * body.sv / np.sqrt(w2)) @ V.T
    v = body.sv * r.standard_normal((T, N))
    if rest:
        u, v = u * 0, v * 0
    uh, vh = u[::-1].copy(), v[::-1].copy()                      # a second body, for false readings
    ys = np.zeros((steps, T, N))
    out = dict(u=np.zeros((steps, T, N)), v=np.zeros((steps, T, N)), y=ys,
               own=np.zeros((steps, T, N)), act=np.zeros((steps, T, N)))
    alarm = np.zeros((steps, T, N))
    err = np.zeros((steps, T, N)) if keep_err else None
    doubt = np.zeros((steps, T, N)) if keep_err else None
    uhist = np.zeros((steps + d + 1, T, N))
    hist_h = np.zeros((steps + d + 1, T, N))
    s = mind.start(T, r) if mind else None
    a = np.zeros((T, N))
    since = np.full(T, 10**6)
    push_hist = np.zeros((steps + d + 1, T, N))                 # own pushes, for the picture
    bad = np.zeros(N, bool)
    habit = np.zeros((steps + 200, T, N)) if lvl == "habit" else None
    for j in range(d + 1):
        uhist[j] = u
        hist_h[j] = uh
    yold = [u.copy(), u.copy()]
    for t in range(steps):
        # ---- events
        own = np.zeros((T, N))
        hit = np.zeros((T, N))
        f_on, h_on = ev.random(T) < body.flare_p, ev.random(T) < body.hit_p
        fs, hs = ev.integers(0, N, T), ev.integers(0, N, T)
        sg = np.sign(ev.random((T, 2)) - 0.5)
        if flares:
            for q in np.flatnonzero(f_on):
                own[q, body.sites[fs[q]]] += body.kick * sg[q, 0]
                if habit is not None:
                    habit[t:t + 150, q] += mind.table[fs[q]][:steps + 200 - t] * body.kick * sg[q, 0]
        if hits:
            for q in np.flatnonzero(h_on):
                hit[q, body.sites[hs[q]]] += body.kick * sg[q, 1]
        for (te, site) in own_at:
            if te == t:
                for q in np.flatnonzero(site >= 0):
                    own[q, body.sites[site[q]]] += body.kick
                    if habit is not None:
                        habit[t:t + 150, q] += mind.table[site[q]][:steps + 200 - t] * body.kick
        for (te, site) in hit_at:
            if te == t:
                for q in np.flatnonzero(site >= 0):
                    hit[q, body.sites[site[q]]] += body.kick * size
        since = np.where(np.abs(own).max(1) > 0, 0, since + 1)
        if soften and t == soften[0]:
            K = body.soft(soften[1])
        if garble and t == garble[0]:
            bad[garble[1]] = True
        # ---- the body moves
        # links stiffen a little when stretched far; the extra levels off at 11 % so a wild star stays a star
        f = -u @ K.T - body.beta * u**3 / (1 + (u / (6 * body.su))**2)
        v = (v + f + body.noise * r.standard_normal((T, N))) * (1 - gam) + own + hit + a
        u = u + v
        uhist[t + d + 1] = u
        if garble:
            vh = (vh - uh @ body.K + body.noise * gr.standard_normal((T, N))) * (1 - gam)
            uh = uh + vh
            hist_h[t + d + 1] = uh
        push = own + a
        push_hist[t] = push
        out["u"][t], out["v"][t], out["own"][t], out["act"][t] = u, v, own, a
        # ---- what it senses arrives d steps late
        td = t - d
        y = uhist[t + 1].copy()                                  # u at step t-d
        blur = body.blur * r.standard_normal((T, N))
        if bad.any():
            if len(garble) > 2:                                   # all from one stranger's body
                y[:, bad] = hist_h[t + 1][:, bad]
            else:                                                  # each from a different body
                for i in np.flatnonzero(bad):
                    y[:, i] = np.roll(hist_h[t + 1][:, i], i + 1)
        y = y + blur
        ys[t] = y
        vel, jump = y - yold[0], y - 2 * yold[0] + yold[1]
        yold = [y, yold[0]]
        a = np.zeros((T, N))
        if lvl == 0:
            continue
        if lvl in (1, 2, 3, "timer", "habit"):
            nv = np.abs(vel) / body.sv
            s["field"] += (nv**2 - s["field"]) / (2000 * body.s["fade"])
            fld = s["field"] / s["field"].mean(1, keepdims=True)
            boost = 1.0 if lvl == 1 else np.maximum(0, 1 + mind.k * (fld - 1))
            a = -(mind.g[0] * vel + mind.g[1] * body.sv / body.su * y) * boost
            alarm[t] = np.abs(jump) if lvl == 1 else np.abs(jump) / np.sqrt(s["field"])
            if lvl in ("timer", "habit"):                        # ignore what I feel just after I flare
                alarm[t] *= (since > d + 8)[:, None]
                a *= (since > d + 8)[:, None]
            if lvl == "habit":
                a = a + habit[t]
        if lvl == "busy":
            s["h"] += 0.2 * (-s["h"] + np.tanh(s["h"]) @ mind.J.T + 2 * (vel / body.sv) @ mind.Win.T)
            a = mind.gain * body.sv * np.tanh(s["h"]) @ mind.Wout.T
            alarm[t] = np.abs(jump)
        if lvl in (3, 4, 5):
            # predict the late state, compare with the late reading, correct
            past = push_hist[td] if td >= 0 else np.zeros((T, N))
            if lvl == 5:
                a5 = step5(body, mind, s, t, d, y, past, push_hist, ys, alarm, doubt)
                zf = a5["zf"]
            else:
                A, B = mind.AB
                z = s["z"] @ A.T + past @ B.T
                inn = y - z[:, :N]
                zf = z + inn @ mind.L.T
                s["z"] = zf
                alarm[t] = np.abs(inn) / mind.sd
                if keep_err:
                    doubt[t] = np.abs(inn)
            if keep_err and td >= 0:
                err[t] = np.abs(zf[:, :N] - out["u"][td])
            if mind.uses:
                if lvl == 5:
                    a = a5["a"]
                else:
                    a = -zf @ mind.Fd.T - recent(push_hist, t, d) @ mind.Fp.T
        a = np.clip(a, -body.amax, body.amax)
    out["alarm"], out["err"], out["doubt"] = alarm, err, doubt
    out["state"] = s
    return out


def recent(push_hist, t, d):
    """The star's own last d pushes, newest first, side by side."""
    T = push_hist.shape[1]
    x = np.zeros((d, T, N))
    n = min(d, t + 1)
    x[:n] = push_hist[t - n + 1:t + 1][::-1]
    return x.transpose(1, 0, 2).reshape(T, d * N)


def step5(body, mind, s, t, d, y, past, push_hist, ys, alarm, doubt):
    """Star 5: the same as star 4, plus a running check on its own picture."""
    M = s["minds"]
    if s["stack"] is None:
        s["stack"] = dict(A=np.stack([m["AB"][0] for m in M]), B=np.stack([m["AB"][1] for m in M]),
                          L=np.stack([m["L"] for m in M]), sd=np.stack([m["sd"] for m in M]),
                          Pf=np.stack([m["Pf"] for m in M]), Fd=np.stack([m["Fd"] for m in M]),
                          Fp=np.stack([m["Fp"] for m in M]))
    k = s["stack"]
    mv = lambda G, x: np.matmul(G, x[:, :, None])[:, :, 0]                      # noqa: E731
    z = mv(k["A"], s["z"]) + mv(k["B"], past)
    inn = y - z[:, :N]
    zf = z + mv(k["L"], inn)
    s["z"] = zf
    ratio = np.minimum((inn / k["sd"])**2, 25)
    s["wrong"] += (ratio - s["wrong"]) / 150
    alarm[t] = np.abs(inn) / k["sd"]
    if doubt is not None:
        doubt[t] = np.sqrt(k["Pf"] * np.maximum(s["wrong"], 0.2))
    a = -mv(k["Fd"], zf) - mv(k["Fp"], recent(push_hist, t, d))
    if not mind.first_try:                                # hold back where the picture is failing
        a = a / np.maximum(1, s["wrong"] / 2)**2
    if t > 800 and t % 100 == 0:
        changed = False
        for q, m in enumerate(M):
            changed |= (review_first if mind.first_try else review)(body, m, s["wrong"][q], t, d, ys[:, q], push_hist[:, q])
        if changed:
            s["stack"] = None
            s["wrong"] = np.minimum(s["wrong"], 3)
    return dict(zf=zf, a=a)


def review_first(body, m, wrong, t, d, y, push, W=600, flag=2.5):
    """The first design, kept because of how it fails: it believes whatever it can relearn."""
    bad = np.flatnonzero((wrong > flag) & ~m["distrust"])
    if len(bad) == 0:
        return False
    t0 = max(d + 1, t - W)
    yy = y[t0:t, None]
    # the push that shaped the change read at step t was made d steps before
    pp = push[t0 - d + 1:t - d + 1, None]
    new = learn_rows(body, yy, pp, bad)
    want = np.sqrt(body.noise**2 + 6 * body.blur**2)
    fixed = {i: row for i, row in new.items() if row[2] < 2.0 * want}
    if fixed:
        m["pic"].put(fixed)
        m["relearned"] += len(fixed)
    left = [i for i in bad if i not in fixed]
    if left:
        worst = sorted(left, key=lambda i: -wrong[i])[:4]
        m["distrust"][worst] = True
        m["R"][worst] = (3 * body.su)**2
    return rework(body, m, d)


def review(body, m, wrong, t, d, y, push, W=600, flag=2.5):
    """Is my picture wrong here? Relearn it, then ask: is this part still attached to the rest of me?

    If the relearned links to neighbours I trust are nearly gone, the reading is not of my body: doubt
    the reading and keep the old picture. If they are there but different, I have changed: accept.
    """
    bad = np.flatnonzero((wrong > flag) & ~m["distrust"])
    if len(bad) == 0:
        return False
    t0 = max(d + 1, t - W)
    new = learn_rows(body, y[t0:t, None], push[t0 - d + 1:t - d + 1, None], bad)
    dy = np.diff(y[t0:t], axis=0)
    psh = push[t0 - d + 1:t - d + 1]
    miss = dy[1:] - (dy[:-1] * m["pic"].keep - y[t0:t][1:-1] @ m["pic"].K.T + psh[1:len(dy)] * m["pic"].b)
    old = miss.std(0)                                      # how badly the present picture fits, part by part
    attached = {}
    for i, (idx, co, _) in new.items():
        nb = idx[1:]
        ok = ~m["distrust"][nb]
        was, now = -m["born"].K[i, nb][ok], co[1:-2][ok]
        attached[i] = float(was @ now / (was @ was + 1e-12)) if ok.any() else 1.0
    lost = [i for i in bad if attached[i] < 0.3]
    if lost:
        m["distrust"][lost] = True
        m["R"][lost] = (3 * body.su)**2
        # links to parts I no longer read cannot be judged: go back to what I knew there
        for i in np.flatnonzero(body.A[lost].any(0) | np.isin(np.arange(N), lost)):
            m["pic"].K[i], m["pic"].keep[i], m["pic"].b[i] = m["born"].K[i], m["born"].keep[i], m["born"].b[i]
    else:
        near_blind = body.A[:, m["distrust"]].any(1)
        good = {i: row for i, row in new.items() if row[2] < 0.7 * old[i] and not near_blind[i]}
        if not good:
            return False
        m["pic"].put(good)
        m["relearned"] += len(good)
    return rework(body, m, d)


def rework(body, m, d):
    """Work out sensing and pushing again from the present picture."""
    try:
        L, sd, Pf = filter_gain(body, m["pic"], m["R"])
        Fd, Fp = ahead(m["pic"], act_gain(body, m["pic"]), d)
    except (FloatingPointError, np.linalg.LinAlgError):
        return False
    m.update(L=L, sd=sd, Pf=Pf, Fd=Fd, Fp=Fp, AB=m["pic"].matrices())
    return True


# ------------------------------------------------------------------ scores
def shake(body, o, a=0, b=None):
    """Average energy of motion against the plain star's own noise-only level (1 = normal jitter)."""
    return float((o["v"][a:b]**2).mean()) / body.sv**2


def energy(body, u, v):
    """Energy of motion plus energy stored in the stretched links, per part, same units."""
    f = u @ body.K                        # the last term belongs to moving in steps; without it the sum wobbles
    return ((v**2).mean(-1) + (u * f).mean(-1) - (v * f).mean(-1)) / 2 / body.sv**2


def hushed(body):
    """The same body with the constant shaking switched off, to follow one push cleanly."""
    b = Body.__new__(Body)
    b.__dict__.update(body.__dict__)
    b.noise = 0.0
    return b


def effort(body, o):
    return float((o["act"]**2).mean() / body.sv**2)


def auc(pos, neg):
    x = np.r_[pos, neg]
    order = np.argsort(x, kind="mergesort")
    rk = np.empty(len(x))
    sx = x[order]
    i = 0
    while i < len(x):
        j = i
        while j + 1 < len(x) and sx[j + 1] == sx[i]:
            j += 1
        rk[order[i:j + 1]] = (i + j) / 2 + 1
        i = j + 1
    n1, n0 = len(pos), len(neg)
    return float((rk[:n1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))


def mode_damping(body, g):
    """How fast each way of ringing dies under a late reflex (weak-push theory)."""
    w = np.sqrt(np.linalg.eigvalsh(body.K))
    late = w * (body.d + 1)
    return body.gamma + g[0] * np.cos(late) + g[1] * body.sv / body.su * np.sin(late) / w


def tune(body, k_list=(0.0,)):
    """Reflex settings that keep the star steadiest for its effort.

    Theory ranks a fine grid, then real runs decide between the best few and no reflex.
    """
    x = body.gamma * np.array([0, 0.1, 0.2, 0.4, 0.6, 0.8, 1, 1.5, 2, 3, 5])
    x = np.r_[-x[:0:-1], x]
    cand = []
    for g0 in x:
        for g1 in x:
            m = mode_damping(body, (g0, g1))
            if m.min() > 0.05 * body.gamma:
                cand.append(((body.gamma / m).mean(), (g0, g1)))
    cand = [g for _, g in sorted(cand)[:4]] + [(0.0, 0.0)]
    best = (np.inf, (0.0, 0.0), 0.0)
    for g in cand:
        for k in (k_list if any(g) else (0.0,)):
            o = life(body, Mind(body, 2, g=g, k=k), 12, 4000, 400)
            J = shake(body, o) + body.rho * effort(body, o)
            if np.isfinite(J) and J < best[0]:
                best = (J, g, k)
    return best


class Star:
    """A body plus everything needed to build any of its minds."""

    def __init__(self, seed=0, s=None, tune_reflex=True):
        self.seed = seed
        self.body = Body(seed, s)
        self.pic = infancy(self.body, seed)
        if tune_reflex:
            _, self.g1, _ = tune(self.body)
            _, self.g2, self.k2 = tune(self.body, (0.0, 1.0, 2.0))
        else:
            self.g1 = self.g2 = (0.0, 0.0)
            self.k2 = 0.0

    def mind(self, name, pic=None):
        b = self.body
        if name == 0:
            return None
        if name == 1:
            return Mind(b, 1, g=self.g1)
        if name in (2, 3, "timer", "habit"):
            return Mind(b, name, self.pic, g=self.g2, k=self.k2)
        if name in (4, 5):
            return Mind(b, name, pic or self.pic)
        if name == "5 first try":
            return Mind(b, 5, self.pic, first_try=True)
        if name == "busy":
            m = Mind(b, "busy", seed=self.seed)
            target = effort(b, life(b, self.mind(4), 6, 1500, 401))
            for _ in range(4):
                m.gain *= np.sqrt(target / effort(b, life(b, m, 6, 1500, 401)))
            return m
        raise ValueError(name)
