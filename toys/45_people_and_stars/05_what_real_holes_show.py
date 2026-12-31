"""Level 5 - what has been measured at real black holes, turned into three numbers.
Status: [Established] (labels as in the README's label table).

Inputs are published measurements; every other number is worked out here.
  * the whole answers as one: GW250114's remnant rang at 251.7 Hz and died away
    in 4.09 ms (LIGO-Virgo-KAGRA 2025, arXiv:2509.08099), so the ring lasts
    Q = pi f tau turns-and-a-bit;
  * how much a watcher can read off a settled hole: only mass and spin, so the
    number of tellable-apart values is range / (2 x error) for each;
  * how much it holds: Bekenstein-Hawking entropy S = 4 pi G M^2 / (hbar c), with
    the measured growth in area (about 237,000 to 373,000 km^2 from its masses and spin);
  * how deep each observation reaches: compactness G M / (r c^2).
The bits held are the standard reading of the entropy and are not measured.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import C, G, HBAR, np, plt, quick_flag, rng, savefig  # noqa: E402

M_SUN, DAY = 1.98847e30, 86400.0
F, TAU = 251.7, 4.09e-3
M_REM, DM, SPIN, DSPIN = 62.7, 1.05, 0.68, 0.01
A_BEFORE, A_AFTER = 2.4e5, 4.0e5
LIFE_REPORT_BITS = 2.52e10                 # bits one life reports, section 35
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"


def entropy_bits(m, spin=0.0):
    half = 0.5 * (1 + np.sqrt(1 - spin ** 2))
    return 4 * np.pi * G * (m * M_SUN) ** 2 / (HBAR * C) * half / np.log(2)


def readable_bits():
    masses = np.log((200 / 3)) / (2 * DM / M_REM)       # tellable-apart masses from 3 to 200 suns at this precision
    spins = 1 / (2 * DSPIN)
    return np.log2(masses), np.log2(spins)


def light_orbit(a):
    """Radius (GM/c^2) at which light can circle with the spin; the ringing comes from there."""
    return 2 * (1 + np.cos(2 / 3 * np.arccos(-a)))


def flicker_days(m):
    """Fitted damping time of brightness flicker (Burke et al. 2021), 1e4 to 1e10 suns."""
    return 107 * (m / 1e8) ** 0.38


def lz_count(bits):
    """Number of new patterns met while reading a string once (Lempel & Ziv 1976)."""
    s = "".join("1" if b else "0" for b in bits)
    i, c, n = 0, 0, len(s)
    while i < n:
        k = 1
        while i + k <= n and s[i:i + k] in s[:i + k - 1]:
            k += 1
        c, i = c + 1, i + k
    return c


def pulse_complexity(modes, g, turning=True, cut=0.2, sources=40, samples=100):
    """Section 31's pulse index for a body that answers a blow with a given number of tones.

    The first tone is a hole's: a two-armed pattern that turns round it as it fades.
    """
    t = np.linspace(0, 4, samples)
    resp = np.zeros((sources, samples))
    place = np.linspace(0, 2 * np.pi, sources)[:, None]
    for m in range(modes):
        if m == 0:
            swing = np.cos(2 * place - 2 * np.pi * F * TAU * t) if turning else np.cos(2 * place) * np.cos(2 * np.pi * F * TAU * t)
            resp += np.exp(-t) * swing
            continue
        late = np.clip(t - g.uniform(0, 2, (sources, 1)), 0, None)
        resp += g.standard_normal((sources, 1)) * np.exp(-late / g.uniform(0.3, 3)) * np.sin(2 * np.pi * g.uniform(0.3, 6) * late)
    on = abs(resp) > cut * abs(resp).max()
    p = on.mean()
    H = -p * np.log2(p) - (1 - p) * np.log2(1 - p)
    L = on.size
    return lz_count(on.T.ravel()) * np.log2(L) / (L * H)


def main(quick=False):
    Q = np.pi * F * TAU
    rc = 2 * G * M_REM * M_SUN / C ** 3
    print("1. Disturb it")
    print(f"  one ring at {F} Hz fading in {TAU * 1e3:.2f} ms: quality {Q:.2f}, so {F * TAU:.2f} cycles per fall by a factor e")
    print(f"  that is {TAU / rc:.1f} light-crossings of the horizon radius (source-frame mass, ignoring the redshift stretch)")
    print("  the whole hole answers as one body, with a tone set by mass and spin and by nothing about the blow")
    g = rng(10)
    trials = [pulse_complexity(1, g, turn, cut) for turn in (True, False) for cut in (0.1, 0.2, 0.3)]
    one = f"{min(trials):.2f} to {max(trials):.2f}"
    many = np.mean([pulse_complexity(30, g) for _ in range(2 if quick else 6)])
    print(f"  section 31's pulse test on a one-tone body: {one}; on a body with 30 separate delayed tones: {many:.2f};")
    print("  the clinical line between unconscious and conscious people is 0.31. By that test a bare hole looks asleep.")
    print("2. Settle")
    n = np.log(1e6) * TAU
    print(f"  down to a millionth in {n * 1e3:.0f} ms. Scaled by mass: Sgr A* {TAU * 4.3e6 / M_REM:.0f} s per factor e, M87* {TAU * 6.5e9 / M_REM / 3600:.0f} h")
    for name, m in (("Sgr A*", 4.3e6), ("M87*", 6.5e9)):
        print(f"  the gas around {name} settles far more slowly: flicker damping {flicker_days(m):.0f} days by the fitted relation")
    print("3. Retain")
    bm, bs = readable_bits()
    held = entropy_bits(M_REM, SPIN)
    print(f"  readable from outside once settled: mass {bm:.1f} bits, spin {bs:.1f} bits, {bm + bs:.0f} bits in all")
    print(f"  held, on the entropy reading: {held:.2g} bits, so {(bm + bs) / held:.0e} of it can be read")
    kg = 1.989e30
    a_calc = 16 * np.pi * (G * M_REM * kg / C ** 2) ** 2 * 0.5 * (1 + np.sqrt(1 - SPIN ** 2)) / 1e6
    print(f"  area check: {a_calc:.3g} km^2 from mass and spin against about {A_AFTER:.0e} reported; growth {A_AFTER / A_BEFORE:.2f} times")
    print(f"  one human life reports {LIFE_REPORT_BITS:.1e} bits (section 35), {LIFE_REPORT_BITS / (bm + bs):.0e} times what a hole shows")
    print("  So a bare hole is the lowest thing there is for detail a watcher can read and the highest for detail it holds.")

    reach = [("Earth clocks (Galileo satellites)", 5.972e24 * G / (6.371e6 * C ** 2)),
             ("star S2, closest approach", 1 / (2 * 1400)),
             ("flares circling Sgr A*", 1 / 7), ("bright ring edge, M87* and Sgr A*", 1 / 3),
             ("merged hole, where the ring forms", 1 / light_orbit(SPIN))]
    print("How deep the evidence goes (compactness)")
    for name, phi in reach:
        print(f"  {name:36s} {phi:.2g}")
    print("  Nothing has been observed from inside a horizon, and nothing can be.")

    fig, ax = plt.subplots(1, 3, figsize=(16.2, 4.6), gridspec_kw=dict(width_ratios=[1.1, 1, 1]))
    a = ax[0]
    t = np.linspace(0, 25e-3, 500 if quick else 2000)
    a.plot(t * 1e3, np.exp(-t / TAU) * np.cos(2 * np.pi * F * t), color=BLUE, lw=2)
    a.plot(t * 1e3, np.exp(-t / TAU), color="0.5", lw=1, ls="--")
    a.set(xlabel="milliseconds after the blow", ylabel="size of the ring (start = 1)",
          title="How a real hole answers a blow\n(drawn from the measured pitch and fade)")
    b = ax[1]
    labels = ["what a settled\nhole shows", "what one life\nreports", "what this\nhole holds"]
    vals = [bm + bs, LIFE_REPORT_BITS, held]
    b.bar(range(3), np.log10(vals), color=[BLUE, AQUA, ORANGE], width=0.55)
    for i, v in enumerate(vals):
        b.text(i, np.log10(v) + 1.5, f"{v:.0f}" if v < 1e3 else f"10^{np.log10(v):.0f}", ha="center", fontsize=9)
    b.set_xticks(range(3), labels, fontsize=8)
    b.set(ylabel="bits (powers of ten)", title="Shows almost nothing, holds the most", ylim=(0, 90))
    d = ax[2]
    for i, (name, phi) in enumerate(reach):
        d.plot([1e-10, phi], [i, i], color="0.85", lw=2, zorder=1)
        d.plot([phi], [i], "o", color=BLUE, ms=9, zorder=2)
        d.text(1.3e-10, i - 0.25, name, fontsize=8)
    d.set_xscale("log")
    d.axvline(0.5, color="k", lw=1, ls="--")
    d.text(0.42, -0.55, "horizon", fontsize=8, ha="right")
    d.invert_yaxis()
    d.set(yticks=[], xlim=(1e-10, 1.2), ylim=(4.5, -0.8), xlabel="compactness reached", title="How deep the evidence goes")
    for q in ax:
        q.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
