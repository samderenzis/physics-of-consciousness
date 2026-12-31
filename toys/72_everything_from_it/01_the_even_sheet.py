"""Level 1 - The even sheet.
Status: [Established] physics in a simple model; the reading as a first difference is ours.

A sheet starts perfectly even, at zero everywhere. Each spot would rather be +1 or -1, and each
is tied to its neighbours:

    d(phi)/dt = phi - phi^3 + (spreading of phi).

Zero is a balance, like a pencil on its tip. We start it exactly even, then with a nudge of size
eps, and time how long the evenness lasts. Theory: a nudge grows as e^(rate x t), so

    time to break = ln(1 / eps) / rate + constant .
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402

from _weird import BLUE, INK, ORANGE, blank, faint_grid, finish  # noqa: E402

DT = 0.1


def step(phi):
    spread = sum(np.roll(phi, s, a) for s, a in ((1, 0), (-1, 0), (1, 1), (-1, 1))) - 4 * phi
    return phi + DT * (phi - phi ** 3 + spread)


def run(eps, size, longest, gen, extra=0):
    """Steps until the typical height passes one half; then run on for a picture."""
    phi = eps * gen.normal(size=(size, size))
    broke = None
    for t in range(longest):
        phi = step(phi)
        if np.sqrt((phi ** 2).mean()) > 0.5:
            broke = (t + 1) * DT
            break
    for _ in range(extra):
        phi = step(phi)
    return broke, phi


def main(quick=False):
    print(toy_title(__file__) + "\n")
    size, gen = 48 if quick else 128, rng(910)
    nudges = (0.0, 1e-15, 1e-12, 1e-9, 1e-6, 1e-3)
    print("   nudge        evenness lasts")
    times, pics = [], {}
    for eps in nudges:
        t, phi = run(eps, size, 2000, gen, 0 if eps == 0 else 60)
        times.append(t)
        pics[eps] = phi
        print(f"   {eps:<8.0e}     " + (f"{t:6.1f}" if t else "for ever (never moved)"))
    x = np.log(1 / np.array(nudges[1:]))
    slope = np.polyfit(x, times[1:], 1)[0]
    print(f"\n   each nudge a thousand times smaller buys only about {slope * np.log(1000):.0f} more units of time")
    print("   a perfectly even start obeying an even rule can never become uneven. That is Curie's rule (1894).")
    print("   So this start needs a nudge from somewhere, and the source has no somewhere.")
    print(f"\nIn one line: evenness with no nudge lasts for ever; with a nudge of one part in 10^15 it lasts {times[1]:.0f}.")
    fig, ax = plt.subplots(1, 3, figsize=(12, 5), gridspec_kw={"width_ratios": [1, 1, 1.3]})
    for a, eps, word in ((ax[0], 0.0, "No nudge: even for ever"), (ax[1], 1e-15, "A nudge of 1 in $10^{15}$")):
        a.imshow(pics[eps], cmap="RdBu", vmin=-1.1, vmax=1.1)
        a.set_title(word)
        blank(a)
    ax[2].plot([15, 12, 9, 6, 3], times[1:], "o-", color=BLUE)
    ax[2].set_xticks([3, 6, 9, 12, 15], ["thousandth", "$10^{-6}$", "$10^{-9}$", "$10^{-12}$", "$10^{-15}$"], fontsize=10)
    ax[2].set_xlabel("size of the nudge")
    ax[2].set_title("How long evenness lasts")
    ax[2].text(3.2, times[1] * 0.97, "a tiny nudge is\nnearly as good", color=INK, va="top")
    ax[2].set_ylim(0, times[1] * 1.1)
    ax[2].axhline(0, color=ORANGE, lw=0.1)
    faint_grid(ax[2])
    finish(fig, __file__, "Perfect evenness never breaks by itself. The faintest nudge breaks it soon.", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
