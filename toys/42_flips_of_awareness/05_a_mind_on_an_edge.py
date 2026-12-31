"""Level 5 - why flips are sudden, and what a tiny push could and could not do.
Status: [Proposed here] (labels as in the README's label table).

Section 5's ignition model has two stable states. The same picture, in its
simplest form, is a ball in a double well:
    dx = (x - x^3 + s) dt + sqrt(2 D) dW,   edge at s = 2 / (3 sqrt 3) = 0.385
x is which reading of the situation the mind is in, s is strain (tiredness,
danger, conflict) tilting it towards the other reading, D is ordinary noise.
Three results:
  1. The crossing itself is quick compared with the wait, however long the
     wait was, so "it came out of nowhere" is what any such system reports.
  2. A push far too small to notice changes the chance of a flip most for a
     mind already strained part of the way to its edge. How much more depends on
     the noise: the quieter the mind, the sharper the difference.
  3. A push that carries no knowledge of what is coming adds true and false
     alarms alike. Only a push that depends on the outcome moves the ratio
     between them, and that ratio is what a full count measures.
Rates come from the exact mean first-passage integral; a simulation checks one
of them and supplies the crossing times.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

D = 0.06
EDGE = 2 / (3 * np.sqrt(3))
WAIT = 20.0          # length of one critical moment, model units
PUSH = 0.01          # 2.6 % of the edge


def mean_wait(s, noise=D):
    """Exact mean time to leave the starting well and reach the far one."""
    r = np.sort(np.roots([-1, 0, 1, s]).real)
    a, c = r[0], r[2]
    x = np.linspace(-2.6, c, 6000)
    u = -(x**2 / 2 - x**4 / 4 + s * x) / noise
    h = x[1] - x[0]
    inner = np.cumsum(np.exp(-(u - u.min()))) * h
    keep = x >= a
    return np.sum(np.exp(u[keep] - u.min()) * inner[keep]) * h / noise


def p_flip(s, noise=D):
    return 1 - np.exp(-WAIT / mean_wait(s, noise))


def simulate(g, s, walkers, steps, dt=0.01):
    """Waiting and crossing times. Crossing = last leaving of the start well to first reaching the far one."""
    a = np.sort(np.roots([-1, 0, 1, s]).real)[0]
    x = np.full(walkers, a)
    last = np.zeros(walkers)
    done = np.full(walkers, np.nan)
    cross = np.full(walkers, np.nan)
    path = np.empty(steps)
    for i in range(steps):
        x = x + (x - x**3 + s) * dt + np.sqrt(2 * D * dt) * g.normal(size=walkers)
        path[i] = x[0]
        t = (i + 1) * dt
        live = np.isnan(done)
        last[live & (x <= a)] = t
        new = live & (x >= 0.9)
        done[new] = t
        cross[new] = t - last[new]
    return done, cross, path


def main(quick=False):
    g = rng(5)
    walkers, steps = (300, 8000) if quick else (600, 40000)
    print(f"Edge at strain {EDGE:.3f}; push {PUSH} is {100*PUSH/EDGE:.1f} % of it; noise D = {D}")
    keep = {}
    for s in (0.05, 0.10, 0.20):
        done, cross, path = simulate(g, s, walkers, steps)
        ok = ~np.isnan(done)
        keep[s] = path
        print(f"  strain {s:.2f}: mean wait {mean_wait(s):7.1f} exact, {np.mean(done[ok]):6.1f} simulated "
              f"({100*ok.mean():.0f} % crossed in time); crossing takes {np.mean(cross[ok]):.1f}, "
              f"{100*np.mean(cross[ok])/mean_wait(s):.1f} % of the wait")
    grid = np.linspace(0, 0.34, 35)
    base = np.array([p_flip(s) for s in grid])
    gain = np.array([p_flip(s + PUSH) for s in grid]) - base
    k = int(np.argmax(gain))
    print(f"Chance of a flip in one critical moment: rested {100*base[0]:.2f} %, at strain {grid[k]:.2f} {100*base[k]:.0f} %")
    print(f"  the same push adds {100*gain[0]:.3f} points at rest and {100*gain[k]:.2f} points at strain {grid[k]:.2f}: "
          f"{gain[k]/gain[0]:.0f} times more")
    print(f"  at that strain the push changes {1/gain[k]:.0f} moments to 1; at rest {1/gain[0]:,.0f} to 1")
    for d in (0.03, 0.02):
        b2 = np.array([p_flip(v, d) for v in grid])
        g2 = np.array([p_flip(v + PUSH, d) for v in grid]) - b2
        i = int(np.argmax(g2))
        print(f"  quieter mind, D = {d}: strain {grid[i]:.2f} gains {100*g2[i]:.1f} points against {100*g2[0]:.4f} at rest, "
              f"{g2[i]/g2[0]:,.0f} times more")
    s = grid[k]
    p0, p1 = p_flip(s), p_flip(s + PUSH)
    print("Flip rate before danger divided by flip rate on ordinary days, everyone at that strain:")
    print(f"  push that knows nothing: {p1/p1:.2f}; push only when danger is coming: {p1/p0:.2f}")
    big = [(d, p_flip(s + d) / p0) for d in (0.01, 0.02, 0.05, 0.10)]
    print("  size of a knowing push -> ratio a full count would find:", ", ".join(f"{d}: x{r:.2f}" for d, r in big))
    print("  for comparison, doctors' gut feeling before serious infection: 13 of 21 against 107 of 3,869, "
          f"x{(13/21)/(107/3869):.1f} (Van den Bruel et al. 2012), with cues in plain view")
    fig, ax = plt.subplots(1, 2, figsize=(10.5, 4.2))
    y = keep[0.10]
    t = np.arange(len(y)) * 0.01
    j = int(np.argmax(y > 0.9)) if (y > 0.9).any() else len(y) - 1
    a0, a1 = max(0, j - 6000), min(len(y), j + 2500)
    ax[0].plot(t[a0:a1:10], y[a0:a1:10], color="#2f6690", lw=0.8)
    ax[0].set_xlabel("time (model units)")
    ax[0].set_yticks([-1, 1], ["old view", "new view"])
    ax[0].set_title("Steady strain, sudden flip", fontsize=10)
    ax[1].plot(100 * grid / EDGE, 100 * gain, color="#c8553d", lw=2)
    ax[1].plot([100 * grid[k] / EDGE], [100 * gain[k]], "o", color="#c8553d")
    ax[1].set_ylim(0, 3.6)
    ax[1].set_xlabel("how close the mind already is to its edge, %")
    ax[1].set_ylabel("extra flips from one tiny push, % points")
    ax[1].set_title("The same push matters most to a strained mind", fontsize=10)
    for a in ax:
        a.spines[["top", "right"]].set_visible(False)
    fig.suptitle("[Proposed here] A mind balanced between two views")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
