"""Level 3 - Near death the hold loosens: out past other lives, and back with part of one.
Status: [Proposed here] What two crossing levels do is established. That the hold on a life loosens near death is this study's play.

MEASURED. When one level is moved past another it may stay itself or change places, and the speed decides (Landau, Zener). Out and back, the chance
to end up changed is highest at a middling speed (Shevchenko, Ashhab & Nori 2010).
BORROWED. The sheet of toy 1, 12 by 12. One life's tone is raised by part of the range and brought back. Everything else stays as it was.
STRETCHED. The raised tone is a body losing its hold. Dull twins: the same trip on a sheet where nothing touches, and the same time with no trip.
Last, what has been counted about past lives and near-death experiences, and how many people a fair count would take.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import scipy.fft as fft  # noqa: E402
from scipy.stats import norm  # noqa: E402
from _common import left_over, np, plt, quick_flag, rng, toy_title  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

SIDE, WIDTH, STRONG, FINE = 12, 100.0, 0.25, 0.02


def trip(speed, people, offset, lift=0.5, touch=1.0, after=0.0, moves=True):
    """Foreign share at the end, the largest donor's share, and the foreign share at the far point.
    With moves=False the same time goes by and nothing is raised."""
    r, c = rng(offset), SIDE // 2
    tone = r.uniform(-WIDTH / 2, WIDTH / 2, (people, SIDE, SIDE))
    tone[:, c, c] = r.uniform(-WIDTH / 2, 0, people)                    # from the lower half, so that there is room to rise
    time = lift * WIDTH / speed
    steps = max(int(np.ceil(time / FINE)), 8)
    h = time / steps
    k = 2 * np.cos(2 * np.pi * np.arange(SIDE) / SIDE)

    def go(wave, count, step, height):
        hop, turn = np.exp(-1j * touch * (k[:, None] + k[None]) * step), np.exp(-0.5j * tone * step)
        for s in range(count):
            own = np.exp(-0.5j * height(s) * step)
            wave = wave * turn
            wave[:, c, c] *= own
            wave = fft.ifft2(fft.fft2(wave) * hop) * turn
            wave[:, c, c] *= own
        return wave

    wave = np.zeros((people, SIDE, SIDE), complex)
    wave[:, c, c] = 1
    wave = go(wave, steps, h, lambda s: moves * lift * WIDTH * (s + 0.5) / steps)
    far = 1 - abs(wave[:, c, c]) ** 2
    wave = go(wave, steps, h, lambda s: moves * lift * WIDTH * (1 - (s + 0.5) / steps))
    ends = [abs(wave) ** 2]
    if after:
        seen = []
        for _ in range(20):
            wave = go(wave, int(after / 20 / FINE), FINE, lambda s: 0.0)
            seen.append(abs(wave) ** 2)
        ends.append(np.mean(seen, 0))
    p = ends[-1]
    foreign = 1 - p[:, c, c]
    p = p.copy()
    p[:, c, c] = 0
    return foreign, p.reshape(people, -1).max(1), far


def a_group(p1, p2, power=0.9, alpha=0.05):
    """People in each group to tell two shares apart, two-sided."""
    z = norm.isf(alpha / 2) + norm.isf(1 - power)
    return int(np.ceil(z * z * (p1 * (1 - p1) + p2 * (1 - p2)) / (p1 - p2) ** 2))


def main(quick=False):
    print(toy_title(__file__))
    people = 100 if quick else 400
    none = trip(10, people, 9930, touch=0.0)[0]
    still = trip(10, people, 9930, moves=False)[0]
    print(f"dull twins. Nothing touches: foreign share at most {left_over(none.max())}. No trip, same time as at speed 10: {100 * (still >= STRONG).mean():.0f} % have a strong leak")
    speeds = (1e4, 300, 30, 10, 1) if quick else (1e4, 3e3, 1e3, 300, 100, 50, 30, 20, 10, 5, 3, 2, 1, 0.5, 0.3)
    found = []
    print("speed     strong leak at the end   one donor gives half of it   elsewhere at the far point")
    for v in speeds:
        f, top, far = trip(v, people if v >= 1 else people // 2, 9931)
        s = f >= STRONG
        found.append((v, s.mean(), far.mean()))
        one = f"{100 * (top[s] >= f[s] / 2).mean():.0f} %" if s.any() else "-"
        print(f"{v:8g} {100 * s.mean():12.0f} % {one:>25} {100 * far.mean():25.0f} %")
    found = np.array(found)
    best = found[found[:, 1].argmax()]
    print(f"the speed that changes people most: {best[0]:g}, with {100 * best[1]:.0f} % strong. For a single other life it can't pass 50 % on average (the double-crossing sum, 2P(1-P))")
    print("how far out, at that speed: " + ", ".join(f"{100 * d:.0f} % of the range: {100 * (trip(best[0], people, 9932, lift=d)[0] >= STRONG).mean():.0f} %" for d in (0.05, 0.1, 0.25, 0.5)))
    now, later = trip(best[0], people, 9933)[0], trip(best[0], people, 9933, after=20.0 if quick else 100.0)[0]
    print(f"does it wear off? Strong at the return: {100 * (now >= STRONG).mean():.0f} %. Averaged over a long time afterwards: {100 * (later >= STRONG).mean():.0f} %")

    print("\nwhat has been counted: past lives told of in or after a near-death experience")
    for who, k, n in (("Moody 1975, as Gibbs 2025 gives it", 0, 50), ("Wells 1993, a review of past lives", 1, 14), ("Wells 1993, a sense of having lived before", 3, 14), ("Gibbs 2025, entries on a public site, at least", 50, 3598)):
        print(f"  {who}: {k} of {n:,} = {100 * k / n:.1f} %")
    print(f"  if 1.4 % were right, none in 50 would turn up {100 * (1 - 50 / 3598) ** 50:.0f} % of the time")
    print("  a fair count, people near death with an experience against people as near without one:")
    for a, b in ((0.02, 0.04), (0.08, 0.16), (0.08, 0.24)):
        print(f"    {100 * a:.0f} % against {100 * b:.0f} %: {a_group(a, b):,} in each group")

    fig, ax = plt.subplots(1, 2, figsize=(13, 6))
    ax[0].semilogx(found[:, 0], 100 * found[:, 1], "o-", color=ORANGE, lw=3)
    ax[0].invert_xaxis()
    ax[0].set(xlabel="fast          speed of the trip          slow", ylabel="come back a quarter or more\nsomeone else (%)", ylim=(-3, 100), title="Too fast, and nothing happens")
    ax[0].set_xticks([1e4, 1e2, 1], ["10,000", "100", "1"])
    ax[0].minorticks_off()
    faint_grid(ax[0])
    depth = np.linspace(0.02, 0.5, 6 if quick else 13)
    ax[1].plot(100 * depth, [100 * (trip(best[0], people, 9934, lift=d)[0] >= STRONG).mean() for d in depth], "o-", color=BLUE, lw=3)
    ax[1].axhline(100 * (still >= STRONG).mean(), color=SOFT, ls="--")
    ax[1].text(50, 100 * (still >= STRONG).mean() + 2, "no trip", color=SOFT, ha="right")
    ax[1].set(xlabel="how far the hold loosens (% of the range)", ylabel="", ylim=(-3, 100), title="The further out, the more comes back")
    faint_grid(ax[1])
    finish(fig, __file__, "Loosen a life's hold and bring it back, and it can return with part of another life in it", 78)


if __name__ == "__main__":
    main(quick=quick_flag())
