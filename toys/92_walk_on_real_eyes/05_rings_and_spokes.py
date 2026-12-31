"""Level 5 - rings and spokes: a test anyone can do on a screen, tried on made-up people first.
Status: [Proposed here].

No arrow is carried. At each of 12 hues a person sets a step outward to look as big as a 30 degree step
round an inner ring, then sets a pair on the ring one step further out to look as big again. On level
ground that last pair is 19.6 degrees wide. The turn follows from how far the 12 answers are from it.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _walk import formula  # noqa: E402
from _weird import BLUE, INK, ORANGE, SOFT, faint_grid, finish  # noqa: E402

INNER, HUES = 16.0, np.arange(12) * 30.0
HALF = np.sin(np.radians(15))
FLAT = 12 * (30 / np.degrees(2 * np.arcsin(HALF / (1 + 2 * HALF))) - 1)


def at(c, h):
    return c * np.array([np.cos(np.radians(h)), np.sin(np.radians(h))])


def far(ruler, a, b, n=12):
    p = a + (np.arange(n)[:, None] + 0.5) / n * (b - a)
    return np.sqrt(np.einsum("i,nij,j->n", b - a, ruler(p), b - a)).mean()


def answers(ruler):
    """For each hue, how big a step looks at every place on the slider: the step to match, outward steps, and wide pairs."""
    out, x, wide = [], np.linspace(0.5, 22, 44), np.linspace(3, 60, 58)
    for h in HUES:
        goal = far(ruler, at(INNER, h - 15), at(INNER, h + 15))
        spoke = np.array([far(ruler, at(INNER, h), at(INNER + v, h)) for v in x])
        pairs = np.array([[far(ruler, at(INNER + v, h - w / 2), at(INNER + v, h + w / 2)) for w in wide] for v in x[::4]])
        out.append((goal, spoke, pairs))
    return x, wide, out


def test(seen, rounds, miss, r):
    """The turn the page would read, for a person whose settings miss by a share of the step's size."""
    x, wide, hues = seen
    total = 0
    for goal, spoke, pairs in hues:
        logs = []
        for _ in range(rounds):
            v = np.interp(goal * np.exp(miss * r.normal()), spoke, x)
            row = np.array([np.interp(v, x[::4], pairs[:, k]) for k in range(len(wide))])
            logs.append(np.log(np.interp(goal * np.exp(miss * r.normal()), row, wide)))
        total += 30 / np.exp(np.mean(logs)) - 1
    return 360 * (1 - total / FLAT)


def main(quick=False):
    print(toy_title(__file__))
    r, tries = rng(0), 12 if quick else 60
    globe = 1 / 40.0

    def round_ground(p):
        return np.eye(2)[None] / (1 + globe ** 2 * (p ** 2).sum(1))[:, None, None] ** 2
    grounds = [("level ground", lambda p: np.repeat(np.eye(2)[None], len(p), 0), BLUE), ("1994 formula", formula(1994), SOFT), ("a globe", round_ground, ORANGE)]
    counts, keep = (1, 2, 4, 8, 14), {}
    print("  made-up person    exact settings    " + "  ".join(f"{n:2d} rounds" for n in counts) + "   (settings that miss by 20 %)")
    for name, g, _ in grounds:
        seen = answers(g)
        keep[name] = (test(seen, 1, 0, r), np.array([[test(seen, n, 0.2, r) for _ in range(tries)] for n in counts]))
        print(f"  {name:16s}  {keep[name][0]:8.0f}          " + "  ".join(f"{a.mean():4.0f}+-{a.std():<3.0f}" for a in keep[name][1]))
    four = keep["level ground"][1][2].std()
    print(f"  Four rounds are 96 settings and leave about {four:.0f} degrees of doubt either way.")
    need = 2 * (four * 2) ** 2 / (91 / 4) ** 2
    print(f"  To see a turn of 91 halve between two ways of judging, at two standard errors: about {np.ceil(need):.0f} rounds of each way.")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(10.5, 6))
    for name, _, c in grounds:
        m, s = keep[name][1].mean(1), keep[name][1].std(1)
        ax.fill_between(counts, m - 2 * s, m + 2 * s, color=c, alpha=0.18, lw=0)
        ax.plot(counts, m, "o-", color=c, lw=3)
        ax.text(14.3, m[-1] + (14 if name == "level ground" else -8), name, color=c, va="center", fontweight="bold")
    ax.axhline(0, color=INK, lw=1)
    ax.set(xlim=(0.6, 17.5), xlabel="rounds done (24 settings each)", ylabel="what the page would read, degrees")
    ax.set_xticks(counts)
    faint_grid(ax)
    finish(fig, __file__, "Four rounds begin to tell level ground from a globe, and one round tells nothing", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
