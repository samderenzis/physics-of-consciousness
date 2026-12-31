"""Level 4 - A barrier you can see through: the light grows, and nothing passes at the sides.

Status: [Proposed here] Ordinary optics (Snell's window) borrowed as a picture.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, blank, faint_grid, finish  # noqa: E402


def window(ratio):
    return np.degrees(np.arcsin(1 / ratio))


def seen_at(outside, ratio):
    return np.degrees(np.arcsin(np.sin(np.radians(outside)) / ratio))


def main(quick=False):
    t = np.linspace(0, 4, 50 if quick else 400)
    ratio = 1 + (12 - 1) * np.exp(-t)                      # the two sides become alike
    size = window(ratio)
    for want in (0, 1, 2, 3, 4):
        print(f"time {want}: light {np.interp(want, t, size):.0f} degrees in radius")
    n = 3
    rim, inner = window(n), seen_at(60, n)
    share = (rim - inner) / rim
    print(f"with the sides 3 to 1, the window is {rim:.1f} degrees; the outer third of the far side sits in its last {100*share:.0f} % (one part in {1/share:.0f})")
    print(f"the first third of the far side fills {100*seen_at(30, n)/rim:.0f} % of the radius")
    fig, (a, b) = plt.subplots(1, 2, figsize=(11.8, 5.6))
    a.add_patch(plt.Circle((0, 0), 34, color="#20242c"))
    a.add_patch(plt.Circle((0, 0), rim, color="#fff3c4"))
    r = rng(8204)
    for az in np.linspace(0, 2 * np.pi, 24, endpoint=False):
        for out in range(10, 90, 10):
            s = seen_at(out, n)
            a.plot(s * np.cos(az), s * np.sin(az), "o", color=BLUE, ms=3.2)
    for _ in range(45):                                    # one's own side, mirrored in the dark
        ang, rad = r.uniform(0, 2 * np.pi), r.uniform(rim + 2.5, 32)
        a.plot(rad * np.cos(ang), rad * np.sin(ang), "o", color="#4a5262", ms=4)
    a.set_xlim(-36, 36)
    a.set_ylim(-36, 36)
    a.set_aspect("equal")
    blank(a)
    a.set_title("Evenly spread things beyond the window\ncrowd toward its rim")
    b.plot(t, size, color=ORANGE, lw=3)
    b.axhline(0, color=BLUE, lw=3)
    b.text(2.2, size[-1] * .93, "size of the light", color=ORANGE, ha="right")
    b.text(4, 2.2, "movement of things at the sides", color=BLUE, ha="right")
    b.set_xlabel("time, as the two sides become alike")
    b.set_ylabel("degrees")
    b.set_title("It grows while everything else stays still")
    faint_grid(b)
    finish(fig, __file__, "Seen through a barrier, the light would grow with nothing passing by, and be busiest at its edge.", 64)


if __name__ == "__main__":
    main(quick=quick_flag())
