"""Level 3 - Two-way or closing? Who passes the tunnel again on the way home, and who gets back at all.

Status: [Proposed here] 57 public accounts, sorted earlier by one reader. The count was known before this test was set, so it is not blind.
"""
import os
import sys

from scipy.stats import binom

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, GREEN, ORANGE, SOFT, VIOLET, faint_grid, finish  # noqa: E402

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data", "section69_lists")

PASSAGE = ("tunnel.", "dark.", "move.")
TURN = tuple("ret." + w for w in "toldback nottime choice mission family border must debate notwant called".split())
BACK = tuple("ret." + w for w in "pulled pushed reenter wake heavy reversed fade struggle".split())


def load():
    for name in ("open_lists_accounts.txt", "open_lists_accounts_new.txt"):
        for line in open(os.path.join(DATA, name), encoding="utf-8"):
            if not line.startswith("#") and line.strip():
                yield [x.split("/")[0] for x in line.strip().split("|")[1].split(";")]


def neck(t, tau, prop):
    """Radius of the opening, 1 at the start. prop is how much one traveller holds it open."""
    return prop + (1 - prop) * np.exp(-t / tau)


def main(quick=False):
    out = again = told = 0
    for ms in load():
        if not any(m.startswith(BACK) for m in ms):
            continue
        told += 1
        turns = [i for i, m in enumerate(ms) if m.startswith(TURN)]
        t = max(turns) if turns else min(i for i, m in enumerate(ms) if m.startswith(BACK)) - 1
        if any(m.startswith(PASSAGE) for m in ms[:t + 1]):
            out += 1
            again += any(m.startswith(PASSAGE) for m in ms[t + 1:])
    chance = {p: binom.cdf(again, out, p) for p in (.76, .40, .25)}
    print(f"{told} accounts tell the return; {out} of them went out by a tunnel, a dark or a pull; {again} pass one again on the way home")
    for p, c in chance.items():
        print(f"  if the way is open both ways and {100*p:.0f} % tell it twice, that few happens {100*c:.2g} % of the time")
    print("test T4:", "LOSS for a two-way passage" if chance[.25] < .01 else "TIE")
    r = rng(8203)
    n = 2000 if quick else 40000
    away = r.exponential(1.0, n)
    size = {p: neck(away, .7, p) for p in (0, .15)}
    for p, s in size.items():
        first = np.degrees(np.arcsin(np.clip(s * .6, 0, 1)))
        print(f"closing, traveller holds {100*p:.0f} % open: {100*np.mean(s > .2):.0f} % still fit back through; first light {np.median(first):.0f} degrees across the middle half {np.quantile(first, .25):.0f} to {np.quantile(first, .75):.0f}")
    fig, (a, b) = plt.subplots(1, 2, figsize=(11.8, 5.4))
    k = np.arange(out + 1)
    a.bar(k, 100 * binom.pmf(k, out, .76), color=SOFT, alpha=.55, width=1)
    a.bar(k, 100 * binom.pmf(k, out, .25), color=ORANGE, alpha=.8, width=1)
    a.plot([again], [1.2], "v", color=BLUE, ms=16)
    a.text(again + .2, 2.6, f"seen: {again}", color=BLUE, ha="center")
    a.text(out * .76, 100 * binom.pmf(round(out * .76), out, .76) + .8, "two-way,\nwell told", color=SOFT, ha="center")
    a.text(out * .25 + 2.5, 100 * binom.pmf(round(out * .25), out, .25), "two-way, 3 in 4\ndon't mention it", color=ORANGE)
    a.set_ylim(0, 24)
    a.set_yticks([])
    a.spines["left"].set_visible(False)
    a.set_xlabel(f"of {out} who went out by a passage,\nhow many pass it again")
    t = np.linspace(0, 4, 200)
    b.plot(t, neck(t, .7, 0), color=VIOLET, lw=3)
    b.plot(t, neck(t, .7, .3), color=GREEN, lw=3)
    b.axhline(.2, color=SOFT, ls="--")
    b.text(4, .215, "too narrow to pass", color=SOFT, ha="right", va="bottom", fontsize=12)
    b.text(.55, .06, "left alone", color=VIOLET)
    b.text(1.4, .46, "held open by the traveller", color=GREEN)
    b.set_xlabel("time since it opened")
    b.set_ylabel("width of the opening")
    b.set_title("A passage that closes")
    faint_grid(b)
    finish(fig, __file__, "A tunnel you can walk both ways doesn't fit the accounts. One that closes still does.", 62)


if __name__ == "__main__":
    main(quick=quick_flag())
