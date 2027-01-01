"""Level 5 - Hearing something faint: if one noise hides both the light and a remote view, what should the records show?
Status: [Contested] Quiet helping a faint signal is textbook, and an old idea in this field (Honorton and Braud, 1970s). That there is a signal is contested.

MEASURED. Picture-guessing sessions with four choices, by how quiet the person was kept: half-blank senses (ganzfeld), other quieting
(dream, hypnosis, meditation, relaxation), or neither. Reviews of 1992 to 2008 and of 2009 to 2018 (Storm, Tressoldi & Di Risio 2010;
Storm & Tressoldi 2020).
BORROWED. Signal detection: how far a signal stands out is its size over the noise, d = s / N.
STRETCHED. N is the same noise that hides the light in toy 94.2. Then one number links the two: the light's width and the hit rate.
Rival: there is no signal, so quiet changes nothing. The pass mark for the later review was fixed before it was opened (T5).
Such a signal needs something to arrive and be picked up, which the author's own view of the brain does not hold.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.optimize import brentq  # noqa: E402
from scipy.stats import norm  # noqa: E402
from _common import np, plt, quick_flag, toy_title  # noqa: E402
from _sides import FALL, edge_of  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

Z = np.linspace(-8, 60, 14001)
# kind of session: average effect, spread between studies, number of studies, for the earlier and the later review
EARLIER = {"half-blank senses": (0.142, 29), "other quieting": (0.110, 16), "ordinary": (-0.029, 14)}
LATER = {"half-blank senses": (0.119, 0.15, 9), "other quieting": (0.045, 0.10, 19), "ordinary": (0.050, 0.13, 15)}
POOLED = (1188, 3885)            # hits and tries of all half-blank, four-choice sessions, as the later review counts them


def right(d, k=4):
    """Chance of picking the right one of k when it stands out by d."""
    return float(np.trapezoid(norm.pdf(Z - d) * norm.cdf(Z) ** (k - 1), Z))


def stands_out(rate, k=4):
    return brentq(lambda d: right(d, k) - rate, -2, 10)


def main(quick=False):
    print(toy_title(__file__))
    rate = POOLED[0] / POOLED[1]
    d0 = stands_out(rate)
    print(f"half-blank sessions: {POOLED[0]:,} right of {POOLED[1]:,} = {100 * rate:.1f} %, luck 25 %. The signal, if there is one, is {d0:.2f} of the noise")
    print("make the same person quieter than in such a session, and the light and the hits rise together")
    for q in (1, 1.5, 2, 3, 5, 10, FALL):
        print(f"  {q:4g} times quieter: light {edge_of(q):4.0f} degrees, right {100 * right(q * d0):.1f} % of the time with 4 pictures, {100 * right(q * d0, 10):.1f} % with 10")
    need = brentq(lambda q: right(q * d0) - 0.5, 1, 50)
    print(f"  twice luck takes {need:.1f} times less noise. A light {edge_of(need):.0f} degrees wide would go with it")
    print(f"T6: someone whose light has reached {edge_of(FALL):.0f} degrees should name a hidden picture out of 10 in {100 * right(FALL * d0, 10):.0f} % of cases")
    print("  the largest hidden-picture study asked 28 survivors of a stopped heart, and nobody named the picture. How many had a light and a picture isn't reported, so this can't be scored")

    print("the earlier review (known before this toy, so no test): " + ", ".join(f"{k} {v[0]:+.3f}" for k, v in EARLIER.items()))
    m = {k: v[0] for k, v in LATER.items()}
    n = np.array([LATER[k][2] for k in ("half-blank senses", "other quieting")])
    mean = np.array([LATER[k][0] for k in ("half-blank senses", "other quieting")])
    sd = np.array([LATER[k][1] for k in ("half-blank senses", "other quieting")])
    quiet = float(n @ mean / n.sum())
    spread = np.sqrt(((n - 1) @ sd ** 2 + n @ (mean - quiet) ** 2) / (n.sum() - 1))
    gap = quiet - m["ordinary"]
    err = np.sqrt(spread ** 2 / n.sum() + LATER["ordinary"][1] ** 2 / LATER["ordinary"][2])
    order = min(m["half-blank senses"], m["other quieting"]) > m["ordinary"]
    print("T5, the later review: " + ", ".join(f"{k} {v[0]:+.3f} ({v[2]} studies)" for k, v in LATER.items()))
    print(f"  both quieted kinds above ordinary: {'yes' if order else 'no'}; all quieted minus ordinary {gap:+.3f}, 95 % range {gap - 1.96 * err:+.3f} to {gap + 1.96 * err:+.3f}: "
          f"{'PASSED' if order and gap - 1.96 * err > 0 else 'NOT PASSED'}")

    fig, axes = plt.subplots(1, 2, figsize=(13, 6), gridspec_kw={"width_ratios": [1.1, 1]})
    ax = axes[0]
    q = np.geomspace(1, 25, 60)
    ax.plot(q, [100 * right(x * d0) for x in q], color=ORANGE)
    ax.plot(q, np.full(len(q), 25.0), color=SOFT, ls="--")
    ax.text(24, 27.5, "luck, if there is no signal", ha="right", color=SOFT, fontsize=13)
    ax.annotate("where the living\nrecords are", (1.3, 32), (6.5, 38), fontsize=13, arrowprops={"arrowstyle": "->", "color": SOFT})
    ax.annotate("where the light\nfills half your view", (24.4, 99), (15.5, 74), fontsize=13, arrowprops={"arrowstyle": "->", "color": SOFT})
    ax.set(xlabel="how many times quieter", ylabel="names the right picture of four (%)", ylim=(0, 104), title="If one noise hides both, a near-death\nwitness should hardly miss")
    faint_grid(ax)
    ax = axes[1]
    for i, k in enumerate(LATER):
        ax.bar(i - 0.2, EARLIER[k][0], 0.36, color="#cfcfcf", label="1992 to 2008, known before" if i == 0 else None)
        half = 1.96 * LATER[k][1] / np.sqrt(LATER[k][2])
        ax.bar(i + 0.2, LATER[k][0], 0.36, color=ORANGE if i < 2 else BLUE, label="2009 to 2018, the test" if i == 0 else None)
        ax.plot([i + 0.2] * 2, [LATER[k][0] - half, LATER[k][0] + half], color="#191919", lw=1.6)
    ax.axhline(0, color="#191919", lw=1)
    ax.set_xticks(range(3), ["senses\nhalf blank", "dream, hypnosis,\nmeditation", "ordinary\nwaking"])
    ax.set(ylabel="average effect (0 is luck)", title="Ten more years: quieting in general\nno longer beats ordinary sessions")
    ax.legend()
    faint_grid(ax)
    finish(fig, __file__, "Quiet should help a great deal if anything is there to hear. The later records don't show it", 78)


if __name__ == "__main__":
    main(quick=quick_flag())
