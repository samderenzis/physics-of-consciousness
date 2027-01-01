"""Level 4 - Never quite silent: how quiet can the other side be, and does clearness go with the light or with lost time?
Status: [Proposed here] The noise that is left at absolute zero is established and measured. A mind resting on it is this study's play.

MEASURED. The noise that stays at the lowest temperatures was seen in an electrical circuit (Koch, Van Harlingen & Clarke 1982). A
gravitational-wave detector has pushed its noise up to 3 decibels under the usual quantum limit, by squeezing (Jia et al. 2024).
BORROWED. Noise power hf/2 x coth(hf / 2kT): never nothing, half a step of energy is left. Squeezing makes one side of a pair quieter and
the other louder by as much.
STRETCHED. (1) If clearness is low noise, clear senses should go with a large light. (2) If clearness is squeezed below the floor, it is
paid for in the partner. Let that be time. Then clear senses should go with lost time. Both were turned into tests before the answers
were opened (FIXED-RULES.md, T1 and T2). Rival: people who report much report everything, so each link is ranked among all others.
"""
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.stats import norm, spearmanr  # noqa: E402
from _account_tools import NEAR_DEATH, accounts  # noqa: E402
from _common import H, KB, ROOT, np, plt, quick_flag, toy_title  # noqa: E402
from _sides import FALL, HH, START  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

BODY = 310.0


def above_floor(f, temp):
    """Noise power over what is left at absolute zero."""
    return 1 / np.tanh(H * f / (2 * KB * temp))


