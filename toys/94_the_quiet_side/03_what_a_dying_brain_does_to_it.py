"""Level 3 - What a dying brain does to it: the light behind the static, driven by published recordings.
Status: [Proposed here] The timings are measured. Reading all of the brain's electrical activity as noise is this study's assumption.

MEASURED. In 56 people whose hearts were stopped for a moment during surgery, the brain's slower rhythms first rose a little, fell from
about 15 seconds on, and the recording was flat after about 30. The fast rhythms took 60 to 90 seconds to come back (Visser et al. 2001).
In 2 of 4 dying patients the fastest rhythms surged, 2 to 391 times in power, before they stopped (Xu et al. 2023).
BORROWED. The eye of toy 94.2.
STRETCHED. All of that activity is taken as the noise that hides the glow. Rival: the glow is carried by the same cells, so what quiets
the noise dims the glow as well. Noise falling as N and glow as N to the power b leaves the light to grow as N to the power (b - 1).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, toy_title  # noqa: E402
from _sides import FALL, START, edge_of, film  # noqa: E402
from _view import say, sky, strip, verdict  # noqa: E402
from _weird import AQUA, BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

FADE, FLAT_AT, BACK = 15.0, 30.0, 75.0        # seconds: the fall begins, the recording is flat, the return takes (60 to 90)


def loudness(t, stopped, back=BACK, surge=1.0):
    """The noise, 1 when well. The heart stops at 0 and is restarted at `stopped`. surge: factor in amplitude from 5 s to the fade."""
    down = np.interp(t, [0, FADE, FLAT_AT], [0, 0, -np.log(FALL)])
    low = np.interp(stopped, [0, FADE, FLAT_AT], [0, 0, -np.log(FALL)])
    up = np.interp(t, [stopped, stopped + back], [low, 0])
    n = np.exp(np.where(t < stopped, down, up))
    return n * np.where((t > 5) & (t < FADE) & (t < stopped), surge, 1.0)


def when(t, edge, size):
    """First moment the light is this large, and last."""
    big = np.flatnonzero(edge >= size)
    return (t[big[0]], t[big[-1]]) if len(big) else (np.nan, np.nan)


def main(quick=False):
    print(toy_title(__file__))
    S = sky(2.0 if quick else 1.0)
    t = np.linspace(0, 160, 1601)
    e = edge_of(1 / loudness(t, 60.0))
    for size in (5, 20, 40):
        a, b = when(t, e, size)
        print(f"heart stopped for 60 s: the light passes {size} degrees at {a:.0f} s and falls below it again at {b:.0f} s")
    print(f"  opening from 2 to 40 degrees takes {when(t, e, 40)[0] - when(t, e, 2)[0]:.0f} s, closing takes {when(t, e, 2)[1] - when(t, e, 40)[1]:.0f} s")
    for back in (60.0, 90.0):
        f = edge_of(1 / loudness(t, 60.0, back))
        print(f"  if the rhythms take {back:.0f} s to return, closing takes {when(t, f, 2)[1] - when(t, f, 40)[1]:.0f} s")
    k = np.linspace(15, 30, 40)
    print(say("the opening, as a film", verdict(film(1 / loudness(k, 60.0), S), S)))
    short = edge_of(1 / loudness(t, 20.0))
    print(f"a stop of 20 s: the light never gets past {short.max():.0f} degrees. Of 10 s: {edge_of(1 / loudness(t, 10.0)).max():.0f}")
    print("a surge before the fall: how large is the light then?")
    for power in (2, 10, 391):
        q = edge_of(1 / np.sqrt(power))
        print(f"  {power:3d} times the power: " + (f"{q:.1f} degrees" if q > 0 else "gone"))
    print("if the cells that carry the glow go quiet too (0 not at all, 1 as much as the noise)")
    share = np.array([0, 0.25, 0.5, 0.75, 1.0])
    print("  " + ", ".join(f"{b:g}: {edge_of(FALL ** (1 - b)):.0f} deg" for b in share))

    fig = plt.figure(figsize=(12.5, 8.6))
    gs = fig.add_gridspec(2, 5, height_ratios=[1.45, 1])
    ax = fig.add_subplot(gs[0, :3])
    for stop, col, name, at in ((60.0, ORANGE, "heart stopped 60 s", (66, 42)), (20.0, AQUA, "20 s", (24, 6))):
        ax.plot(t, edge_of(1 / loudness(t, stop)), color=col)
        ax.text(*at, name, color=col, fontsize=13)
    ax.plot(t[t < 60], np.maximum(edge_of(1 / loudness(t[t < 60], 60.0, surge=4.0)), 0), color=BLUE, ls=":", lw=2.5)
    ax.annotate("a surge\nputs it out", (10, 0.4), (1.5, 33), color=BLUE, fontsize=13, arrowprops={"arrowstyle": "->", "color": BLUE})
    ax.axvspan(30, 60, color="#eeeeee", lw=0, zorder=0)
    ax.text(45, 25, "recording\nflat", ha="center", color=SOFT, fontsize=12)
    ax.set(xlabel="seconds since the heart stopped", ylabel="radius of the light (degrees)", ylim=(0, 47), xlim=(0, 140), title="It opens in seconds and closes in a minute")
    faint_grid(ax)
    ax = fig.add_subplot(gs[0, 3:])
    b = np.linspace(0, 1, 50)
    ax.plot(100 * b, edge_of(FALL ** (1 - b)), color=ORANGE)
    ax.axhline(START, color=SOFT, ls="--", lw=1)
    ax.set(xlabel="how much of the quieting the glow\nshares with the noise (%)", ylabel="largest light (degrees)", ylim=(0, 47), title="If the same cells carry\nboth, nothing opens")
    faint_grid(ax)
    at = np.array([5.0, 18, 24, 45, 100])
    strip([fig.add_subplot(gs[1, i]) for i in range(5)], film(1 / loudness(at, 60.0), sky()), sky(), range(5), [f"{x:.0f} s" for x in at])
    finish(fig, __file__, "On real timings the light would open between 15 and 30 seconds, but only if the glow isn't made by the cells that go quiet", 80)


if __name__ == "__main__":
    main(quick=quick_flag())
