"""Level 5 - both directions: what a mind does to a hole, and whether a hole could have one.
Status: [Proposed here] (labels as in the README's label table).

This study's author asked on 26 December 2026 how consciousness emerging from a
fundamental layer would affect black holes. Inward, the layer can carry energy,
information or neither:
  * energy: the hole grows by it, and mergers and calorimeters limit it;
  * information: a hole of temperature T_H cannot take in a bit for less than
        E = k_B T_H ln 2,   T_H = hbar c^3 / (8 pi G M k_B),
    or its area would stop keeping count (the generalised second law);
  * neither: mass, spin and tone stay the same and nothing can show it.
Outward, could the hole host a mind? It has room, S, and speed, but its memory
is the trouble: a simple record fades by a factor e in 2 r_s / c while the hole
needs 2 (r_s / c) ln S to act as a whole, so
    memory / moment = 1 / ln S,
the same clocks as section 16. A small simulation shows the two kinds of matter:
random reversible gates (a hole-like mixer) and a noisy net whose nodes copy the
majority of their neighbours (a brain-like keeper), each holding one written bit.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import C, G, HBAR, KB, np, plt, quick_flag, rng, savefig  # noqa: E402

M_SUN, YEAR = 1.98847e30, 3.156e7
BODY, BRAIN_CAP, BRAIN_MAP = 70.0, 2.9e42, 1e15        # kg; bits at the Bekenstein bound (toy 16.4); illustrative map
DM_REM, M1, M2, M_REM = 1.05, 33.6, 32.2, 62.7         # GW250114, suns
TONE_ERR = 0.02                                        # fractional error on the tone, GW250114
BLUE, ORANGE = "#257de0", "#f47230"


def entropy(M):
    return 4 * np.pi * G * M ** 2 / (HBAR * C)


def t_hawking(M):
    return HBAR * C ** 3 / (8 * np.pi * G * M * KB)


def energy_per_bit(M):
    return KB * t_hawking(M) * np.log(2)


def mixer(n, steps, trials, g):
    """Share of trials in which a simple vote over the bits still reads the written bit."""
    ok = np.zeros(steps + 1)
    for _ in range(trials):
        bit = g.integers(2)
        x = np.where(g.random(n) < 0.1, 1 - bit, bit)
        for s in range(steps + 1):
            ok[s] += (2 * x.sum() > n) == bool(bit)
            for _ in range(n // 2):
                a, b, c = g.choice(n, 3, replace=False)
                x[c] ^= (x[a] ^ g.integers(2)) & (x[b] ^ g.integers(2))
                x[a], x[b] = x[b] ^ g.integers(2) * x[c], x[a]
    return ok / trials


def keeper(n, steps, trials, g, noise=0.1, k=9):
    ok = np.zeros(steps + 1)
    for _ in range(trials):
        bit = g.integers(2)
        x = np.where(g.random(n) < 0.1, 1 - bit, bit)
        links = np.array([g.choice(n, k, replace=False) for _ in range(n)])
        for s in range(steps + 1):
            ok[s] += (2 * x.sum() > n) == bool(bit)
            x = (2 * x[links].sum(axis=1) > k).astype(int)
            x = np.where(g.random(n) < noise, 1 - x, x)
    return ok / trials


def main(quick=False):
    M = 10 * M_SUN
    print("Inward: what a mind does to the hole it falls into (10 Msun)")
    print("  if the layer carries energy")
    lost = M1 + M2 - M_REM
    print(f"    a whole person adds {BODY / M:.1e} of the hole's mass; mergers balance to about {DM_REM / (M1 + M2):.1%}"
          f" ({lost:.1f} suns leave as waves, as predicted)")
    joule = 1.0 * 8 * 3600
    print(f"    nearer home, a one-watt gap over a night's sleep is {joule:.0f} J, or {joule / C ** 2:.1e} kg: any energy that comes and")
    print(f"    goes with awareness is below that, {joule / C ** 2 / BODY:.0e} of the body, so the hole cannot notice")
    print("  if it carries information")
    e = energy_per_bit(M)
    for lab, bits in (("a brain's wiring map", BRAIN_MAP), ("the most a brain could hold", BRAIN_CAP)):
        print(f"    {lab:28s} {bits:.1e} bits cannot enter for less than {bits * e:.1e} J ({bits * e / C ** 2:.1e} kg)")
    s_body = 8 * np.pi * G * M * BODY / (HBAR * C) / np.log(2)
    print(f"    the body's own mass already adds {s_body:.1e} bits of entropy, so a mind's bits are lost in the count")
    print("    a layer with information and no energy at all would break the second law for holes: a real, if remote, test")
    print("  if it carries neither")
    print(f"    mass, spin and tone are untouched. Real tones match two-number holes to about {TONE_ERR:.0%}, so no third quantity shows,")
    print("    and a layer like this could never be caught by any black hole")

    print("\nOutward: could a hole have a mind of its own?")
    print(f"  {'hole':9s} {'room (bits)':>12s} {'one whole moment':>17s} {'simple memory':>14s} {'memory/moment':>14s} {'moments in its life':>20s}")
    for name, m in (("10 Msun", 10), ("Sgr A*", 4.3e6), ("M87*", 6.5e9)):
        Mh = m * M_SUN
        rc, S = 2 * G * Mh / C ** 3, entropy(Mh)
        mom, mem = 2 * rc * np.log(S), 2 * rc
        life = 8895 * G ** 2 * Mh ** 3 / (HBAR * C ** 4)
        print(f"  {name:9s} {S / np.log(2):12.1e} {mom:15.3g} s {mem:12.3g} s {mem / mom:14.4f} {life / mom:20.1e}")
    print(f"  a person: one moment 0.3 s, working memory about 10 s: ratio {10 / 0.3:.0f}, and lifelong memory is billions")
    print("  Room: yes, more than anything. Acting as one: yes. Time: yes. Keeping anything in mind: no.")
    print("  It forgets a simple mark about 200 times faster than it can respond as a whole.")

    g = rng(41)
    n, steps, tr = 45, 24, (60 if quick else 400)
    a, b = mixer(n, steps, tr, g), keeper(n, steps, tr, g)
    print(f"\nOne written bit, read by a simple vote: mixer {a[0]:.2f} at the start, {a[4]:.2f} after 4 steps, {a[-1]:.2f} after {steps};"
          f" keeper {b[-1]:.2f} after {steps}")
    print("  the mixer never destroys the bit (every gate can be undone); it only makes it unreadable by anything simple")

    fig, ax = plt.subplots(1, 2, figsize=(12.6, 4.5))
    q = ax[0]
    t = np.arange(steps + 1)
    q.plot(t, b, "o-", color=BLUE, lw=2, ms=5, label="brain-like: copies its neighbours")
    q.plot(t, a, "o-", color=ORANGE, lw=2, ms=5, label="hole-like: mixes everything")
    q.axhline(0.5, color="k", lw=1, ls="--")
    q.text(steps, 0.515, "pure guessing", fontsize=8, ha="right")
    q.set(xlabel="steps after one bit is written", ylabel="chance of still reading it", ylim=(0.4, 1.12),
          title="A perfect mixer cannot keep anything in mind")
    q.legend(fontsize=8, frameon=False, loc="upper right", ncol=2)
    w = ax[1]
    ms = np.logspace(0.5, 10, 50)
    w.semilogx(ms, 1 / np.log(entropy(ms * M_SUN)), color=ORANGE, lw=2)
    w.set_yscale("log")
    w.axhline(10 / 0.3, color=BLUE, lw=2)
    w.axhline(1, color="k", lw=1, ls="--")
    w.text(4, 45, "a person (working memory)", fontsize=8)
    w.text(4, 1.2, "needed: memory outlasts one moment", fontsize=8)
    w.text(4, 0.0085, "black holes of every size", fontsize=8)
    w.set(xlabel="mass of the hole (suns)", ylabel="memory time / time to act as one", ylim=(1e-3, 300),
          title="Why a hole is not a mind like ours")
    for z in ax:
        z.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
