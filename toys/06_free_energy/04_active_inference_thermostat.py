"""Level 4 - active inference: acting to make observations match a prior.
Status: [Contested] (labels as in the README's label table).

An agent believes ("prefers") that its temperature is 37 C. It senses the
temperature with noise and can act by changing heat output a. It updates
its belief mu by descending free energy and chooses actions that descend
the same quantity, da/dt = -dF/da = -pi_u (o - mu) do/da. The environment
drifts colder (a cold spell at t = 40). A purely perceiving agent ends up
believing it is cold; the acting agent keeps the world near 37 C.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def run(act, gen, T=100.0, dt=0.01):
    pref, pi_p, pi_u = 37.0, 1.0, 4.0
    temp, mu, a = 37.0, 37.0, 0.0
    ts, temps, mus = [], [], []
    for k in range(int(T / dt)):
        t = k * dt
        ambient = 30.0 if t > 40 else 36.0
        temp += dt * (0.5 * (ambient - temp) + a)
        o = temp + gen.normal(0, 0.3)
        mu += dt * 5 * (pi_p * (pref - mu) + pi_u * (o - mu))
        if act:
            a += dt * 2.0 * (-pi_u * (o - mu) - 0.2 * a + 0.5 * (pref - mu))
        ts.append(t)
        temps.append(temp)
        mus.append(mu)
    return np.array(ts), np.array(temps), np.array(mus)


def main(quick=False):
    gen = rng(23)
    T = 60.0 if quick else 100.0
    fig, ax = plt.subplots(figsize=(7, 4))
    for act, ls in [(False, "--"), (True, "-")]:
        t, temp, mu = run(act, gen, T=T)
        lab = "acting agent" if act else "perceiving only"
        print(f"{lab:16s}: final temperature {temp[-1]:.2f} C, final belief {mu[-1]:.2f} C")
        ax.plot(t, temp, ls, label=f"{lab}: true temperature")
        ax.plot(t, mu, ls, alpha=0.6, label=f"{lab}: belief")
    ax.axvline(40, color="k", lw=0.8)
    ax.set(xlabel="time", ylabel="temperature (C)", title="Active inference keeps the preferred state")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
