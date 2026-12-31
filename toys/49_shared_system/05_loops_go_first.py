"""Level 5 - loops go first: what a horizon predicts about how a mind comes apart, and whether only it does.
Status: [Proposed here] (labels as in the README's label table).

If a mind is the set of parts that can still answer one another within a moment T,
its edge is a horizon for nerve signals. With signal speed v, one part hears
another out to vT and gets an answer back only out to vT/2, so
    as signals slow, answers are lost first and hearing last, at half the speed.
Parts on a line of length L then pass through three stages: every pair in touch
(v > 2L/T), a chain of overlapping circles with no gap anywhere, then pieces.
The second half asks whether that order needs a horizon at all. It removes the
deadline and just weakens the links, each leg passing a share g, with noise s:
one-way signal g^2/s^2, answered signal g^4/(g^2 s^2 + s^2). The order is the same.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, savefig  # noqa: E402

L, T = 0.28, 0.3                         # m, end-to-end path across the cortex; s, a whole moment
SYN = 0.01                               # s lost at the far end before an answer leaves
PARTS = 141
BLUE, ORANGE, GREY = "#257de0", "#f47230", "#8a8984"


def shares(v):
    """Share of pairs that can be heard, and that can answer, within T at signal speed v."""
    x = np.linspace(0, L, PARTS)
    d = np.abs(x[:, None] - x[None])[np.triu_indices(PARTS, 1)]
    return (d / v <= T).mean(), (2 * d / v + SYN <= T).mean()


def noisy(g, s, trials, r):
    """Correlation of a sent signal with what is heard, and with the answer that comes back."""
    a = r.standard_normal(trials)
    heard = g * a + s * r.standard_normal(trials)
    back = g * heard + s * r.standard_normal(trials)
    return np.corrcoef(a, heard)[0, 1], np.corrcoef(a, back)[0, 1]


def main(quick=False):
    r = rng(606)
    v = np.linspace(0.05, 3.0, 400 if quick else 2000)
    one, loop = np.array([shares(k) for k in v]).T
    v_one, v_loop = v[np.argmax(one >= 1)], v[np.argmax(loop >= 1)]
    print(f"  {100 * L:.0f} cm across, a {1e3 * T:.0f} ms moment: every pair answers above {v_loop:.2f} m/s, every pair is heard above {v_one:.2f} m/s, ratio {v_loop / v_one:.2f}")
    print(f"  long cortical fibres carry signals at metres a second, so a waking brain is inside the limit with room to spare")
    mid = 0.5 * (v_one + 0)
    print(f"  at {mid:.2f} m/s: {100 * shares(mid)[0]:.0f} % of pairs are still heard, {100 * shares(mid)[1]:.0f} % can still answer")
    x = np.linspace(0, L, PARTS)
    vv = 1.0
    reach = (T - SYN) * vv / 2
    ok = lambda i, j: abs(x[i] - x[j]) <= reach  # noqa: E731
    print(f"  at {vv} m/s: left end with middle {ok(0, PARTS // 2)}, middle with right end {ok(PARTS // 2, PARTS - 1)}, left end with right end {ok(0, PARTS - 1)}")

    g = np.linspace(0.02, 1.0, 40)
    trials = 20000 if quick else 200000
    c1, c2 = np.array([noisy(k, 0.3, trials, r) for k in g]).T
    half = [g[np.argmax(c >= 0.5)] for c in (c1, c2)]
    print(f"  no deadline, only fading links: hearing falls to half at a link strength of {half[0]:.2f}, answering at {half[1]:.2f}")
    print("  so losing the answers first is what ANY two-way link does. It fits a horizon and does not single one out.")

    fig, axs = plt.subplots(1, 2, figsize=(12.4, 4.7), sharey=True)
    ax = axs[0]
    ax.axvspan(v_one, v_loop, color="#efefec", lw=0)
    ax.plot(v, 100 * one, color=BLUE, lw=2)
    ax.plot(v, 100 * loop, color=ORANGE, lw=2)
    ax.text(0.40, 88, "heard", fontsize=10.5)
    ax.text(1.02, 58, "answered", fontsize=10.5, ha="center")
    ax.text((v_one + v_loop) / 2, 12, "everyone heard,\nanswers failing", ha="center", fontsize=9.5, color="#3a3a38")
    ax.set_xlim(3.0, 0.05)
    ax.set_xlabel("signal speed, m/s (slowing to the right)")
    ax.set_ylabel("share still working, %")
    ax.set_title("With a deadline, as at a horizon", fontsize=10.5, loc="left")
    ax = axs[1]
    ax.plot(g, 100 * c1, color=BLUE, lw=2)
    ax.plot(g, 100 * c2, color=ORANGE, lw=2)
    ax.text(0.22, 75, "heard", fontsize=10.5, ha="left")
    ax.text(0.62, 58, "answered", fontsize=10.5, ha="right")
    ax.set_xlim(1.0, 0.02)
    ax.set_xlabel("strength of each link (weakening to the right)")
    ax.set_title("With no deadline at all, only weaker links", fontsize=10.5, loc="left")
    for ax in axs:
        ax.grid(color="#efefec", lw=0.8)
        for s in ("right", "top"):
            ax.spines[s].set_visible(False)
    fig.suptitle("[Proposed here] Answers fail before hearing does, with or without a horizon", fontsize=11.5, x=0.01, ha="left")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
