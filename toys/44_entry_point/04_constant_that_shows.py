"""Level 4 - if it is the same everywhere, what could anyone detect?
Status: [Proposed here] (labels as in the README's label table).

A thing that never varies carries no information: H(C) = 0, so I(C; reading) = 0.
Physics has nevertheless caught constants, always through a second handle:
  proportion  the Higgs background v = (sqrt(2) G_F)^(-1/2), from the muon's lifetime;
              each particle's mass is its own coupling times the same v / sqrt(2)
  motion      the even microwave glow is hotter ahead of us by T v_sun / c
  the turn    one changeover value for the same kind of joining in any matter
Then the version for people: the leftover test. Across many people and states,
plot a brain marker against awareness and read what is left at zero awareness.
  marker = floor + base * [gathered] + slope * awareness + noise
If a base is there, the line does not go to the floor. The people are simulated.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import C, np, plt, quick_flag, rng, savefig  # noqa: E402
from scipy.sparse import coo_matrix  # noqa: E402
from scipy.sparse.csgraph import connected_components  # noqa: E402

BLUE, ORANGE = "#257de0", "#f47230"
G_F = 1.1663788e-5                                  # GeV^-2, Particle Data Group
MASS = {"electron": 0.000511, "muon": 0.10566, "tau": 1.777, "bottom quark": 4.18, "top quark": 172.6}  # GeV
T_CMB, V_SUN = 2.7255, 369.8e3                      # K (Fixsen 2009); m/s (Planck 2018)
RANGE = 0.28 / 0.055                                # section 10: marker range in spreads


def turn_point(kind, L, gen, grid):
    """Mean links per unit at which the largest joined piece jumps most, for one kind of layout."""
    if kind == "square":
        n = L * L
        i = np.arange(n).reshape(L, L)
        edges = np.r_[np.c_[i.ravel(), np.roll(i, 1, 0).ravel()], np.c_[i.ravel(), np.roll(i, 1, 1).ravel()]]
        full = 4.0
    elif kind == "cubic":
        n = L ** 3
        i = np.arange(n).reshape(L, L, L)
        edges = np.vstack([np.c_[i.ravel(), np.roll(i, 1, ax).ravel()] for ax in range(3)])
        full = 6.0
    else:
        n = L ** 3
        edges = gen.integers(0, n, (3 * n, 2))
        full = 6.0
    u = gen.random(len(edges))
    second = []
    for z in grid:
        e = edges[u < z / full]
        _, lab = connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(n, n)), directed=False)
        size = np.sort(np.bincount(lab))
        second.append(size[-2])                     # the runner-up peaks at the turn
    return grid[int(np.argmax(second))]


def leftover(base, n, gen, runs):
    """Average leftover and how often it is told from none (one-sided 5 %)."""
    x = gen.uniform(0.05, 1, (runs, n))
    y = RANGE * (base + (1 - base) * x) + gen.normal(size=(runs, n))
    xm, ym = x.mean(1, keepdims=True), y.mean(1, keepdims=True)
    sxx = ((x - xm) ** 2).sum(1)
    b = ((x - xm) * (y - ym)).sum(1) / sxx
    a = ym[:, 0] - b * xm[:, 0]
    s = np.sqrt(((y - a[:, None] - b[:, None] * x) ** 2).sum(1) / (n - 2))
    se = s * np.sqrt(1 / n + xm[:, 0] ** 2 / sxx)
    return a.mean() / RANGE, np.mean(a / se > 1.67)


def main(quick=False):
    gen = rng(4104)
    print("A CONSTANT ALONE: its uncertainty is 0 bits, so no reading can carry any information about it.")
    v = (np.sqrt(2) * G_F) ** -0.5
    print("\nHOW PHYSICS CAUGHT CONSTANTS ANYWAY")
    print(f"  proportion: the Higgs background is {v:.1f} GeV, read from how fast muons decay, with no Higgs particle in hand.")
    for name, m in MASS.items():
        print(f"    {name:13s} {m:10.4g} GeV   its own coupling {np.sqrt(2) * m / v:.2e}")
    print("    These couplings are worked out from the masses. So far measurement agrees for the tau, bottom and top, and is starting to for the muon.")
    dT = T_CMB * V_SUN / C
    print(f"  motion: the even {T_CMB} K glow looks {dT * 1e3:.2f} thousandths of a degree warmer ahead, because we move through it.")
    print("  the turn: the changeover, in links per unit, for three layouts of the same kind of joining")
    grid = np.arange(0.7, 2.4, 0.05 if quick else 0.02)
    L = 24 if quick else 48
    turns = {k: np.mean([turn_point(k, 4 * L if k == "square" else L, gen, grid) for _ in range(2 if quick else 5)]) for k in ("random", "cubic", "square")}
    known = {"random": 1.0, "cubic": 6 * 0.2488, "square": 4 * 0.5}
    for k, z in turns.items():
        print(f"    {k:8s} simulated {z:.2f}   known {known[k]:.2f}")
    print(f"    So 'the same changeover in any matter' has to allow a factor of {known['square'] / known['random']:.0f} for layout before it is a test.")

    print("\nTHE LEFTOVER TEST (simulated people, awareness spread from almost none to full)")
    runs = 1000 if quick else 5000
    sizes = (10, 20, 40, 80, 160, 320)
    curves = {}
    for base in (0.0, 0.1, 0.2, 0.4):
        rate = [leftover(base, n, gen, runs) for n in sizes]
        curves[base] = [r[1] for r in rate]
        first = next((n for n, r in zip(sizes, curves[base]) if r >= 0.8), None)
        print(f"  base {base:4.0%} of the marker's range: average leftover {rate[-1][0]:5.2f}; seen 8 times in 10 with {first} people")
    print("  The floor has to be measured where nothing is gathered. For a property that is in all matter, the floor is in the")
    print("  instrument too, so this test can find a gathered base and can never find the scattered one.")

    fig, ax = plt.subplots(1, 3, figsize=(15.8, 4.9))
    a = ax[0]
    m = np.array(list(MASS.values()))
    a.loglog([1e-4, 1e3], np.sqrt(2) * np.array([1e-4, 1e3]) / v, color="0.6", lw=2)
    a.loglog(m, np.sqrt(2) * m / v, "o", color=BLUE, ms=9)
    for (name, q) in MASS.items():
        a.text(q * 1.7, np.sqrt(2) * q / v * 0.55, name, fontsize=9, color="0.2")
    a.text(3e4, 1.2e-6, "calculated; measured so far for\ntau, bottom and top", ha="right", fontsize=8.5, color="0.4")
    a.set(title="One constant behind five masses", xlabel="mass (GeV)", ylabel="how strongly it feels the background", xlim=(1e-4, 4e4))
    b = ax[1]
    x = gen.uniform(0.05, 1, 60)
    for base, col, lab in ((0.4, BLUE, "a base is there"), (0.0, ORANGE, "awareness is all there is")):
        y = base + (1 - base) * x + gen.normal(size=60) / RANGE
        b.plot(x, y, "o", color=col, ms=5, alpha=0.55, mec="white", mew=0.5)
        b.plot([0, 1], [base, 1], color=col, lw=2.5, label=lab)
    b.plot([0], [0.4], "o", color=BLUE, ms=11, mec="white", mew=2, clip_on=False, zorder=5)
    b.text(0.04, 0.60, "the leftover", fontsize=9.5, color="0.2")
    b.set(title="The leftover test (simulated people)", xlabel="awareness", ylabel="brain marker, share of its range", xlim=(0, 1.02), ylim=(-0.55, 1.95))
    b.legend(frameon=False, fontsize=9, loc="upper left")
    d = ax[2]
    for base, col in ((0.4, BLUE), (0.2, "#00b894"), (0.1, "#f2a600")):
        d.semilogx(sizes, 100 * np.array(curves[base]), "o-", color=col, lw=2, ms=6)
        k = {0.4: 0, 0.2: 2, 0.1: 4}[base]
        d.text(sizes[k] * 1.12, 100 * curves[base][k] - 8, f"base {base:.0%}", fontsize=9.5, color="0.2")
    d.axhline(80, color="0.8", lw=1)
    d.set_xticks(sizes, [str(s) for s in sizes])
    d.minorticks_off()
    d.set(title="How often the leftover is seen", xlabel="people measured", ylabel="per cent of studies", ylim=(0, 105))
    for q in ax:
        q.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
