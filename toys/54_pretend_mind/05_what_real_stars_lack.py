"""Level 5 - what a real star has, and what it lacks, for each ability on the ladder.
Status: [Proposed here].

Measured star numbers are set beside what the model star needed: how fast news travels inside
the Sun, how much its surface could hold and for how long, what thinking would cost, and whether a
solid star would make the better notebook. The stellar numbers are published ones; the
comparison is this study's.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import G, KB, np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _star_mind import SUN_C, Star, sun_sound_speed  # noqa: E402

MU0 = 4e-7 * np.pi
R, M, LSUN = 6.957e8, 1.988e30, 3.828e26


def main(quick=False):
    print(toy_title(__file__), "\n")
    star = Star(0, tune_reflex=False)
    b = star.body
    # how big is the toy's picture of itself?
    links = int(b.A.sum()) + 3 * b.K.shape[0]           # links, plus pull, keep and push for each part
    bits = 16 * links
    habit = 48 * 150 * 48
    print(f"the toy's picture of itself: {links} numbers, about {bits} bits; the practised habit needs {habit} numbers, {habit / links:.0f} times more")
    # 1 sensing: how fast can news travel inside the Sun?
    r = np.linspace(0.01, 0.95, 400)
    f = sun_sound_speed(r) * 1e3
    edge = np.sum(np.diff(r) * R / ((f[1:] + f[:-1]) / 2))
    print(f"sound, centre to 95 % of the way out: {edge / 60:.0f} min")
    rho = 200.0                                          # kg/m3 near the base of the churning layer (order of magnitude)
    for tesla in (1, 10):
        va = tesla / np.sqrt(MU0 * rho)
        c = np.interp(0.7, SUN_C[:, 0], SUN_C[:, 1]) * 1e3
        print(f"magnetic waves at 0.7 of the radius, field {tesla} T: {va:.0f} m/s, {c / va:.0f} times slower than sound there")
    # 2 memory: how much could the surface pattern hold, and for how long?
    gran = 4e6
    print(f"4 million granules as yes/no marks hold {gran:.1e} bits, {gran / bits:.0f} toy pictures, but each lasts 8 to 20 min "
          f"= {8 * 60 / b.step_s:.0f} to {20 * 60 / b.step_s:.0f} steps, against the 24,000 steps ({24000 * b.step_s / 86400:.0f} days) the toy watched itself to learn")
    # 3 to 5: energy for thinking
    need = bits / b.step_s * KB * 1e4 * np.log(2)
    print(f"rewriting the whole picture every step at 10,000 K costs at least {need:.1e} W; the Sun gives off {LSUN:.1e} W")
    # does a push from inside beat a push from outside to the act?
    print("in the Sun the news (sound) and the disturbance (sound) are the same thing, so the news never arrives first")
    # a solid star is the better notebook: news crosses faster and the pattern stays put
    rho_wd = 0.6 * M / (4 / 3 * np.pi * (0.0127 * R)**3)
    print(f"white dwarf (0.6 solar masses): news across in roughly {1 / np.sqrt(G * rho_wd):.0f} s; its core freezes solid over about a billion years")
    print(f"magnetar crust: half a beat of the lowest tone seen (17.9 Hz) is {1000 / 17.9 / 2:.0f} ms; tones were followed for up to about 350 s")
    if quick:
        return
    step = b.step_s
    name = ["what the model star needed:\nits picture kept while it watched itself", "a granule on the Sun", "one turn of the Sun's magnetism", "marks in a frozen white dwarf"]
    last = [24000 * step, 14 * 60, 11 * 3.156e7, 1e9 * 3.156e7]
    fig, ax = plt.subplots(figsize=(10, 4.2))
    y = np.arange(4)[::-1]
    ax.barh(y, last, color=["#2a78d6"] + ["#9a9a94"] * 3, height=0.6)
    for yy, v, s in zip(y, last, ("71 days", "8 to 20 minutes", "11 years", "over a billion years")):
        ax.text(v * 1.5, yy, s, va="center")
    ax.set_xscale("log")
    ax.set_xlim(60, 1e20)
    ax.set_yticks(y, name)
    ax.set_xlabel("how long the pattern stays put, seconds")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.suptitle("The Sun's small patterns vanish long before it could learn a picture of itself", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
