"""Level 3 - what a black hole still says about its past: one hole, a crowd of holes, and the first giants.
Status: [Proposed here] for the memory test; the remnant formulas and the growth law are established.

Two black holes merge, and what is left is a mass and a spin. The toy asks three things. How many
mergers until two opposite families look the same? How well can the parents be worked out from one
child? How many holes must be seen before the crowd says which kind of family it came from?
Then it runs two giant holes of the young universe backwards to their seeds, at the fastest steady
feeding rate, and shows how a ceiling on their size hides the seed again.
Remnant spin: Barausse & Rezzolla 2009. Remnant mass: Barausse, Morozova & Rezzolla 2012.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, savefig  # noqa: E402

H0 = 67.4 / 3.0856775814913673e19
OM, OR = 0.315, 9.2e-5
OL = 1 - OM - OR
MYR = 3.15576e13
# name, redshift, mass in Suns, source key
GIANTS = [("QSO1", 7.04, 5.0e7), ("J0313", 7.642, 1.6e9)]
LABEL = {"QSO1": "50 million Suns", "J0313": "1.6 billion Suns"}
T_SEED_Z = 25


def remnant(m1, m2, a1, a2, c1, c2, c12):
    """Final mass and spin. c1, c2: cosines to the orbit; c12: cosine between spins."""
    q = m2 / m1
    nu = q / (1 + q) ** 2
    s4, s5, t0, t2, t3 = -0.1229, 0.4537, -2.8904, -3.5171, 2.5763
    A = a1 * a1 + a2 * a2 * q ** 4 + 2 * a1 * a2 * q * q * c12
    along = a1 * c1 + a2 * c2 * q * q
    ell = (s4 / (1 + q * q) ** 2 * A + (s5 * nu + t0 + 2) / (1 + q * q) * along
           + 2 * math.sqrt(3) + t2 * nu + t3 * nu * nu)
    af = np.sqrt(np.maximum(A + 2 * along * ell * q + ell ** 2 * q * q, 0)) / (1 + q) ** 2
    at = np.clip(along / (1 + q) ** 2, -0.998, 0.998)
    z1 = 1 + np.cbrt(1 - at * at) * (np.cbrt(1 + at) + np.cbrt(1 - at))
    z2 = np.sqrt(3 * at * at + z1 * z1)
    risco = 3 + z2 - np.sign(at) * np.sqrt((3 - z1) * (3 + z1 + 2 * z2))
    e_isco = np.sqrt(1 - 2 / (3 * risco))
    lost = (1 - e_isco) * nu + 4 * nu * nu * (4 * 0.04827 + 16 * 0.01707 * at * (at + 1) + e_isco - 1)
    return (m1 + m2) * (1 - lost), np.clip(af, 0, 0.998)


def merge(r, a, n, qmin=0.5):
    """One generation: random partners from the same pool, random directions."""
    i, j = r.integers(0, len(a), n), r.integers(0, len(a), n)
    u = r.normal(size=(2, n, 3))
    u /= np.linalg.norm(u, axis=2, keepdims=True)
    q = r.uniform(qmin, 1, n)
    m, af = remnant(np.ones(n), q, a[i], a[j], u[0, :, 2], u[1, :, 2], (u[0] * u[1]).sum(1))
    return m / (1 + q), af


def entropy(m, a):
    """Horizon entropy in units of the Boltzmann constant; m in solar masses."""
    return 1.049e77 * m * m * (1 + np.sqrt(1 - a * a)) / 2


def age_myr(z):
    from scipy.integrate import quad
    f = lambda a: 1 / (a * H0 * math.sqrt(OM * a ** -3 + OR * a ** -4 + OL))
    return quad(f, 0, 1 / (1 + z), limit=200)[0] / MYR


def efold(eps=0.1, edd=1.0):
    return 450 * eps / (1 - eps) / edd


def giants():
    """The two giants run back to their seeds, and the ceiling that hides a seed."""
    print("  4. the first giants, run backwards")
    t0 = age_myr(T_SEED_Z)
    print(f"age at redshift {T_SEED_Z}: {t0:.0f} million years; one e-fold {efold():.0f} million years")
    print("  hole      age seen   e-folds   seed needed: non-stop feeding / half-rate / inefficient (5.7 %)")
    for name, z, m in GIANTS:
        t = age_myr(z)
        s = [m * math.exp(-(t - t0) / efold(e, f)) for e, f in ((0.1, 1), (0.1, 0.5), (0.057, 1))]
        print(f"  {name:8s} {t:7.0f}   {(t - t0) / efold():7.1f}   {s[0]:10.3g} / {s[1]:10.3g} / {s[2]:10.3g} Suns")
    print("Why the seed cannot be read off today: feeding with a ceiling of 4 million Suns (our own galaxy's hole)")
    cap, seeds = 4.0e6, (1e2, 1e5)
    for t in (300, 500, 700, 900, 1200):
        m = [cap / (1 + (cap / s - 1) * math.exp(-t / efold())) for s in seeds]
        print(f"  after {t:5d} million years of feeding: {m[0]:.4g} and {m[1]:.4g} Suns, differing by {100 * (m[1] / m[0] - 1):.3g} %")
    return t0


def main(quick=False):
    r = rng(41)
    n = 40_000 if quick else 200_000
    mf, af = remnant(np.array([1.0]), np.array([1.0]), *[np.array([0.0])] * 5)
    print(f"check: equal, unspinning parents give spin {af[0]:.4f} (0.6864 in full simulations), {100 * (1 - mf[0] / 2):.1f} % of mass lost")
    assert abs(af[0] - 0.6864) < 0.01

    print("1. Two families, begun with no spin and with nearly full spin")
    pools = {"parents never spinning": np.zeros(n), "parents spinning at 95 %": np.full(n, 0.95)}
    hist = {k: [v] for k, v in pools.items()}
    for g in range(3):
        for k in hist:
            hist[k].append(merge(r, hist[k][-1], n)[1])
    bins = np.linspace(0, 1, 41)
    keys = list(hist)
    for g in range(4):
        x, y = hist[keys[0]][g], hist[keys[1]][g]
        hx, hy = (np.histogram(v, bins)[0] / n for v in (x, y))
        gap = 0.5 * np.abs(hx - hy).sum()
        print(f"  after {g} mergers: spins {x.mean():.3f} ({x.std():.3f}) and {y.mean():.3f} ({y.std():.3f}), families still tellable apart {100 * gap:5.1f} %")

    print("2. One child, seen perfectly: how well are the parents known?")
    m1 = r.uniform(5, 50, n)
    q = r.uniform(0.2, 1, n)
    a1, a2 = r.uniform(0, 0.95, (2, n))
    u = r.normal(size=(2, n, 3))
    u /= np.linalg.norm(u, axis=2, keepdims=True)
    M, chi = remnant(m1, q * m1, a1, a2, u[0, :, 2], u[1, :, 2], (u[0] * u[1]).sum(1))
    target = np.median(M), 0.69
    near = (np.abs(M / target[0] - 1) < 0.02) & (np.abs(chi - target[1]) < 0.01)
    for name, v in (("heavier parent's mass", m1), ("mass ratio", q), ("heavier parent's spin", a1), ("lighter parent's spin", a2)):
        lo, hi = np.percentile(v[near], [5, 95])
        full = np.percentile(v, 95) - np.percentile(v, 5)
        print(f"  {name:24s} 90 % range {lo:6.2f} to {hi:6.2f}, {100 * (hi - lo) / full:4.0f} % as wide as before looking")
    print(f"  ({near.sum()} matching families, child of {target[0]:.0f} solar masses)")
    both = entropy(m1, a1) + entropy(q * m1, a2)
    grow = entropy(M, chi) / both
    print(f"  entropy always rises: median factor {np.median(grow):.2f}, smallest {grow.min():.2f}")
    assert grow.min() > 1

    print("3. How many holes until the crowd gives its history away? (spin read only to 0.25)")
    first = np.abs(r.beta(1.6, 5, n) + r.normal(0, 0.25, n))
    second = np.abs(merge(r, r.beta(1.6, 5, n), n)[1] + r.normal(0, 0.25, n))
    b = np.linspace(0, 2.0, 81)
    p1, p2 = ((np.histogram(v, b)[0] + 0.5) / n for v in (first, second))
    k = np.arange(1, 13)
    right = []
    for size in k:
        ok = 0.0
        for src, sign in ((first, 1), (second, -1)):
            draw = src[r.integers(0, n, (20_000, size))]
            idx = np.clip(np.digitize(draw, b) - 1, 0, len(p1) - 1)
            ok += 0.5 * np.mean(sign * np.log(p1[idx] / p2[idx]).sum(1) > 0)
        right.append(ok)
    print("  holes seen   right guess (all from stars, or all from earlier mergers)")
    for s, v in zip(k, right):
        print(f"  {s:10d}   {100 * v:6.2f} %")
    t0 = giants()

    fig, (ax, bx, cx) = plt.subplots(1, 3, figsize=(15, 4.6))
    for k_, col in zip(keys, ("#2a78d6", "#e0662f")):
        h = hist[k_]
        ax.fill_between(range(4), [np.percentile(v, 5) for v in h], [np.percentile(v, 95) for v in h], color=col, alpha=0.18, lw=0)
        ax.plot(range(4), [np.median(v) for v in h], "o-", color=col, lw=2)
    ax.text(0.35, 0.02, "began with no spin", color="#2a78d6", fontsize=10)
    ax.text(0.30, 0.95, "began near full spin", color="#e0662f", fontsize=10)
    ax.set_xticks(range(4), ["start", "1 merger", "2 mergers", "3 mergers"])
    ax.set_ylabel("spin of the hole (0 none, 1 the most possible)")
    ax.set_ylim(-0.03, 1.03)
    ax.set_title("Two opposite pasts become one present", fontsize=11, loc="left")
    bx.plot(k, 100 * np.array(right), "o-", color="#2a78d6", lw=2)
    bx.axhline(50, color="#999", lw=1, ls="--")
    bx.text(12, 51, "a coin toss", ha="right", fontsize=9, color="#777")
    bx.set_ylim(45, 101)
    bx.set_xlabel("number of holes measured")
    bx.set_ylabel("guesses about their history that are right (%)")
    bx.set_title("A crowd remembers what one hole forgets", fontsize=11, loc="left")
    for (name, z, m), col in zip(GIANTS, ("#2a78d6", "#e0662f")):
        t = np.linspace(t0, age_myr(z), 100)
        for f, ls in ((1.0, "-"), (0.5, "--")):
            cx.semilogy(t, m * np.exp(-(t[-1] - t) / efold(edd=f)), color=col, ls=ls, lw=2)
        cx.plot(t[-1], m, "o", color=col, ms=9)
        cx.annotate(f"{name}\n{LABEL[name]}", (t[-1], m), xytext=(-8, 8), textcoords="offset points", ha="right", fontsize=9, color=col)
    cx.axhspan(10, 1000, color="#bbb", alpha=0.3, lw=0)
    cx.axhspan(1e4, 1e6, color="#ddc97a", alpha=0.35, lw=0)
    cx.text(765, 100, "left by a first star", fontsize=9, ha="right", va="center")
    cx.text(765, 1.2e4, "left by a whole gas cloud", fontsize=9, ha="right", va="bottom")
    cx.set_xlim(t0, 775)
    cx.set_ylim(5, 2e11)
    cx.set_xlabel("age of the universe (million years)")
    cx.set_ylabel("mass (Suns)")
    cx.set_title("Backwards: solid, feeding non-stop; dashed, half rate", fontsize=10, loc="left")
    for a in (ax, bx, cx):
        a.grid(color="#e6e6e2", lw=0.8)
        a.set_axisbelow(True)
        a.spines[["top", "right"]].set_visible(False)
    fig.suptitle("[Proposed here] One black hole forgets its past, a crowd of them remembers it, and the first giants keep theirs open", fontsize=12, x=0.01, ha="left")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
