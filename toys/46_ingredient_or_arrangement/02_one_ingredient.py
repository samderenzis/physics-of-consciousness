"""Level 2 - one ingredient, six arrangements: what whole appears when every part is the same?
Status: [Speculative]. It extends toy 7.4, where identical micro-subjects align.

Every part is identical: a two-state unit carrying the same speck of ingredient. Every part feels
the same total pull from 40 partners, at the same temperature. Only the arrangement differs:
  gas         fresh random partners at every step (the inside of a star, a flame)
  churned     fixed neighbours, with 5 % of the parts swapped about a step (a star's magnetic patches)
  crystal     fixed neighbours, all links alike (a bell, a magnet, a frozen white dwarf)
  brain-like  fixed partners, links set by what the parts did together before
  stirred     the brain-like links, with the parts swapped about as in the churned case
  scrambled   the brain-like links shuffled: same strengths, no history
Each is asked whether a shared order appears, and how many separate patterns it can hold.
That a shared order is what a whole mind would look like is assumed and not known.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, savefig  # noqa: E402
from _phi import phi  # noqa: E402

N, Z, PATTERNS = 900, 40, 5
SIDE = 30
HEAT = 0.2                                            # temperature, as a share of the pull
KINDS = ["gas", "churned", "crystal", "brain-like", "stirred", "scrambled"]


def neighbours_grid():
    """The 40 nearest sites on a 30 by 30 sheet that wraps round."""
    d = [(i * i + j * j, i, j) for i in range(-5, 6) for j in range(-5, 6) if (i, j) != (0, 0)]
    d = sorted(d)[:Z]
    ii, jj = np.divmod(np.arange(N), SIDE)
    return np.stack([((ii + a) % SIDE) * SIDE + (jj + b) % SIDE for _, a, b in d], 1)


def build(kind, r):
    pats = r.choice([-1, 1], size=(PATTERNS, N))
    if kind in ("crystal", "churned", "gas"):
        return neighbours_grid(), np.ones((N, Z)), pats
    nb = np.stack([r.choice(np.delete(np.arange(N), i), Z, replace=False) for i in range(N)])
    J = sum(p[:, None] * p[nb] for p in pats) / np.sqrt(PATTERNS)
    J = J / np.abs(J).mean()                       # same average strength per link as the others
    if kind == "scrambled":
        J = r.permuted(J.ravel()).reshape(J.shape)
    return nb, J, pats


def step(s, kind, nb, J, T, r, churn):
    if kind == "gas":
        nb = r.integers(0, N, size=(N, Z))
    if kind in ("churned", "stirred"):                          # swap a share of the parts about
        k = r.binomial(N, churn) // 2 * 2
        if k:
            a = r.choice(N, k, replace=False)
            s = s.copy()
            s[a] = s[np.roll(a, k // 2)]
    upd = r.random(N) < 0.5                        # half the parts update at a time
    h = (J * s[nb]).mean(1)
    new = np.where(r.random(N) < 1 / (1 + np.exp(-2 * h / T)), 1, -1)
    return np.where(upd, new, s)


def trial(kind, T, r, steps=150, churn=0.05, relink=0.0):
    nb, J, pats = build(kind, r)
    first = nb.copy()
    s = r.choice([-1, 1], N)                       # 1. from noise: does a whole appear?
    for _ in range(steps):
        s = step(s, kind, nb, J, T, r, churn)
    uniform = abs(s.mean())
    best = np.abs(pats @ s).max() / N
    order = max(uniform, best) if kind in ("brain-like", "stirred") else uniform
    held, kept = 0, []                             # 2. set each of five patterns going: does it hold?
    for p in pats:
        nb = first.copy()
        s = np.where(r.random(N) < 0.15, -p, p)    # started with 15 % of the parts wrong
        for _ in range(steps):
            if relink:                             # a share of the links lets go and grabs a new partner
                nb = np.where(r.random(nb.shape) < relink, r.integers(0, N, nb.shape), nb)
            s = step(s, kind, nb, J, T, r, churn)
        m = (p @ s) / N
        kept.append(m)
        held += m > 0.7
    return order, held, float(np.mean(kept))


def gates():
    """Four identical gates, wired three ways, on the study's own integration measure."""
    def f(x):
        return 1 / (1 + np.exp(-3 * x))

    def spin(b, i):
        return 2 * b[i] - 1
    loop = [lambda b, i=i: f(spin(b, (i - 1) % 4) + spin(b, (i + 1) % 4)) for i in range(4)]
    chain = [lambda b: 0.5] + [lambda b, i=i: f(2 * spin(b, i - 1)) for i in range(1, 4)]
    crowd = [lambda b: 0.5 for _ in range(4)]         # a partner drawn from a crowd says nothing on average
    return (("wired in a loop", loop), ("one-way chain", chain), ("partners from a crowd", crowd))


