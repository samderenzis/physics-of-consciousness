"""Level 3 - The round-trip rule tried on ten things, a rock and a computer among them.
Status: [Proposed here] The rest-and-driven result is computed; the marks in the table are our own judgement.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from _common import np, plt, savefig, quick_flag, rng, toy_title  # noqa: E402

from scipy.linalg import solve_continuous_lyapunov  # noqa: E402

BLUE, ORANGE, GREY = "#2a6f97", "#d1662b", "#8a8a8a"


def spin(a):
    return np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])


def net_round(oneway, theta, g=0.35):
    """Three places, two-number codes, each link turning the code by theta/3. Net news going round."""
    W = np.zeros((6, 6))
    for i in range(3):
        j = (i + 1) % 3
        W[2 * j:2 * j + 2, 2 * i:2 * i + 2] = g * (1 + oneway) * spin(theta / 3)
        W[2 * i:2 * i + 2, 2 * j:2 * j + 2] = g * (1 - oneway) * spin(theta / 3).T
    K = np.eye(6) - W
    C = solve_continuous_lyapunov(K, 2 * np.eye(6))
    flux = 0.5 * (C @ K.T - K @ C)
    return sum(np.trace(flux[2 * ((i + 1) % 3):2 * ((i + 1) % 3) + 2, 2 * i:2 * i + 2] @ spin(theta / 3).T) for i in range(3))


# loops, news going round one way, something left over, links outlast a trip, rich codes: 1 yes, 0.5 partly or unknown, 0 no
CASES = [
    ("Rock", 1, 0, 0.5, 1, 0),
    ("Bent paperclip", 1, 0, 1, 1, 0),
    ("Hard disk, unplugged", 0, 0, 0, 1, 0),
    ("Whirlpool", 1, 1, 0, 0, 0),
    ("The Sun", 1, 1, 0.5, 0, 0),
    ("Cerebellum alone", 0.5, 1, 0.5, 1, 0.5),
    ("Computer, running", 1, 1, 1, 1, 0.5),
    ("Brain, deep sleep", 1, 0.5, 0.5, 1, 1),
    ("Brain, anaesthetic", 1, 0.5, 0.5, 1, 1),
    ("Brain, awake", 1, 1, 1, 1, 1),
]


def tiny(x):
    """Rounding error is not a result, and it differs between computers."""
    return "below 1e-7" if x < 1e-7 else f"{x:.1e}"


def main(quick=False):
    print(toy_title(__file__))
    ow = np.linspace(0, 1, 11 if quick else 41)
    flat = np.array([net_round(o, 0.0) for o in ow])
    bent = np.array([net_round(o, np.radians(60)) for o in ow])
    print(f"  two-way links, nothing driving them: net news round {tiny(abs(bent[0]))}, whatever is left over by going round")
    print(f"  fully one-way: net news round {bent[-1]:.2f} per link time with a 60 degree remainder, {flat[-1]:.2f} with none")
    print("  round-trip amount = net news round x remainder (degrees): "
          f"at rest {tiny(abs(bent[0]) * 60)}, driven but nothing left over {flat[-1] * 0:.1f}, driven with 60 degrees {bent[-1] * 60:.1f}")
    names = ["loops", "news going\nround", "something\nleft over", "links\nthat last", "rich private\ncodes"]
    M = np.array([c[1:] for c in CASES], float)
    score = M.min(1)
    for c, s in zip(CASES, score):
        print(f"  {c[0]:22s} weakest link {s:.1f}")
    fig, ax = plt.subplots(1, 2, figsize=(13, 5), gridspec_kw=dict(width_ratios=[1, 1.7]))
    ax[0].plot(100 * ow, bent, color=BLUE, lw=2.2)
    ax[0].plot(0, 0, "o", color=ORANGE, ms=9)
    ax[0].annotate("a rock, or anything\nat rest: exactly zero", (0, 0), (22, 0.06 * bent.max()), color=ORANGE, arrowprops=dict(arrowstyle="-", color=ORANGE), va="center")
    ax[0].set(title="At rest, nothing goes round on balance", xlabel="how one-way the links are kept (%)", ylabel="net news going round")
    ax[0].spines[["top", "right"]].set_visible(False)
    shade = {0: "#f0f0f0", 0.5: "#a9c8da", 1: BLUE}
    word = {0: "no", 0.5: "partly or\nunknown", 1: "yes"}
    for i, c in enumerate(CASES):
        for j, v in enumerate(c[1:]):
            ax[1].add_patch(plt.Rectangle((j, i), 0.95, 0.9, fc=shade[v]))
            ax[1].text(j + 0.475, i + 0.45, word[v], ha="center", va="center", fontsize=8, color="white" if v == 1 else "#333333")
        ax[1].text(-0.1, i + 0.45, c[0], ha="right", va="center", fontsize=10)
    for j, nme in enumerate(names):
        ax[1].text(j + 0.475, -0.12, nme, ha="center", va="bottom", fontsize=9)
    ax[1].set(xlim=(-2.3, 5), ylim=(len(CASES), -1.2), title="Our own marks: only an awake brain gets every yes, but a computer comes close")
    ax[1].axis("off")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
