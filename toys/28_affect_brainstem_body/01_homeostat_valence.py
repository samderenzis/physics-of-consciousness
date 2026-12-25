"""Level 1 - a homeostat whose feeling tone is the rate of change of its free energy.
Status: [Contested] (labels as in the README's label table).

Solms and Friston (2018) and Joffily and Coricelli (2013) treat affect as the
felt side of homeostasis: an organism must keep a few variables (here blood
glucose x and core temperature y) inside viable bounds, and valence tracks
whether its prediction error about them is going down (good) or up (bad).
Here free energy is approximated by the precision-weighted squared error
F = sum_i pi_i (v_i - set_i)^2 / 2, and valence is V = -dF/dt.
An agent acts (eats, moves to shade) to reduce F. A meal and a hot spell
arrive at set times; food and shade take a while to reach. The toy shows that V is negative as a need builds and
turns positive the moment action starts to fix it, before the need is gone:
relief is felt on the way back, not on arrival.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

SET = np.array([5.0, 37.0])        # glucose mmol/L, temperature deg C
PREC = np.array([1.0, 4.0])        # precision of each homeostatic prior


def simulate(steps=600, dt=1.0, act=True, g=None):
    """Glucose falls until food is found at step FOOD; a hot spell starts at HOT and
    shade is reached SHADE_DELAY steps later. Action is rate-limited."""
    g = g if g is not None else rng(2801)
    v = SET.copy()
    hist = np.zeros((steps, 2))
    F = np.zeros(steps)
    for t in range(steps):
        drift = np.array([-0.008, 0.0])               # glucose used up
        if HOT <= t < HOT + 120:
            drift[1] += 0.010                          # hot spell
        err = v - SET
        u = np.zeros(2)
        if act:
            if t >= FOOD and err[0] < -0.05:
                u[0] = 0.03                            # eating, at a fixed rate
            if t >= HOT + SHADE_DELAY and err[1] > 0.02:
                u[1] = -min(0.020, 0.2 * err[1])       # in the shade, cooling
            if t < FOOD and err[0] < 0:
                u[0] = 0.0
        v = v + dt * (drift + u) + g.normal(0, [0.003, 0.001])
        hist[t] = v
        F[t] = 0.5 * np.sum(PREC * (v - SET) ** 2)
    V = -np.gradient(F, dt)
    return hist, F, V


FOOD, HOT, SHADE_DELAY = 200, 380, 40


def main(quick=False):
    steps = 600
    hist, F, V = simulate(steps)
    _, F0, _ = simulate(steps, act=False)
    Vs = np.convolve(V, np.ones(9) / 9, mode="same")
    for name, start, stop in [("hunger", 150, 330), ("heat", 380, 520)]:
        i = int(np.argmax(F[start:stop])) + start
        before = np.mean(Vs[i - 30:i - 2] < 0)
        after = np.mean(Vs[i + 2:i + 30] > 0)
        print(f"{name}: free energy peaks at step {i} (F = {F[i]:.2f}); smoothed valence negative "
              f"{before:.0%} of the 28 steps before, positive {after:.0%} of the 28 steps after, "
              f"while 10 steps after the peak F is still {F[i + 10]:.2f} (relief comes before the need is met)")
    print(f"mean free energy over the run: acting {F.mean():.2f}, not acting {F0.mean():.2f}")
    fig, ax = plt.subplots(2, 1, figsize=(7, 5.5), sharex=True)
    ax[0].plot(F, label="free energy F, acting")
    ax[0].plot(F0, "--", color="tab:gray", label="F, not acting")
    ax[0].set_ylabel("F"); ax[0].set_ylim(0, 1.3 * F.max()); ax[0].legend(fontsize=8)
    ax[1].plot(Vs, color="tab:red"); ax[1].axhline(0, color="k", lw=0.5)
    ax[1].set(xlabel="time step", ylabel="valence -dF/dt (smoothed)")
    ax[0].set_title("Valence as the rate of change of homeostatic free energy")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
