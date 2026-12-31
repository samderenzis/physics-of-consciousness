"""Level 4 - a throat with something flowing through it: pull, sound and a line of no return.
Status: [Proposed here] (labels as in the README's label table).

N3. Section 15's throat has no pull, no sound and no point of no return, which is
why the wormhole scores 0 on all three in section 17. All three appear if the
surface carries a flow. Take section 15's surface, circumference radius
R = sqrt(rho^2 + b^2), and let a shallow river run along it. Mass and energy give

    (1 - Fr^2) du/u = -dR/R,     Fr = u/c,     c = sqrt(g h)

so a river that ends faster than its own waves must pass through Fr = 1 exactly
where R is smallest, at the throat. This is the de Laval nozzle, and beyond that
line no wave gets back: a horizon made of water and not of gravity (Unruh 1981;
Furuhashi, Nambu & Saida 2006). With loss at the bed, friction Cf over a depth h,
the critical condition becomes dR/R = Cf dx / h and the line moves downstream to

    rho_s / b = (1 - sqrt(1 - 4 s^2)) / (2 s),     s = Cf b / h < 1/2

so the narrowest place comes first and the line of no return after it.
"Upstream speed", "wave" and "loss" are properties of the representational
surface of section 15, not of water in the brain.
"""
import importlib.util
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def load(name):
    spec = importlib.util.spec_from_file_location("t" + name[:2], os.path.join(os.path.dirname(os.path.abspath(__file__)), name))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def froude_both(rho):
    """Froude number along the surface: below 1 for rho > 0 (approach), above 1 beyond the throat."""
    area = np.sqrt(rho**2 + 1)
    lo, hi = np.where(rho > 0, 1e-9, 1.0), np.where(rho > 0, 1.0, 1e3)
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        big = (2.0 / 3.0 * (1 + mid**2 / 2)) ** 1.5 / mid > area
        up = np.where(rho > 0, big, ~big)
        lo, hi = np.where(up, mid, lo), np.where(up, hi, mid)
    return 0.5 * (lo + hi)


def speeds(rho):
    fr = froude_both(rho)
    c = 1 / np.sqrt(1 + fr**2 / 2)
    return fr * c, c


def echo_time(gap, far=5.0, n=20001):
    """Time for a wave to get back from distance `gap` before the throat to `far`."""
    rho = np.geomspace(gap, far, n)
    u, c = speeds(rho)
    f = 1 / (c - u)
    return np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(rho))


def line_shift(s):
    """How far past the narrowest place the line of no return sits, in throat radii."""
    return (1 - np.sqrt(1 - 4 * s**2)) / (2 * s)


def main(quick=False):
    rho = np.linspace(6, -4, 1201)
    u, c = speeds(rho)
    fr = u / c
    k = int(np.argmin(np.abs(rho)))
    print(f"Froude number at the throat {fr[k]:.4f}; five throat radii before it {np.interp(-5, -rho, fr):.3f}, "
          f"three beyond it {np.interp(3, -rho, fr):.2f}")
    h = 1e-3
    grad = (np.subtract(*speeds(np.array([h]))[::-1])[0] - np.subtract(*speeds(np.array([-h]))[::-1])[0]) / (2 * h)
    gaps = [1e-1, 1e-2, 1e-3, 1e-4]
    T = [echo_time(x, n=4001 if quick else 20001) for x in gaps]
    print("time for a call to get back from just before the throat (throat radii per wave speed at rest):")
    for x, y in zip(gaps, T):
        print(f"  from {x:g} b before it: {y:6.2f}")
    print(f"  each factor of ten nearer adds {T[-1] - T[-2]:.2f}; the closed form ln(10)/gradient gives {np.log(10) / grad:.2f}: "
          "it grows without limit, so from the throat it never arrives")
    t2 = load("02_how_late_is_the_rush.py")
    C = t2.raw_curves(1501 if quick else 4001)
    for n in ("S1 throat, no wind", "N3 throat with a wind"):
        print(f"{n:22s} half size at {100 * t2.half_share(*C[n]):.1f} % of the episode")
    drop = 1 / (1 + fr)
    print(f"a voice from behind, heard by someone carried along, keeps {drop[k]:.2f} of its pitch at the throat "
          f"(an octave down) and {np.interp(3, -rho, drop):.2f} three throat radii beyond")
    print("where the line of no return sits once the flow loses energy (s = Cf b / h):")
    for s in (0.01, 0.1, 0.25, 0.4, 0.49):
        print(f"  s = {s:4.2f}: {line_shift(s):.2f} throat radii beyond the narrowest place")
    print("  above s = 0.5 the flow never reaches wave speed: a tunnel with a pull and no line of no return")

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    ax = axes[0]
    R = np.sqrt(rho**2 + 1)
    ax.fill_between(-rho, R, 4.8, color="#e7e7e7")
    ax.fill_between(-rho, -4.8, -R, color="#e7e7e7")
    x = np.linspace(-5.6, 3.6, 13)
    uu = np.interp(x, -rho, u)
    for y in (-0.5, 0.0, 0.5):
        yy = y * np.sqrt(x**2 + 1)
        ax.quiver(x, yy, uu, 0 * uu, angles="xy", scale=22, width=0.006, color="#257de0")
    ax.axvline(0, color="#191919", lw=1.4, ls="--")
    ax.text(-0.15, 4.2, "flow = wave speed", ha="right", fontsize=9)
    s = 0.4
    ax.axvline(line_shift(s), color="#dc3c3d", lw=1.4)
    ax.text(line_shift(s) + 0.12, -4.4, "no return,\nwith loss", fontsize=9, color="#191919")
    ax.set(xlim=(-6, 4), ylim=(-4.8, 4.8), xlabel="distance along the tunnel (throat radii)", title="The throat with a wind")
    ax.set_yticks([])
    ax = axes[1]
    ax.plot(-rho, u, color="#257de0", lw=2.2)
    ax.plot(-rho, c, color="#f47230", lw=2.2)
    ax.text(3.9, np.interp(3.9, -rho, u) + 0.05, "flow", ha="right", fontsize=9)
    ax.text(3.9, np.interp(3.9, -rho, c) + 0.05, "waves", ha="right", fontsize=9)
    ax.axvline(0, color="#191919", lw=1.2, ls="--")
    ax.set(xlabel="distance along the tunnel (throat radii)", ylabel="speed (wave speed at rest = 1)",
           title="Past the throat, no call gets back", xlim=(-6, 4), ylim=(0, 1.6))
    ax = axes[2]
    g = np.geomspace(1e-5, 4, 30 if quick else 60)
    ax.semilogx(g, [echo_time(v, n=3001) for v in g], color="#6a4ce2", lw=2.2)
    ax.invert_xaxis()
    ax.set(xlabel="distance still to go to the throat (throat radii)", ylabel="time for a call to get back",
           title="The last call takes for ever")
    for a in axes:
        a.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
