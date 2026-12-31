"""Level 3 - what telling leaves out: how much of an inside stays private after everything is told.
Status: [Proposed here] (labels as in the README's label table).

A hole's inside is private because no signal leaves. A person can send signals, but
only about how experiences relate: this looks more like that than like the other.
So what stays private is whatever relabelling leaves every such judgement the same.
With candidate relabellings pi of a set with distances D, told by N judgements of
noise s,
    P(pi) ~ exp(-N <(D - D_pi)^2> / 2 s^2),   private bits = entropy of P.
Three sets: an even ring of 12 hues, an even scale of 12 loudnesses, and 125 real
screen colours placed by CIELAB, whose relabellings are every 10 degree turn of the
hue circle, with and without a mirror and a light-dark swap, each colour going to
the nearest free real colour. Two people's labels cannot be compared directly, so
this is also the test of "is my red your red" (after Palmer 1999, Kawakita 2025).
"""
import os
import sys

from scipy.optimize import linear_sum_assignment

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig  # noqa: E402

NOISE = (0.1, 0.2, 0.4)                  # rating noise as a share of the largest distance; assumed range
HOLE_BITS = 5e80                         # GW250114 remnant (toy 45.5)
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"


def lab(rgb):
    c = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    m = np.array([[0.4124564, 0.3575761, 0.1804375], [0.2126729, 0.7151522, 0.0721750], [0.0193339, 0.1191920, 0.9503041]])
    w = c @ m.T / np.array([0.95047, 1.0, 1.08883])
    f = np.where(w > 216 / 24389, np.cbrt(w), (24389 / 27 * w + 16) / 116)
    return np.stack([116 * f[:, 1] - 16, 500 * (f[:, 0] - f[:, 1]), 200 * (f[:, 1] - f[:, 2])], 1)


def dist(x):
    d = np.sqrt(((x[:, None] - x[None]) ** 2).sum(-1))
    return d / d.max()


def misfits(d, perms):
    return np.array([((d - d[np.ix_(p, p)]) ** 2).mean() for p in perms])


def ring(n):
    a = 2 * np.pi * np.arange(n) / n
    perms = [(s * np.arange(n) + k) % n for s in (1, -1) for k in range(n)]
    return dist(np.stack([np.cos(a), np.sin(a)], 1)), perms


def scale(n):
    return dist(np.arange(n, dtype=float)[:, None]), [np.arange(n), np.arange(n)[::-1]]


def colours(k, step):
    g = np.linspace(0, 1, k)
    x = lab(np.array([(r, gg, b) for r in g for gg in g for b in g]))
    perms, names = [], []
    for flip in (False, True):
        for mirror in (False, True):
            for deg in range(0, 360, step):
                t = np.radians(deg)
                a, b = x[:, 1], x[:, 2] * (-1 if mirror else 1)
                y = np.stack([100 - x[:, 0] if flip else x[:, 0], a * np.cos(t) - b * np.sin(t), a * np.sin(t) + b * np.cos(t)], 1)
                cost = ((y[:, None] - x[None]) ** 2).sum(-1)
                p = linear_sum_assignment(cost)[1]
                if any((p == q).all() for q in perms):       # a small turn can snap back to where it began
                    continue
                perms.append(p)
                names.append(f"turn {deg}{', mirrored' if mirror else ''}{', light and dark swapped' if flip else ''}")
    return dist(x), perms, names


def private_bits(m, n_judge, noise):
    w = np.exp(-n_judge * (m - m.min()) / (2 * noise ** 2))
    p = w / w.sum()
    return float(-(p[p > 0] * np.log2(p[p > 0])).sum())


def main(quick=False):
    d_ring, p_ring = ring(12)
    d_scale, p_scale = scale(12)
    d_col, p_col, names = colours(4 if quick else 5, 30 if quick else 10)
    m_ring, m_scale, m_col = misfits(d_ring, p_ring), misfits(d_scale, p_scale), misfits(d_col, p_col)
    order = np.argsort(np.round(m_col, 9), kind="stable")     # equal misfits keep their listed order on every machine
    print(f"  candidate relabellings: ring {len(p_ring)}, scale {len(p_scale)}, real colours {len(p_col)}")
    print("  best false relabellings of real colours, root-mean-square misfit as a share of the largest distance:")
    for k in order[1:5]:
        print(f"    {names[k]}: {np.sqrt(m_col[k]):.3f}")
    for s in NOISE:
        need = 2 * s ** 2 * np.log(100) / m_col[order[1]]
        print(f"  at noise {s}: {need:,.0f} judgements make the truth 100 times likelier than the best false one")
    end = [private_bits(m, 1e6, 0.2) for m in (m_ring, m_scale, m_col)]
    print(f"  bits left private after a million judgements: ring {end[0]:.2f}, scale {end[1]:.2f}, real colours {end[2]:.2f}; a 63-sun hole {HOLE_BITS:.0e}")

    fig, ax = plt.subplots(figsize=(10.5, 5.4))
    n = np.logspace(0, 6, 160)
    for m, c, name in ((m_ring, ORANGE, "an even ring of hues"), (m_scale, AQUA, "an even scale of loudness"), (m_col, BLUE, "real colours")):
        y = [private_bits(m, k, 0.2) for k in n]
        ax.plot(n, y, color=c, lw=2)
        at = 40 if m is m_col else -1
        ax.annotate(name, (n[at], y[at]), xytext=(6, 6) if at > 0 else (-4, 8), textcoords="offset points", ha="left" if at > 0 else "right", fontsize=10)
    lo, hi = [np.array([private_bits(m_col, k, s) for k in n]) for s in (NOISE[0], NOISE[2])]
    ax.fill_between(n, lo, hi, color=BLUE, alpha=0.14, lw=0)
    ax.set_xscale("log")
    ax.set_xlabel("judgements told, of the kind \"this looks more like that\"\nBand: noisier or steadier judges. What a matching experience feels like is not on this chart.")
    ax.set_ylabel("bits that telling still leaves private")
    ax.set_ylim(-0.15, 7.7)
    ax.grid(color="#efefec", lw=0.8)
    for s in ("right", "top"):
        ax.spines[s].set_visible(False)
    fig.suptitle("[Proposed here] Uneven experiences can be told apart from outside; perfectly even ones can't", fontsize=11.5, x=0.01, ha="left")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
