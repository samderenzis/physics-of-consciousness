"""Level 4 - Two halves of one silence: cut a perfectly quiet thing in two and both sides are noisy, hottest at the cut.
Status: [Proposed here] Both sides noisy and the whole silent is established and measured. A tunnel or a death made of it is this study's play.

MEASURED. Six atoms in a row: every part looked warm and disordered while the whole stayed in one pure state (Kaufman et al. 2016). In 51
trapped ions the noise of a piece had a temperature that varies from place to place, as theory asks (Joshi et al. 2023).
BORROWED. The noise at a distance d from the cut has the temperature hbar c / (2 pi k d) (Unruh 1976; Bisognano & Wichmann 1975-76). In the
simplest black hole with two outsides, the two noisy halves are joined by a neck as wide as the noise is strong (Maldacena 2001).
STRETCHED. This side and the other are the two halves. The noise is not dirt on the window but the mark of the cut. Whoever holds on to a
place on one side hears it, and whoever lets go hears nothing. Rival: the same two noises with no link. Then there is no neck.
Run as linked AND touching, which is an extra assumption, because a neck that is only linked lets nobody through.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _account_tools import NEAR_DEATH, accounts  # noqa: E402
from _common import C, HBAR, KB, np, plt, quick_flag, rng, toy_title  # noqa: E402
from _view import say, sky, strip, verdict  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402


def ground(n):
    """A chain of n places holding n/2 particles in its lowest, silent state: who shares with whom."""
    k = np.arange(1, n // 2 + 1)
    s = np.sqrt(2 / (n + 1)) * np.sin(np.pi * np.outer(np.arange(1, n + 1), k) / (n + 1))
    return s @ s.T


def disorder(c):
    """Entropy in bits of a piece of that state."""
    v = np.clip(np.linalg.eigvalsh((c + c.T) / 2), 1e-15, 1 - 1e-15)
    return float(-(v * np.log2(v) + (1 - v) * np.log2(1 - v)).sum())


def warmth(n):
    """Temperature of the right half's noise at each link, from the state itself, and what theory asks."""
    h = n // 2
    v, w = np.linalg.eigh(ground(n)[h:, h:])
    v = np.clip(v, 1e-15, 1 - 1e-15)
    g = (w * np.log((1 - v) / v)) @ w.T
    d = np.arange(1, h)
    return d, 1 / (2 * np.abs(np.diag(g, 1))), 1 / (2 * n * np.sin(np.pi * d / n))


def swing(n):
    """How much the number of particles wobbles in each half, and in both together."""
    c, h = ground(n), n // 2
    left, right = (float(np.trace(a) - np.sum(a * a)) for a in (c[:h, :h], c[h:, h:]))
    both = left + right - 2 * float(np.sum(c[:h, h:] ** 2))
    return left, right, both


def neck(x, S, linked=True):
    """The neck from a fixed place: it fills arcsin(linked noise over the most the place allows)."""
    a = np.degrees(np.arcsin(np.clip(x, 0, 1)))
    return np.array([np.where(S["theta"] < q, 1.0, 0.02) * S["ok"] if linked and q > 0 else 0.0 * S["ok"] for q in a]), a


