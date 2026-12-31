"""Level 1 - The coin is settled when it leaves the thumb; the thumb is what is unsure.
Status: [Established] for the mechanics (Keller 1986; Diaconis, Holmes & Montgomery 2007); the thumb and nerve estimates are derived here.

A coin caught at the height it left makes N = 2 f t half-turns, with t = 2 v / g. If N is nearer an even
number it shows the side it started on. The same launch always gives the same answer, so the toy asks how
much a thumb must vary before the answer is fair, how a wobble leans it, and whether one nerve's timing
jitter, or the smallest fuzziness quantum physics allows, is enough to change it.

Control: a machine with no jitter.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import HBAR, np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, INK, ORANGE, SOFT, faint_grid, finish  # noqa: E402

GRAVITY = 9.81
SPIN = 38.0            # turns per second, middle of the measured 36 to 40
SPEED = 8 * 0.3048     # m/s, middle of the measured 7 to 9 feet per second


def half_turns(speed, spin):
    """Half-turns made before the coin is back at the height it left."""
    return 2 * spin * 2 * speed / GRAVITY


def same_side(turns):
    """True where the coin shows the side it started on."""
    return np.cos(np.pi * turns) > 0


def aimed_speed(spin):
    """The speed nearest SPEED that sits in the middle of a same-side stripe."""
    even = 2 * np.round(half_turns(SPEED, spin) / 2)
    return SPEED * even / half_turns(SPEED, spin)


def chance_same(spread, tries, generator):
    """Chance of the starting side for a thumb whose speed and spin each vary by `spread`."""
    speed = aimed_speed(SPIN) * (1 + spread * generator.standard_normal(tries))
    spin = SPIN * (1 + spread * generator.standard_normal(tries))
    return same_side(half_turns(speed, spin)).mean()


def wobble_chance(angle):
    """Diaconis, Holmes & Montgomery: chance of the starting side when the coin wobbles at `angle`."""
    return 0.5 + np.arcsin(np.clip(1 / np.tan(angle) ** 2, 0, 1)) / np.pi


def main(quick=False):
    g = rng(9601)
    tries = 20_000 if quick else 400_000
    flight = 2 * SPEED / GRAVITY
    turns = half_turns(SPEED, SPIN)
    print(f"In the air {flight:.2f} s, {turns / 2:.0f} full turns, {turns:.0f} half-turns")
    print(f"One half-turn takes {1000 / (2 * SPIN):.0f} ms")
    print(f"One more half-turn needs {100 / turns:.1f} % more push\n")

    spreads = np.array([0, 0.25, 0.5, 0.75, 1, 1.5, 2, 3, 5, 8]) / 100
    chances = np.array([chance_same(s, tries, g) for s in spreads])
    print("  thumb varies by   shows the starting side")
    for s, c in zip(spreads, chances):
        print(f"  {s:12.2%}   {c:18.1%}")
    fair = spreads[np.argmax(np.abs(chances - 0.5) < 0.01)]
    print(f"  first spread tried that is within one point of fair: {fair:.1%}\n")

    angle = np.radians(np.linspace(45.01, 90, 4000))
    lean = angle[np.argmin(np.abs(wobble_chance(angle) - 0.508))]
    phase = g.uniform(0, 2 * np.pi, tries * 5)
    up = (np.cos(lean) ** 2 + np.sin(lean) ** 2 * np.cos(phase) > 0).mean()
    print(f"A steady wobble {90 - np.degrees(lean):.0f} degrees off a clean flip gives 50.8 % "
          f"(checked by turning the coin: {up:.1%})")

    late = np.sqrt(2) * 1e-3 / 2          # their timing error: root two times half of one nerve's 1 ms
    nerve = 2 * SPIN * late
    fast = 2 * 5.0 / (np.pi * 0.01)       # their spin: 5 m/s at the rim of a 1 cm coin
    nerve_fast = 2 * fast * late
    print("\nOne nerve's jitter of 1 ms, with the formula of Albrecht & Phillips (2014)")
    print(f"  with their inputs (5 m/s, a 1 cm coin, {fast:.0f} turns a second): {nerve_fast:.2f} half-turns")
    print(f"  at the measured {SPIN:.0f} turns a second: {nerve:.3f} half-turns, {nerve_fast / nerve:.0f} times less")
    changed = np.mean(~same_side(2 * np.round(turns / 2) + g.uniform(-0.5, 0.5, tries)
                                 + nerve * g.standard_normal(tries)))
    print(f"  so at the measured spin it changes the answer in {changed:.0%} of flips")
    mass, radius = 5.67e-3, 12.1e-3
    inertia = mass * radius ** 2 / 4
    fuzz = np.sqrt(HBAR * flight / inertia) / np.pi
    print(f"  the coin's own quantum fuzziness: {fuzz:.0e} half-turns")

    fig, (a, b) = plt.subplots(2, 1, figsize=(7, 9.6), height_ratios=[1.25, 1])
    vs, fs = np.meshgrid(np.linspace(2.0, 2.9, 700), np.linspace(33, 43, 700))
    a.imshow(same_side(half_turns(vs, fs)), extent=[2.0, 2.9, 33, 43], origin="lower", aspect="auto",
             cmap=plt.matplotlib.colors.ListedColormap([ORANGE, BLUE]), alpha=0.75)
    a.plot([SPEED * 0.875, SPEED * 1.125, SPEED * 1.125, SPEED * 0.875, SPEED * 0.875], [36, 36, 40, 40, 36],
           color=INK, lw=2.5)
    a.text(SPEED, 40.3, "real flips fall in here", ha="center", fontweight="bold",
           bbox=dict(fc="white", ec="none", alpha=0.85, pad=2))
    a.set_xlabel("How hard the thumb pushes (meters per second)")
    a.set_ylabel("Turns per second")
    a.set_title("Blue: starting side.  Orange: other side")
    faint_grid(b)
    b.plot(100 * spreads, 100 * chances, "o-", color=BLUE, ms=8)
    b.axhline(50, color=SOFT, ls="--", lw=1.2)
    b.text(8, 52, "fair", color=SOFT, ha="right")
    b.set_ylim(40, 104)
    b.set_xlabel("How much the thumb varies from flip to flip (%)")
    b.set_title("% that show the side they started on")
    finish(fig, __file__, f"Each launch has only one answer. A thumb that varies by {fair:.0%} is enough to hide it")


if __name__ == "__main__":
    main(quick=quick_flag())
