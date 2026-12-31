"""Level 2 - Stars by day: bare awareness, drowned by content, and what sleepers say.

Status: [Proposed here] The curves are drawn with chosen sizes. The sleep counts are read off a published chart (Siclari and others 2013).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag  # noqa: E402
from _weird import AQUA, BLUE, INK, ORANGE, SOFT, faint_grid, finish  # noqa: E402


F, C0 = .20, .20                              # the floor, and how much content it takes to drown it
STAGES = {"dreaming sleep": (8, 14, 17), "light sleep": (21, 39, 42), "deep sleep": (36, 40, 33)}  # blank %, aware without content %, share of 778


def main(quick=False):
    d = np.linspace(0, 1, 60 if quick else 400)           # depth: 0 awake, 1 the deepest
    content = 1 - d
    moment = F * np.exp(-content / C0)
    after = moment * (1 - d)                              # and then it has to be remembered
    print(f"asked in the moment: {100*moment[0]:.2f} % awake, {100*moment[-1]:.0f} % in the deepest state, {moment[-1]/moment[0]:.0f} times more")
    print(f"asked afterwards: most at depth {d[after.argmax()]:.2f}, where {100*after.max():.1f} % tell it; {100*after[-1]:.0f} % in the deepest state")
    q, e = [], []
    for name, (blank_pc, bare, share) in STAGES.items():
        n = 778 * share / 100 * (blank_pc + bare) / 100
        p = bare / (blank_pc + bare)
        q.append(p)
        e.append(1.96 * np.sqrt(p * (1 - p) / n))
        print(f"{name:15s} of about {n:.0f} awakenings with nothing to tell, {100*p:.0f} % say they were aware (give or take {100*e[-1]:.0f})")
    win = q[2] >= q[1] - .05 and q[2] >= q[0] - .10
    loss = q[0] - q[1] > .05 and q[1] - q[2] > .05
    print("test T1:", "WIN" if win else "LOSS" if loss else "TIE", f"(deep sleep is {100*(q[1]-q[2]):.0f} points under light sleep)")
    fig, (a, b) = plt.subplots(1, 2, figsize=(11.5, 5.2))
    a.plot(d, 100 * moment, color=BLUE, lw=3)
    a.plot(d, 100 * after, color=ORANGE, lw=3)
    a.text(.62, 13.5, "asked in\nthe moment", color=BLUE, ha="center")
    a.text(.50, 3.4, "asked\nafterwards", color=ORANGE, ha="center")
    a.set_xticks([0, 1], ["awake", "deepest"])
    a.set_ylabel("tell of bare awareness, %")
    a.set_title("If there is a floor of 20 %")
    faint_grid(a)
    b.bar(range(3), [100 * x for x in q], yerr=[100 * x for x in e], color=[AQUA, AQUA, BLUE], width=.6, error_kw=dict(ecolor=INK, lw=1.5, capsize=5))
    b.axhline(60, color=SOFT, ls="--", lw=1.5)
    b.text(2.45, 62, "pass", color=SOFT, ha="right")
    b.set_xticks(range(3), ["dreaming\nsleep", "light\nsleep", "deep\nsleep"])
    b.set_ylim(0, 100)
    b.set_title('"Aware, can\'t say of what", % of those\nwith nothing to tell')
    faint_grid(b)
    finish(fig, __file__, "A floor should show best in the deepest sleep. In seven sleepers it dips there instead.", 62)


if __name__ == "__main__":
    main(quick=quick_flag())