def main(quick=False):
    print(toy_title(__file__))
    for n in (8, 40, 200):
        c = ground(n)
        print(f"a silent chain of {n:3d}: disorder of the whole {abs(disorder(c)):.2f} bits, of the left half {disorder(c[:n // 2, :n // 2]):.2f}, of the right half {disorder(c[n // 2:, n // 2:]):.2f}")
    a, b, both = swing(200)
    print(f"the noise: the count wobbles by {np.sqrt(a):.2f} on one side and {np.sqrt(b):.2f} on the other. Added together the wobble is "
          f"{'nothing at all' if abs(both) < 1e-9 else format(both, '.2g')}. Unlinked it would be {np.sqrt(a + b):.2f}")
    d, seen, want = warmth(16)
    print("the noise is hottest at the cut: temperature by distance, from the state itself / from theory")
    print("  " + ", ".join(f"{k}: {s:.3f}/{w:.3f}" for k, s, w in zip(d, seen, want)))
    there = lambda m: HBAR * C / (2 * np.pi * KB * m)  # noqa: E731
    print(f"in empty space, if you hold still beside such an edge: {1e3 * there(1.0):.2f} thousandths of a degree at 1 metre; as hot as your body at {1e6 * there(1.0) / 310:.1f} micrometres")

    S = sky()
    x = np.linspace(0.05, 0.95, 40)
    film, edge = neck(x, S)
    print(f"the linked noise rises, and the neck opens from {edge[0]:.0f} to {edge[-1]:.0f} degrees")
    print(say("linked and touching", verdict(film, S)))
    print(say("dull: the same noises, no link", verdict(neck(x, S, linked=False)[0], S)))
    g, n, c = rng(954), 60 if quick else 300, sky(3.0)
    hit = grow = 0
    for _ in range(n):
        v = verdict(neck(np.linspace(g.uniform(0, 0.3), g.uniform(0.3, 1), 40), c)[0], c)
        hit, grow = hit + v["tunnel"], grow + v["grows"]
    print(f"start and end by dice: {hit} of {n} make a tunnel, {grow} grow")

    rows = accounts(NEAR_DEATH)
    names = [k[:-2] for k in rows[0] if k.endswith("_T") and k != "sound_T"]
    yes = {k: np.array([r[k + "_T"] == "y" for r in rows]) for k in [*names, "sound"]}

    def link(k):
        t = np.array([np.sum(yes["sound"] & yes[k]), np.sum(yes["sound"] & ~yes[k]), np.sum(~yes["sound"] & yes[k]), np.sum(~yes["sound"] & ~yes[k])]) + 0.5
        return np.log(t[0] * t[3] / t[1] / t[2]), np.sqrt((1 / t).sum())
    from scipy.stats import norm
    lor, err = link("tunnel")
    spot = 1 + sum(link(k)[0] > lor for k in names)
    p = norm.sf(lor / err)
    print(f"T3, a hum or rush with the tunnel: {len(rows)} accounts, {yes['sound'].sum()} tell of a sound, {yes['tunnel'].sum()} of a tunnel, {np.sum(yes['sound'] & yes['tunnel'])} of both; "
          f"link {lor:+.2f}, p {p:.2f}, place {spot} of {len(names)}: {'PASSED' if lor > 0 and p < 0.05 and spot <= 6 else 'NOT PASSED'}")

    fig = plt.figure(figsize=(12.5, 9.4))
    gs = fig.add_gridspec(2, 10, height_ratios=[1.35, 1])
    ax = fig.add_subplot(gs[0, :5])
    k = np.arange(1, 60)
    heat = 1 / (2 * 200 * np.sin(np.pi * k / 200))
    ax.plot(k, heat, color=ORANGE)
    ax.plot(-k, heat, color=BLUE)
    ax.fill_between(k, 0, heat, color=ORANGE, alpha=0.2, lw=0)
    ax.fill_between(-k, 0, heat, color=BLUE, alpha=0.2, lw=0)
    ax.axvline(0, color=SOFT, ls="--", lw=1.2)
    ax.text(-30, 0.075, "this side:\nnoisy", ha="center", color=BLUE, fontsize=14)
    ax.text(30, 0.075, "the other side:\nnoisy", ha="center", color=ORANGE, fontsize=14)
    ax.set(xticks=[0], xticklabels=["the cut"], yticks=[], ylim=(0, 0.17), title="Noise on both sides,\nloudest at the border")
    ax = fig.add_subplot(gs[0, 5:])
    ax.bar([0, 1, 2], [disorder(ground(200)[:100, :100]), disorder(ground(200)[100:, 100:]), 0.0], 0.6, color=[BLUE, ORANGE, SOFT])
    ax.plot([1.7, 2.3], [0, 0], color=SOFT, lw=5)
    ax.text(2, 0.07, "0", ha="center", fontsize=15)
    ax.set_xticks([0, 1, 2], ["this side", "the other\nside", "both\ntogether"])
    ax.set(ylabel="disorder (bits)", title="Put them together\nand the noise is gone")
    faint_grid(ax)
    strip([fig.add_subplot(gs[1, 2 * i:2 * i + 2]) for i in range(5)], film, S, [0, 10, 20, 30, 39], ["faint linked noise", "", "the neck opens", "", "strong linked noise"])
    finish(fig, __file__, "Both sides can be noisy because they are two halves of one silence, and what joins them is the noise itself", 74)


if __name__ == "__main__":
    main(quick=quick_flag())
