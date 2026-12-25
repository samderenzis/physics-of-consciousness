"""Level 5 - a microtubule lattice whose coherent domains trigger OR events, and anaesthesia.
Status: [Speculative] (labels as in the README's label table).

A 13-protofilament cylinder of tubulin dipoles (+1/-1) evolves with
nearest-neighbour coupling J and thermal noise (heat-bath updates). The
aligned fraction |m| stands in for the size of the coherent superposed
region; E_G is taken proportional to it, and an OR event fires when its
running integral passes a threshold, after which half the lattice is reset.
An "anaesthetic" a weakens coupling J(1 - a); a stabiliser (as in the 2024
epothilone B rat study) would strengthen it (at a = -0.15 the change from
a = 0 stays within the run-to-run spread). Averaged over 8 independent runs
per dose (mean and standard deviation printed), the event rate shows a graded
decline as a rises, not a sharp threshold: a toy version of anaesthetic loss of
consciousness. Limits: classical Ising dynamics, no quantum dynamics.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def run(a, gen, steps, runs, n_pf=13, length=40, j0=1.0, temp=1.5, theta=30.0):
    """Event rate per step for `runs` independent lattices (vectorised over runs)."""
    s = gen.choice([-1, 1], size=(runs, n_pf, length))
    j = j0 * (1 - a)
    acc = np.zeros(runs)
    events = np.zeros(runs)
    for _ in range(steps):
        field = (np.roll(s, 1, 1) + np.roll(s, -1, 1) + np.roll(s, 1, 2) + np.roll(s, -1, 2))
        p_up = 1 / (1 + np.exp(-2 * j * field / temp))
        mask = gen.random(s.shape) < 0.3            # partial asynchronous update
        s = np.where(mask, np.where(gen.random(s.shape) < p_up, 1, -1), s)
        acc += np.abs(s.mean(axis=(1, 2)))
        fired = acc >= theta
        if fired.any():
            events += fired
            acc[fired] = 0.0
            reset = (gen.random(s.shape) < 0.5) & fired[:, None, None]
            s = np.where(reset, gen.choice([-1, 1], size=s.shape), s)
    return events / steps


def main(quick=False):
    gen = rng(3)
    steps = 800 if quick else 4000
    runs = 3 if quick else 8
    doses = np.linspace(0, 0.7, 8 if quick else 15)
    means, sds = [], []
    for a in doses:
        r = run(a, gen, steps, runs)
        means.append(r.mean()); sds.append(r.std(ddof=1))
        print(f"anaesthetic a = {a:4.2f}: OR events per step = {means[-1]:.4f} +/- {sds[-1]:.4f} (sd, {runs} runs)")
    stab = run(-0.15, gen, steps, runs)
    print(f"stabiliser (a = -0.15): {stab.mean():.4f} +/- {stab.std(ddof=1):.4f} events per step")
    k = np.polyfit(doses, means, 1)[0]
    print(f"graded decline: linear slope {k:.4f} events per step per unit a")
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.errorbar(doses, means, yerr=sds, fmt="o-", color="tab:purple", capsize=3)
    ax.set(xlabel="anaesthetic strength a (coupling J(1-a))", ylabel="OR events per step",
           title="Toy lattice: graded decline of OR events (mean +/- sd)")
    ax.text(0.02, 0.03, "limits: classical Ising toy, no quantum dynamics", transform=ax.transAxes, fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
