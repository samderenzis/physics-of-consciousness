"""Level 3 - how far away a hand can be and still be yours.
Status: [Proposed here].

A rubber hand stops feeling like your own once what you see lags what you feel by about
0.3 s (Shimada et al. 2009). If that is what sets the edge of a self, the edge is a
distance: news has to go out and back inside the window. The toy turns the window into
distances for nerves, sound and light, and asks which places fit inside one self.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import C, np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, MUTED, ORANGE, clean  # noqa: E402

WINDOW = 0.3   # s
PLACES = [("own fingertips, by nerve", 1.0, 50.0), ("robot hand in the next town", 2e4, C), ("far side of the Earth", 2.0e7, C),
          ("high-orbit satellite", 3.6e7, C), ("the Moon", 3.84e8, C), ("Mars at its nearest", 5.5e10, C)]


def reach(speed, window=WINDOW):
    """Farthest place that can answer inside the window."""
    return speed * window / 2


def main(quick=False):
    print(toy_title(__file__), "\n")
    print("  carried by          a self could reach")
    for name, v in (("slow nerve, 5 m/s", 5.0), ("fast nerve, 50 m/s", 50.0), ("sound in air", 343.0), ("light or radio", C)):
        r = reach(v)
        print(f"  {name:20s} {r:16,.2f} m" if r < 1e5 else f"  {name:20s} {r/1000:13,.0f} km")
    print("\n  place                          round trip   inside one self?")
    trip = []
    for name, d, v in PLACES:
        trip.append(2 * d / v)
        print(f"  {name:30s} {trip[-1]:9.4g} s   {'yes' if trip[-1] < WINDOW else 'no'}")
    b = {"a talk, at 39 bits a second": 39.0, "a talk, at 10 bits a second": 10.0, "the bridge between your own halves": 2e8 * 10}
    print("\n  link                                  shares one item (2.6 bits)   shares a whole memory (1e15 bits)")
    for name, r in b.items():
        years = 1e15 / r / 3.156e7
        long = f"{years:,.0f} years" if years > 1 else f"{1e15/r/86400:.0f} days"
        print(f"  {name:38s} {2.6/r:12.2g} s {long:>32s}")
    print("  (the bridge is taken as 200 million fibres at 10 bits a second each)")
    print(f"\n  News told on at a steady rate, one telling a day by each person who has it, reaches 8.2 billion people in about {np.log(8.2e9):.0f} days.")
    print("  If every exchange between neighbours loses 1 % of a pattern it reaches "
          f"{1/np.sqrt(0.01):.0f} neighbours deep; if 0.01 %, {1/np.sqrt(1e-4):.0f}.\n")
    day = np.log(8.2e9)
    felt = 0.295                                              # s, one settling of the human wiring (toy 57.2)
    n_h, n_g = 5000 * 365.25 / day, 1.3e10 / 2e5
    print(f"  5,000 years of history hold {n_h:,.0f} such moments; a person has that many in {n_h * felt / 3600:.1f} hours.")
    print(f"  A galaxy with 200,000 years for a round trip has had {n_g:,.0f}, a person's {n_g * felt / 3600:.1f} hours.")
    print(f"  A 30 m body at 50 m/s answers its own tail in {60 / 50:.1f} s.")
    spread = 0.10 ** 2 / (2 * 0.3)                            # m2/s, agreement crossing 10 cm in 0.3 s
    for g in (10, 3, 1.7):
        print(f"  Held by {g:g} body reports a second, a spread-out presence would reach {100 * np.sqrt(spread / g):.1f} cm.")
    print()
    if quick:
        return
    fig, ax = plt.subplots(figsize=(10, 4.4))
    y = np.arange(len(PLACES))[::-1]
    for yi, (name, _, _), t in zip(y, PLACES, trip):
        inside = t < WINDOW
        ax.plot([1e-5, t], [yi, yi], color=BLUE if inside else ORANGE, lw=2, ls="-" if inside else "--")
        ax.plot([t], [yi], "o" if inside else "s", ms=10, color=BLUE if inside else ORANGE, mec="white", mew=1.5)
        label = f"{t*1000:.2g} ms" if t < 0.1 else f"{t:.2g} s" if t < 100 else f"{t/60:.0f} min"
        ax.text(t * 1.5, yi, label, va="center", fontsize=9.5, color=INK)
    ax.axvline(WINDOW, color=INK, lw=1.4)
    ax.text(WINDOW * 0.86, 5.52, "can feel like yours", ha="right", fontsize=9.5, color=MUTED)
    ax.text(WINDOW * 1.16, 5.52, "too late to be you", ha="left", fontsize=9.5, color=MUTED)
    ax.set_xscale("log")
    ax.set_xlim(1e-5, 3e4)
    ax.set_ylim(-0.6, 5.9)
    ax.set_yticks(y)
    ax.set_yticklabels([p[0] for p in PLACES])
    clean(ax, "time for an answer to come back (log scale)", "", "")
    ax.set_xticks([1e-4, 1e-2, 1, 100, 1e4])
    ax.set_xticklabels(["0.1 ms", "10 ms", "1 s", "100 s", "3 h"])
    fig.suptitle("You might end where answers come back too late: orbit is inside you, the Moon is not", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
