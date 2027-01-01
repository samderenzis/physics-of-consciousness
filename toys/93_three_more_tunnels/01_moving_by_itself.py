"""Level 1 - Moving by itself: cells that say "you are going forward" fire with nothing to see.
Status: [Proposed here] The cell counts are measured in monkeys; reading them as a near-death tunnel is this study's play.

When you walk, everything you see streams outward from where you are headed, and some brain cells answer to
just that. Of 57 such cells sorted by their favourite pattern, 24 liked outward streaming, 16 an outward
spiral, 9 turning, 4 an inward spiral and 4 inward streaming (Graziano, Andersen & Snowden 1994). Let every one
of them fire alike, with nothing in front of the eyes. Their votes don't cancel, because the outward ones are
in the majority. What is left over is a feeling of going forward.
Put in: specks that appear evenly all over the view and live half a second, carried by that feeling as if you
moved down a tube. No light is put in. Dull version: as many cells for every pattern.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _view import say, sky, strip, verdict  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

# favourite pattern (degrees round from outward streaming) and how many cells; the two hands are split evenly
NAMES = ["outward", "outward spiral", "turning", "inward spiral", "inward"]
CELLS = [(0, 24), (45, 8), (-45, 8), (90, 4.5), (-90, 4.5), (135, 2), (-135, 2), (180, 4)]
EVEN = [(a, 57 / 8) for a in (0, 45, -45, 90, -90, 135, -135, 180)]
FULL, LIFE = 10.0, 0.5          # tube radii a second if every cell voted outward; seconds that a speck lives


def votes(cells):
    """The sum of the votes for one unit of firing each, as a share of all. Real part: forward. Imaginary: turning."""
    a, n = np.array(cells, float).T
    return np.sum(n * np.exp(1j * np.radians(a))) / n.sum()


def specks(theta, x):
    """How crowded the view is at each angle once births, drift and deaths balance.

    x is how far you seem to go, in tube radii, in one life of a speck. A speck at angle E was born at
    cot(E0) = cot(E) + x s, a share s of a life ago, and the drift thins the crowd by (sin E0 / sin E)^3.
    """
    e = np.radians(np.clip(theta, 0.05, 179.9))
    q = (np.arange(160) + 0.5) / 160
    s, w = -np.log(1 - q ** 2), 2 * q / 160                          # ages of the specks now alive, fine steps near birth
    c = 1 / np.tan(e)[..., None] + x * s
    return ((1 / np.sqrt(1 + c ** 2) / np.sin(e)[..., None]) ** 3 * w).sum(-1)


def half_radius(x):
    """Angle where the crowd is half as thick as straight ahead; 90 if it never thins that far in front."""
    t = np.geomspace(0.05, 90, 700)
    low = np.flatnonzero(specks(t, x) < 0.5)
    return float(t[low[0]]) if len(low) else 90.0


def by_hand(x, n, g):
    """The same thing with real specks: born anywhere, drifting, dying. A check on the formula."""
    e0 = np.arccos(g.uniform(-1, 1, n))
    e = np.arctan2(1.0, 1 / np.tan(e0) - x * g.exponential(1.0, n))
    edges = np.radians([0, 10, 20, 40, 60, 90])
    got = np.histogram(e, edges)[0] / (n * np.diff(-np.cos(edges)) / 2)
    fine = [np.linspace(a, b, 200) for a, b in zip(edges[:-1], edges[1:])]
    want = [np.average(specks(np.degrees(f), x), weights=np.sin(f)) for f in fine]
    return edges, got, want


def film_of(xs, S):
    line = np.r_[np.geomspace(0.05, 5, 40), np.linspace(6, 90, 85)]
    return np.array([np.interp(S["theta"], line, specks(line, x)) * S["ok"] for x in xs])


def main(quick=False):
    print(toy_title(__file__))
    S = sky()
    lean, flat = votes(CELLS), votes(EVEN)
    print("cells by favourite pattern: " + ", ".join(f"{n} {k}" for n, k in zip(NAMES, (24, 16, 9, 4, 4))))
    print(f"all firing alike, the votes add up to {lean.real:.2f} of a full forward vote; with even numbers of each, {abs(flat):.2f}")
    g, draws = rng(931), 2000 if quick else 20000
    a, n = np.array(CELLS, float).T
    pick = g.choice(len(a), size=(draws, 57), p=n / n.sum())
    boot = np.exp(1j * np.radians(a[pick])).mean(1).real
    print(f"  another 57 cells from the same brain would give {np.percentile(boot, 2.5):.2f} to {np.percentile(boot, 97.5):.2f}")
    print("a small patch firing at random (each cell 5 spikes on average): how often does it feel forward, within 45 degrees?")
    odds = {}
    for size in (5, 20, 57, 200):
        row = []
        for cells in (CELLS, EVEN):
            aa, nn = np.array(cells, float).T
            who = g.choice(len(aa), size=(draws, size), p=nn / nn.sum())
            v = (g.poisson(5, (draws, size)) * np.exp(1j * np.radians(aa[who]))).sum(1)
            row += [100 * np.mean(np.abs(np.angle(v)) < np.pi / 4), 100 * np.mean(np.abs(np.angle(v)) > 3 * np.pi / 4)]
        odds[size] = row
        print(f"  {size:3d} cells: forward {row[0]:.0f} %, backward {row[1]:.1f} %; dull version forward {row[2]:.0f} %, backward {row[3]:.0f} %")

    top = FULL * lean.real * LIFE
    print(f"at full firing you seem to go {FULL * lean.real:.1f} tube radii a second, {top:.2f} in one life of a speck")
    edges, got, want = by_hand(top, 40000 if quick else 500000, g)
    print("  check, specks followed one by one against the formula, by angle: "
          + ", ".join(f"{np.degrees(p):.0f}-{np.degrees(q):.0f}: {x:.2f}/{y:.2f}" for p, q, x, y in zip(edges[:-1], edges[1:], got, want)))
    u = np.linspace(0, 1, 40)
    rise = film_of(top * u, S)
    up = verdict(rise, S)
    print(say("the firing rises", up))
    print(say("the firing dies away again", verdict(rise[::-1], S)))
    print(say("dull: as many cells for every pattern", verdict(film_of(FULL * abs(flat) * LIFE * u, S), S)))
    print("how wide the crowded middle is, by how far you seem to go in one life of a speck")
    print("  " + ", ".join(f"{x:g}: {half_radius(x):.0f} deg" for x in (0.3, 1, 2, 5, 10, 30)))
    print("  the faster the feeling, the SMALLER the light")

    need = next(x for x in np.arange(1, 20, 0.25) if verdict(film_of(np.full(5, x), S), S)["tunnel"])
    print(f"a tunnel shows only from {need:.2f} on, {need / top:.1f} times the full firing assumed here, and then the bright middle is {half_radius(need):.0f} degrees and shrinking")

    c, m = sky(3.0), 60 if quick else 300
    hit = grow = 0
    for _ in range(m):
        q = verdict(film_of(10 ** g.uniform(-1, 2) * u, c), c)
        hit, grow = hit + q["tunnel"], grow + q["grows"]
    print(f"speed and length of life by dice: {hit} of {m} make a tunnel, {grow} grow")

    k = 8.0 / np.sin(np.radians(40)) ** 2
    wait = (1 / np.tan(np.radians(5)) - 1 / np.tan(np.radians(80))) / np.radians(k)
    print(f"the outward lean measured in healthy eyes is about 8 degrees a second, 40 degrees out: that is {np.radians(k):.2f} tube radii a second")
    print(f"  a light carried along at that speed would take {wait:.0f} s to open from 5 to 80 degrees, and the specks alone would show no tunnel: "
          f"{'tunnel' if verdict(film_of(np.radians(k) * LIFE * u, S), S)['tunnel'] else 'none'}")

    fig = plt.figure(figsize=(11, 10.4))
    gs = fig.add_gridspec(2, 4, height_ratios=[1.35, 1])
    ax = fig.add_subplot(gs[0, :2], projection="polar")
    ax.set_theta_zero_location("N")
    for ang, num in CELLS:
        ax.bar(np.radians(ang), num, width=np.radians(38), color=ORANGE if abs(ang) < 90 else BLUE, alpha=0.9)
    ax.set_xticks(np.radians([0, 45, 90, 135, 180, 225, 270, 315]),
                  ["outward", "", "turning", "", "inward", "", "turning", ""], fontsize=13)
    ax.set_yticks([10, 20])
    ax.set_title("57 cells, by the flow they like best", loc="center")
    ax = fig.add_subplot(gs[0, 2:])
    xs = np.geomspace(0.2, 40, 60)
    ax.semilogx(xs, [half_radius(x) for x in xs], color=ORANGE)
    ax.axvline(top, color=SOFT, lw=1, ls="--")
    ax.text(top * 1.12, 80, "full firing", fontsize=12, color=SOFT)
    ax.set(xlabel="how far you seem to go in one\nlife of a speck (tube radii)", ylabel="radius of the bright middle (degrees)",
           title="The faster it feels,\nthe smaller the light")
    faint_grid(ax)
    strip([fig.add_subplot(gs[1, i]) for i in range(4)], rise, S, [2, 12, 22, 39], ["firing starts", "a third", "over half", "full"])
    finish(fig, __file__, "Even firing doesn't cancel: it feels like going forward, and it leaves a bright middle that shrinks", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