def main(quick=False):
    r = rng(7)
    reps = 3 if quick else 12
    out = {}
    print("  same parts, same pull, same temperature")
    print("  arrangement   shared order   patterns held   match after 150 steps")
    for k in KINDS:
        out[k] = np.array([trial(k, HEAT, r) for _ in range(reps)]).mean(0)
        print(f"  {k:12s}  {out[k][0]:8.2f}       {out[k][1]:4.1f} of 5       {out[k][2]:8.2f}")
    moved = [0, 0.001, 0.003, 0.01, 0.03, 0.1]
    half = max(2, reps // 3)
    parts = [np.mean([trial("stirred", HEAT, r, churn=x)[2] for _ in range(half)]) for x in moved]
    links = [np.mean([trial("brain-like", HEAT, r, relink=x)[2] for _ in range(half)]) for x in moved]
    print("  brain-like links: how much of a pattern is left when a share moves at every step")
    print("  share moved      " + "".join(f"{100 * x:6.1f}%" for x in moved))
    print("  the parts move   " + "".join(f"{x:7.2f}" for x in parts))
    print("  the links move   " + "".join(f"{abs(x) if abs(x) < 0.005 else x:7.2f}" for x in links))
    print("  four identical gates, integration in bits: "
          + ", ".join(f"{name} {float(phi(g, eps=1e-6)[0]):.2f}" for name, g in gates()))

    fig, (a, b) = plt.subplots(1, 2, figsize=(12.5, 4.8), gridspec_kw=dict(width_ratios=[1.15, 1]))
    rows = [("brain-like", "brain-like, links set by history"), ("stirred", "same, parts swapped about"),
            ("scrambled", "same, links shuffled"), ("crystal", "bell or crystal"),
            ("churned", "star's surface, parts swapped"), ("gas", "star's inside, new partners always")]
    for i, (k, _) in enumerate(rows[::-1]):
        a.barh(i + 0.19, out[k][0], 0.32, color="#8a8a8a", label="a shared order appears" if i == 0 else None)
        a.barh(i - 0.19, out[k][1] / PATTERNS, 0.32, color="#257de0", label="separate patterns it can hold" if i == 0 else None)
        a.text(out[k][0] + 0.02, i + 0.19, f"{out[k][0]:.2f}", va="center", fontsize=9)
        a.text(out[k][1] / PATTERNS + 0.02, i - 0.19, f"{out[k][1]:.0f} of 5", va="center", fontsize=9)
    a.set_yticks(range(6), [t for _, t in rows[::-1]])
    a.set(xlim=(0, 1.2), xticks=[])
    a.legend(loc="lower left", bbox_to_anchor=(0, 1.0), ncol=2, frameon=False, fontsize=9)
    x = np.arange(len(moved))
    b.plot(x, parts, "-o", color="#257de0", lw=2)
    b.plot(x, links, "-o", color="#f47230", lw=2)
    b.text(3.1, 1.0, "parts keep moving", fontsize=10)
    b.text(3.1, 0.06, "links keep moving", fontsize=10)
    b.set_xticks(x, ["none", "0.1 %", "0.3 %", "1 %", "3 %", "10 %"])
    b.set(ylim=(-0.05, 1.1), xlabel="share that moves at every step", ylabel="how much of a pattern is left")
    for q in (a, b):
        q.spines[["top", "right"]].set_visible(False)
    fig.suptitle("[Speculative] A whole appears in all of them but the shuffled one; only the brain-like links hold several, and only while the links stay", fontsize=10.5, x=0.01, ha="left")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
