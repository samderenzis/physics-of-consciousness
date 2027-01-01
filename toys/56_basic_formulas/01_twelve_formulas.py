"""Level 1 - twelve known formulas, each with one new term.
Status: [Proposed here].

Every panel starts from a formula that is already in use and adds one term. The toy checks
that each new version returns the known answer when its term is switched off, works out one
number, and draws both. The known curves are established. The added terms are speculation.
At the end it shows what two of the numbers rest on: the best size of a unit follows the price chosen for it,
and strangers who share a source agree only if it hands them the same draw.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import KB, QE, np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, MUTED, clean, minds, rates, wiring  # noqa: E402


def ignite(drive, b=0.0, late=0.05, tau=0.02, w=1.0, th=0.5, soft=0.08, dt=0.0005):
    """Workspace: time to light up, with a share b of the feedback arriving only after `late` seconds."""
    k = int(late / dt)
    x = np.zeros(int(1.0 / dt) + k)
    for i in range(k, len(x) - 1):
        x[i + 1] = x[i] + dt / tau * (-x[i] + 1 / (1 + np.exp(-(w * (1 - b) * x[i] + w * b * x[i - k] + drive - th) / soft)))
        if x[i + 1] > 0.5:
            return (i + 1 - k) * dt
    return np.nan


def subjects(beta, phi=(1.38, 0.46, 0.46)):
    """Integrated information: effective number of subjects when the maximum wins only softly."""
    p = (np.array(phi) / max(phi)) ** beta
    p /= p.sum()
    p = p[p > 1e-300]
    return np.exp(-(p * np.log(p)).sum())


def collapse(units, gain=0.0):
    """Gravity-timed collapse of `units` tubulins; toy 1.2 needs 1e13 for 25 ms. gain multiplies the rate as (1 + gain)."""
    return 0.025 * 1e13 / units / (1 + gain)


def pair_turn(a, q=1.0):
    """Two linked parts: how fast they go round when the steer is a and the pull is q."""
    return np.sqrt(np.maximum(a * a - q * q, 0))


def moment_cost(t, price, start=10.0, tau=0.1):
    """Free energy left after settling for t seconds, plus a price per second of felt time."""
    return start * np.exp(-t / tau) + price * t


def know(depth, keep, d=2.0):
    """How well a person tells right from wrong at each level of thinking about thinking."""
    return d * keep ** depth


def echo(angle, w=0.9):
    """Gain of a loop of strength w whose signal comes back turned by an angle."""
    return 1 / np.abs(1 - w * np.exp(1j * angle))


def lifetime(temp, gap_ev=0.0, base=5e-20):
    """Life of a quantum state (toy 8.1), with a protecting gap."""
    return base * (temp / 310) ** 1.5 * np.exp(gap_ev * QE / (KB * temp))


def leak(eps, lam=0.6):
    """Conscious agents: steps before an experience is forgotten when a share eps of each step comes from a common source."""
    return -1 / np.log((1 - eps) * lam)


def day(extra, n=2000):
    """Running total of feeling round one day: two needs that rise and are met, out of step."""
    s = np.linspace(0, 2 * np.pi, n)
    x, y = 1 + 0.6 * np.cos(s), 1 + 0.6 * np.sin(s)
    f = 0.5 * (x ** 2 + y ** 2)
    turn = 0.5 * np.cumsum(np.r_[0, (x[1:] + x[:-1]) / 2 * np.diff(y) - (y[1:] + y[:-1]) / 2 * np.diff(x)])
    return s / (2 * np.pi) * 24, -(f - f[0]) + extra * turn


def grain(cells, overhead=0.0):
    """Causal emergence: bits steered per cell spent, when a unit of `cells` cells also costs a fixed overhead."""
    return np.log2(1 + cells) / (cells + overhead)


def strangers(eps, lam=0.6, draw="same moment"):
    """How often two two-way agents that never meet agree, if each takes a share eps of its steps from a source.

    The link c between them obeys c = taken + (1 - eps)^2 lam^2 c with moments of their own, and
    c = eps + (1 - eps) lam^2 c when the source reaches both at once. With draws of their own it is nought.
    """
    c = {"own draws": 0.0, "same draw, own moments": eps ** 2 / (1 - (1 - eps) ** 2 * lam ** 2),
         "same moment": eps / (1 - (1 - eps) * lam ** 2)}[draw]
    return (1 + c) / 2


def best_size(price, growth=1.0):
    """Cells in the best unit, when a unit costs k^growth cells and a fixed price."""
    k = np.arange(1, 20000)
    return int(k[np.argmax(np.log2(1 + k) / (k ** growth + price))])


def main(quick=False):
    print(toy_title(__file__), "\n")
    w, _ = wiring()
    eig = rates(w, w.sum(1).mean())
    need = KB * 310 * np.log(0.025 / lifetime(310)) / QE
    cells = np.arange(1, 4000)
    best = cells[np.argmax(grain(cells, 100))]
    tstar = 0.1 * np.log(10 / (5 * 0.1))
    ang = np.linspace(0.001, np.pi, 4000)
    rows = [
        ("workspace", ignite(0.3), ignite(0.3, b=1e-9), f"half the feedback 50 ms late: {1000*ignite(0.3):.0f} ms becomes {1000*ignite(0.3, b=0.5):.0f} ms"),
        ("integrated information", 1.0, subjects(1e4), f"with beta 2 there are {subjects(2):.2f} subjects, with beta 1 {subjects(1):.2f}"),
        ("gravity collapse", 0.025 * 1e13 / 1e9, collapse(1e9, 0.0), f"one neuron's 1e9 tubulins need the rate raised {collapse(1e9)/0.025:.0e} times"),
        ("linked rhythms", 0.0, pair_turn(0.0), f"at twice the pull they turn at {pair_turn(2.0):.2f} pulls"),
        ("free energy", 10 * np.exp(-0.2 / 0.1), moment_cost(0.2, 0.0), f"at 5 nats a second the best moment lasts {tstar:.2f} s"),
        ("higher-order", 2.0, know(3, 1.0), f"keeping 80 % a level, it falls below 0.5 after {int(np.ceil(np.log(0.25)/np.log(0.8)))} levels"),
        ("recurrent loop", 10.0, echo(0.0), f"a signal that comes back turned by 30 degrees echoes {echo(np.radians(30)):.1f} times, not 10"),
        ("quantum lifetime", 5e-20, lifetime(310, 0.0), f"25 ms at body heat needs a gap of {need:.2f} eV"),
        ("conscious agents", -1 / np.log(0.6), leak(0.0), f"a 30 % common share cuts memory from {leak(0):.1f} to {leak(0.3):.1f} steps"),
        ("combination", 82.0, minds(eig, np.array([0.0]))[0], f"after 0.3 s, 82 regions count as {minds(eig, np.array([0.3]))[0]:.1f}"),
        ("feeling", 0.0, day(0.0)[1][-1], f"with a turning term of 0.5 a day leaves {day(0.5)[1][-1]:+.2f}"),
        ("scale of cause", 1.0, grain(1, 0.0), f"with a fixed cost of 100 cells the best unit has {best} cells"),
    ]
    print("  formula                    known      new, term off   with the term on")
    for name, a, b, text in rows:
        ok = abs(a - b) <= 1e-6 * abs(a) if a else abs(b) < 1e-6      # relative, so tiny numbers are really compared
        print(f"  {name:24s} {a:9.3g} {b:13.3g} {'same' if ok else 'DIFFERS'}   {text}")
    print("\n  the best unit follows the price chosen for it, and is no forecast about brains:")
    print("    " + ", ".join(f"{best_size(c)} cells at {c:,}" for c in (10, 30, 100, 300, 1000)))
    print(f"    at 100, if the cost grows as the 0.8th power of the size it is {best_size(100, 0.8)}, and as the 1.2th, {best_size(100, 1.2)}")
    print("  two agents that never meet, a 30 % share from a common source, agree (50 % is luck):")
    print("    " + ", ".join(f"{d} {strangers(0.3, draw=d):.0%}" for d in ("own draws", "same draw, own moments", "same moment")))
    print()
    if quick:
        return
    fig, axs = plt.subplots(3, 4, figsize=(15, 10))
    ax = axs.ravel()
    kw, nw = dict(color=MUTED, lw=1.6, ls="--"), dict(color=BLUE, lw=2.3)
    dr = np.linspace(0.24, 0.6, 26)
    ax[0].plot(dr, [1000 * ignite(d) for d in dr], **kw)
    ax[0].plot(dr, [1000 * ignite(d, 0.5) for d in dr], **nw)
    clean(ax[0], "strength of the input", "time to awareness, ms", "1. Workspace: the answer is late")
    be = np.linspace(0, 8, 200)
    ax[1].axhline(1, **kw)
    ax[1].plot(be, [subjects(b) for b in be], **nw)
    ax[1].set_ylim(0.9, 3.1)
    clean(ax[1], "beta: how strictly the largest wins", "subjects", "2. Integration: a soft maximum")
    g = np.logspace(0, 6, 100)
    ax[2].loglog(g, np.full_like(g, collapse(1e9)), **kw)
    ax[2].loglog(g, collapse(1e9, g), **nw)
    ax[2].axhline(0.025, color=INK, lw=0.8)
    ax[2].text(1.3, 0.03, "one moment, 25 ms", fontsize=8.5, color=INK)
    clean(ax[2], "extra collapse from integration", "life of the state, s", "3. Collapse: integration speeds it")
    a = np.linspace(0, 2.5, 300)
    ax[3].plot(a, 0 * a, **kw)
    ax[3].plot(a, pair_turn(a), **nw)
    clean(ax[3], "steer, in units of the pull", "how fast it goes round", "4. Rhythms: a one-way part")
    t = np.linspace(0, 0.8, 200)
    ax[4].plot(t, moment_cost(t, 0), **kw)
    ax[4].plot(t, moment_cost(t, 5), **nw)
    ax[4].plot([tstar], [moment_cost(tstar, 5)], "o", color=BLUE, ms=8, mec="white")
    clean(ax[4], "length of the moment, s", "cost, nats", "5. Free energy: felt time has a price")
    k = np.arange(0, 11)
    ax[5].plot(k, know(k, 1.0), **kw)
    ax[5].plot(k, know(k, 0.8), "o-", ms=5, **nw)
    ax[5].axhline(0.5, color=INK, lw=0.8)
    clean(ax[5], "levels of thinking about thinking", "how well you can tell", "6. Higher-order: a leaky ladder")
    ax[6].plot(np.degrees(ang), 0 * ang + 10, **kw)
    ax[6].plot(np.degrees(ang), echo(ang), **nw)
    clean(ax[6], "turn on coming round, degrees", "echo of the loop", "7. Loops: it comes back changed")
    te = np.linspace(280, 320, 100)
    ax[7].semilogy(te - 273.15, lifetime(te), **kw)
    ax[7].semilogy(te - 273.15, lifetime(te, need), **nw)
    clean(ax[7], "temperature, C", "life of the state, s", "8. Quantum states: a protecting gap")
    e = np.linspace(0, 1, 200)[:-1]
    ax[8].axhline(leak(0), **kw)
    ax[8].plot(e, leak(e), **nw)
    clean(ax[8], "share from a common source", "steps remembered", "9. Agents: a shared well")
    tt = np.logspace(-3, 1, 200)
    ax[9].semilogx(tt, 0 * tt + 82, **kw)
    ax[9].semilogx(tt, minds(eig, tt), **nw)
    clean(ax[9], "time you look for, s", "how many wholes", "10. Combining: count by time")
    h, v0 = day(0.0)
    ax[10].plot(h, v0, **kw)
    ax[10].plot(h, day(0.5)[1], **nw)
    clean(ax[10], "hour of the day", "feeling so far", "11. Feeling: a day can leave some over")
    ax[11].loglog(cells, grain(cells), **kw)
    ax[11].loglog(cells, grain(cells, 100), **nw)
    clean(ax[11], "cells in one unit", "bits steered per cell", "12. Scale: a best size appears")
    fig.legend([plt.Line2D([], [], **kw), plt.Line2D([], [], **nw)], ["known formula", "with the new, speculative term"],
               loc="upper right", ncol=2, frameon=False, fontsize=10.5)
    fig.suptitle("Twelve known formulas (grey), each with one new, speculative term (blue)", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
