"""Level 4 - what the self-picture depends on: late news, long ringing, and how much of the picture is left.
Status: [Proposed here].

One setting at a time is swept on the model star. The sweeps take several minutes, were worked
out once and are read from data/section54_sweeps.json. The toy works out three of the points
again as a check.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ROOT, np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _star_mind import Mind, Star, rng  # noqa: E402
from _star_mind_tests import life, mine_or_not, ringing, sensitivity, shake, steadiness  # noqa: E402

OWN, GREY = "#2a78d6", "#9a9a94"


def cut_picture(star, share, seed):
    """Star 4 after a share of its picture's links has been erased."""
    pic, A = star.pic.copy(), np.triu(star.body.A)
    i, j = np.nonzero(A)
    gone = rng(41, seed).permutation(len(i))[:int(round(share * len(i)))]
    pic.K[i[gone], j[gone]] = pic.K[j[gone], i[gone]] = 0
    return Mind(star.body, 4, pic)


def job(x):
    kind, val = x
    out = dict(kind=kind, value=val)
    if kind == "cut":
        star, got = Star(0, tune_reflex=False), []
        for s in range(3 if val not in (0, 1.0) else 1):
            m = cut_picture(star, val, s)
            got.append([mine_or_not(star.body, m, 0, 90)[0], steadiness(star.body, m, star.body, 0, 8, 4000)[0]])
        out["mine"], out["steady"] = np.median(got, 0).tolist()
        return out
    star = Star(0, {kind: val})
    b = star.body
    for lvl in (2, 4):
        m = star.mind(lvl)
        out[f"steady{lvl}"] = steadiness(b, m, b, 0, 8, 4000)[0]
        out[f"ratio{lvl}"] = ringing(b, m, 0, 16, 1200)[0]
        out[f"faint{lvl}"] = sensitivity(b, m, 0, 120)
    return out


def main(quick=False):
    print(toy_title(__file__), "\n")
    rows = json.load(open(os.path.join(ROOT, "data", "section54_sweeps.json")))
    for r in rows:
        print(", ".join(f"{k} {v:.3f}" if isinstance(v, float) else f"{k} {v}" for k, v in r.items()))
    print("\nworked out again here:")
    for kind, val in (("cut", 1.0),) if quick else (("cut", 0), ("cut", 1.0), ("cut", 0.5)):
        new = job((kind, val))
        old = next(r for r in rows if r["kind"] == kind and r["value"] == val)
        print(f"  {kind} {val}: mine {new['mine']:.3f} (stored {old['mine']:.3f}), steady {new['steady']:.3f} (stored {old['steady']:.3f})")
    if not quick:
        draw(rows)


def draw(rows):

    def pick(k):
        return [r for r in rows if r["kind"] == k]

    fig, ax = plt.subplots(1, 3, figsize=(13.4, 4.2))
    D = pick("delay")
    x = np.arange(len(D))
    ax[0].plot(x, [100 * r["steady2"] for r in D], "o-", color=GREY, lw=2.4)
    ax[0].plot(x, [100 * r["steady4"] for r in D], "o-", color=OWN, lw=2.4)
    ax[0].set_xticks(x, ["none", "15 min", "30 min", "1 hour", "2 hours", "3 hours"], fontsize=9)
    ax[0].set_ylim(-5, 108)
    ax[0].set_xlabel("how late its news about itself is")
    ax[0].set_ylabel("less shaking than the plain star, %")
    ax[0].set_title("A picture pays off when news is late")
    ax[0].text(1.2, 88, "star 4: uses a picture", color=OWN)
    ax[0].text(1.2, 8, "star 2: reflex only", color="#6b6b66")
    Rr = pick("ring")
    x = np.arange(len(Rr))
    ax[1].plot(x, [r["faint2"] / r["faint4"] for r in Rr], "o-", color=OWN, lw=2.4)
    ax[1].set_xticks(x, [f"{3.7 * r['value']:.1f}" for r in Rr])
    ax[1].set_ylim(0, 12.5)
    ax[1].set_xlabel("how long the star rings, days (the Sun: 3.7)")
    ax[1].set_ylabel("times fainter a hit star 4 notices")
    ax[1].set_title("Long ringing makes a picture more useful")
    C = pick("cut")
    x = np.arange(len(C))
    ax[2].semilogy(x, [1 - r["steady"] for r in C], "o-", color=OWN, lw=2.4)
    ax[2].axhline(1, color=GREY, lw=1.6)
    ax[2].text(-0.1, 1.35, "a star with no mind", color="#6b6b66")
    ax[2].set_xticks(x, [f"{100 * r['value']:.0f} %" for r in C])
    ax[2].set_yticks([0.01, 0.1, 1, 10, 100], ["1/100", "1/10", "same", "10 times", "100 times"])
    ax[2].set_xlabel("share of the picture erased")
    ax[2].set_ylabel("shaking against the plain star")
    ax[2].set_title("Half a picture is worse than none")
    fig.suptitle("A picture of oneself pays when news is late and ringing is long, and a broken one is worse than none", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