def asked_links(first="senses"):
    """285 people, 16 answers each: how strongly every other answer goes with this one (rank correlation, one-sided p)."""
    with open(os.path.join(ROOT, "data", "section67_test", "data", "neardeath_answers.tsv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    names = [k for k in rows[0] if k != "danger"]
    col = {k: np.array([float(r[k]) for r in rows]) for k in names}
    out = {k: spearmanr(col[first], col[k], alternative="greater") for k in names if k != first}
    return {k: (float(r.statistic), float(r.pvalue)) for k, r in out.items()}, len(rows)


def told_links(first="realer"):
    """Near-death accounts: does telling of one thing go with telling of another? Log odds ratio, half a count added, one-sided p."""
    rows = accounts(NEAR_DEATH)
    names = [k[:-2] for k in rows[0] if k.endswith("_T")]
    yes = {k: np.array([r[k + "_T"] == "y" for r in rows]) for k in names}
    out = {}
    for k in names:
        if k != first:
            a, b = yes[first], yes[k]
            t = np.array([np.sum(a & b), np.sum(a & ~b), np.sum(~a & b), np.sum(~a & ~b)]) + 0.5
            lor = float(np.log(t[0] * t[3] / t[1] / t[2]))
            out[k] = (lor, float(norm.sf(lor / np.sqrt((1 / t).sum()))))
    return out, len(rows), int(yes[first].sum())


def place(links, name):
    return 1 + sum(v[0] > links[name][0] for v in links.values())


def main(quick=False):
    print(toy_title(__file__))
    for f, what in ((40.0, "a fast brain rhythm, 40 a second"), (np.log(3) * KB * BODY / H, "where heat and the floor are equal"), (5.5e14, "green light")):
        p = above_floor(f, BODY)
        print(f"  {what:36s} body heat puts the noise {p:.3g} times over the floor" + (f" ({f / 1e12:.1f} million million a second)" if 1e12 < f < 1e14 else ""))
    room = np.sqrt(above_floor(40.0, BODY))
    print(f"at 40 a second the floor is {room:,.0f} times lower in size. A silent recording is only {FALL:.0f} times lower")
    print(f"  the light of toy 94.2 fills the view once the noise is {(90 + HH) / (START + HH):.0f} times lower, long before the floor")
    db = 3.0
    print(f"squeezing by {db:.0f} decibels: one side {10 ** (-db / 20):.2f} of the floor, its partner {10 ** (db / 20):.2f}. The product stays 1")

    ask, n = asked_links()
    tell, m, k = told_links()
    verdicts = {}
    for name, test, top_a, top_t in (("light", "T1, clear senses with the light", 4, 6), ("time", "T2, clear senses with lost time", 4, 6)):
        a, t = place(ask, name), place(tell, name)
        good = [ask[name][0] > 0 and ask[name][1] < 0.05 and a <= top_a, tell[name][0] > 0 and tell[name][1] < 0.05 and t <= top_t]
        verdicts[name] = all(good)
        print(f"{test}: {n} people asked, link {ask[name][0]:.2f}, p {ask[name][1]:.1g}, place {a} of {len(ask)} ({'pass' if good[0] else 'miss'}); "
              f"{m} accounts, {k} tell of it, link {tell[name][0]:+.2f}, p {tell[name][1]:.2f}, place {t} of {len(tell)} ({'pass' if good[1] else 'miss'}): "
              f"{'PASSED' if all(good) else 'NOT PASSED'}")
    print("  what clear senses go with most, asked: " + ", ".join(f"{q} {v[0]:.2f}" for q, v in sorted(ask.items(), key=lambda z: -z[1][0])[:6]))
    print("  and told: " + ", ".join(f"{q} {v[0]:+.2f}" for q, v in sorted(tell.items(), key=lambda z: -z[1][0])[:6]))

    fig, axes = plt.subplots(1, 3, figsize=(13.5, 5.6), gridspec_kw={"width_ratios": [1.15, 0.9, 1.25]})
    ax = axes[0]
    temp = np.geomspace(1e-3, 1e4, 300)
    f = 6.2e9
    ax.loglog(temp, above_floor(f, temp), color=ORANGE)
    ax.axhline(1, color=BLUE, ls="--", lw=1.5)
    ax.text(1.5e-3, 0.62, "the floor: never less than this", color=BLUE, fontsize=12.5)
    ax.plot([BODY], [above_floor(f, BODY)], "o", color=ORANGE, ms=9)
    ax.text(BODY / 1.5, above_floor(f, BODY) * 1.2, "body heat", ha="right", fontsize=13)
    ax.set(xlabel="temperature (kelvin)", ylabel="noise, as times the floor", title="Cool a thing down and\nsome noise stays", ylim=(0.5, 1e5))
    faint_grid(ax)
    ax = axes[1]
    a = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(a), np.sin(a), color=SOFT, ls="--")
    ax.fill(2.2 * np.cos(a), np.sin(a) / 2.2, color=ORANGE, alpha=0.35, lw=0)
    ax.plot(2.2 * np.cos(a), np.sin(a) / 2.2, color=ORANGE)
    ax.annotate("", (0, 1.0), (0, 2.0), arrowprops={"arrowstyle": "-|>", "color": BLUE, "lw": 2.5})
    ax.annotate("", (0, -1.0), (0, -2.0), arrowprops={"arrowstyle": "-|>", "color": BLUE, "lw": 2.5})
    ax.text(0, 2.15, "what: clear", ha="center", fontsize=13)
    ax.text(0, -2.5, "when: blurred", ha="center", fontsize=13)
    ax.set(aspect="equal", xlim=(-2.5, 2.5), ylim=(-2.8, 2.8), xticks=[], yticks=[], title="Squeeze one, and\nthe other spreads")
    ax.spines[:].set_visible(False)
    ax = axes[2]
    order = sorted(ask, key=lambda q: ask[q][0])
    ax.barh(range(len(order)), [ask[q][0] for q in order], color=[ORANGE if q == "light" else BLUE if q == "time" else "#cfcfcf" for q in order])
    words = {"otherworld": "another world", "elsewhere": "events elsewhere", "body": "out of the body", "past": "own past"}
    ax.set_yticks(range(len(order)), [words.get(q, q) for q in order], fontsize=11.5)
    ax.set(xlabel="link with clear senses", title=f"{n} people: what clear\nsenses go with")
    faint_grid(ax, "x")
    finish(fig, __file__, "No side can be silent, but the floor lies far below any brain. " + (
        "Clear senses do go with the light" if verdicts["light"] else "Clear senses don't single out the light"), 78)


if __name__ == "__main__":
    main(quick=quick_flag())
