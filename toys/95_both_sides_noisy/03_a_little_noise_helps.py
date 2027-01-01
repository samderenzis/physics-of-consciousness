"""Level 3 - A little noise helps: for a listener with a threshold, perfect quiet is as bad as a roar.
Status: [Proposed here] That a little noise can lift a faint signal over a threshold is established. A remote view helped that way is this study's play.

MEASURED. How well people make out a picture under flickering noise hangs on how strong the noise is (Simonotto et al. 1997), and weak currents over
the sight area lower the faintest contrast people can see, at the best strength and not at others (Potok et al. 2023, 28 people).
BORROWED. A cell that fires when signal plus noise pass a threshold. How well firing tells signal from no signal has a peak.
STRETCHED. The far side's own hum is the helping noise. As a dying body goes quiet it passes the best level once on the way out, and once
more on the way home. Rival: a listener with no threshold, for whom less noise is always better (toy 94.5).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.stats import norm  # noqa: E402
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _sides import FALL  # noqa: E402
from _view import sky, strip  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, blank, faint_grid, finish  # noqa: E402

FAINT = 0.6                      # the signal, as a share of the threshold: chosen, anything under 1 is too faint alone


def tells(noise, signal=FAINT, limit=1.0):
    """How well one cell's firing tells signal from none, in units of its own scatter."""
    p, q = norm.sf((limit - signal) / noise), norm.sf(limit / noise)
    return (p - q) / np.sqrt(np.maximum((p * (1 - p) + q * (1 - q)) / 2, 1e-300))


def people_needed(p1, p2, power=0.8, alpha=0.01):
    """Sessions a group to tell two hit rates apart, one-sided."""
    z = norm.isf(alpha) + norm.isf(1 - power)
    return int(np.ceil(z ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p1 - p2) ** 2))


def main(quick=False):
    print(toy_title(__file__))
    n = np.geomspace(0.02, 20, 4000)
    d = tells(n)
    best = n[d.argmax()]
    print(f"a signal at {FAINT:.0%} of the threshold is told best when the noise is {best:.2f} of the threshold")
    print("  how well, as a share of the best: " + ", ".join(f"noise {x:g}: {100 * tells(np.array([x * best]))[0] / d.max():.0f} %" for x in (0.1, 0.3, 0.5, 1, 2, 5, 25)))
    print("  the best noise for other signals: " + ", ".join(f"{s:.0%} of the threshold: {n[tells(n, s).argmax()]:.2f}" for s in (0.3, 0.5, 0.8, 0.95)))
    print("rival, no threshold: " + ", ".join(f"noise {x:g}: {1 / x:.1f} times" for x in (0.1, 0.5, 1, 2)) + " as good as at 1, and never a peak")

    t = np.linspace(0, 160, 1601)
    fall = np.interp(t, [0, 15, 30, 60, 135], [0, 0, -np.log(FALL), -np.log(FALL), 0])
    ok = tells(best * 5 * np.exp(fall)) / d.max()                    # healthy noise put 5 times over the best, silence 5 times under it
    up = np.flatnonzero((ok > 0.8) & (t < 60)), np.flatnonzero((ok > 0.8) & (t > 60))
    print(f"a heart stopped for 60 s, with the best level half way between well and silent: good hearing from {t[up[0][0]]:.0f} to {t[up[0][-1]]:.0f} s and again "
          f"from {t[up[1][0]]:.0f} to {t[up[1][-1]]:.0f} s. In the silence between, {100 * ok[(t > 31) & (t < 59)].mean():.1f} % of the best")
    rate = (1188 / 3885, 0.277)
    print(f"a test: give viewers a hiss at a level drawn by lot. To see {100 * rate[0]:.1f} % against {100 * rate[1]:.1f} % takes {people_needed(*rate):,} sessions a level; "
          f"for 40 % against 30 %, {people_needed(0.4, 0.3):,}")

    S, g = sky(1.0), rng(953)
    light = FAINT * np.exp(-(S["theta"] / 22) ** 4)
    film = []
    for x in (0.12, 1.0, 5.0):
        looks = 12 if quick else 30
        film.append(np.mean([(light + x * best * g.standard_normal(light.shape) > 1) for _ in range(looks)], 0) * S["ok"])
    film = np.array([f / max(f.max(), 1e-9) if f.max() > 0 else f for f in film])

    fig = plt.figure(figsize=(12.5, 9.2))
    gs = fig.add_gridspec(2, 6, height_ratios=[1.05, 1])
    ax3 = [fig.add_subplot(gs[0, 2 * i:2 * i + 2]) for i in range(3)]
    strip(ax3, film, S, range(3), ["too quiet: nothing gets through", "a little noise: there it is", "too loud: lost again"])
    for a in ax3:
        blank(a)
    ax = fig.add_subplot(gs[1, :3])
    x = np.geomspace(0.05, 25, 300)
    ax.semilogx(x, 100 * tells(x * best) / d.max(), color=ORANGE, label="a listener with a threshold")
    ax.semilogx(x, np.minimum(100 / x, 100), color=SOFT, ls="--", label="one without")
    ax.set(xlabel="noise, as times the best level", ylabel="how well it hears (% of best)", xticks=[0.1, 1, 10], xticklabels=["0.1", "1", "10"], title="Perfect quiet is deaf")
    ax.minorticks_off()
    ax.legend(loc="lower center", fontsize=11)
    faint_grid(ax)
    ax = fig.add_subplot(gs[1, 3:])
    ax.plot(t, 100 * ok, color=BLUE)
    ax.axvspan(0, 60, color="#eeeeee", lw=0, zorder=0)
    ax.text(45, 50, "heart\nstopped", ha="center", color=SOFT, fontsize=12)
    ax.set(xlabel="seconds", ylabel="how well it hears (% of best)", title="Twice, in passing:\nonce out, once home")
    faint_grid(ax)
    finish(fig, __file__, "With a threshold, a little noise is what lets a faint thing through, and silence shuts it out", 74)


if __name__ == "__main__":
    main(quick=quick_flag())
