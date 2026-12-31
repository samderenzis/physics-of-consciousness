"""Level 2 - the forgetting number: how many times over has a history been wiped?
Status: [Proposed here] as one yardstick across all these systems; each rate is
established or sourced in the source list. The underlying idea is not new: Layzer (1975)
tied order to things falling out of step with cosmic expansion, and Rovelli (2020)
gave the three conditions for a physical trace.

For any record, N = (time the record has been exposed) / (time one wipe takes), or more
exactly the integral of the wiping rate. The share of the record left is exp(-N).
N far below 1: the past can still be read. N far above 1: it is gone, unless something
keeps copying it. The first case, neutrons and protons in the first second, is solved
from its rate equation. The rest are ratios of sourced times.
"""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import C, G, np, plt, quick_flag, savefig  # noqa: E402
from scipy.integrate import solve_ivp, quad  # noqa: E402

YR = 3.15576e7
MSUN = 1.98847e30
Q = 1.29333          # MeV, neutron minus proton
TAU_N = 878.4        # s, neutron lifetime
AGE_SUN = 4.568e9    # yr
AGE_U = 13.787e9     # yr


def seconds(T):
    """Age of the universe (s) at temperature T (MeV), radiation era, g* = 10.75."""
    return 0.738 * (1.0 / T) ** 2 * math.sqrt(10.75 / 10.75)


def rate_np(T):
    """Neutron to proton rate, 1/s (Bernstein, Brown & Feinberg 1989 fit)."""
    x = Q / T
    return 255.0 / (TAU_N * x ** 5) * (12 + 6 * x + x * x)


def relax_rate(T):
    return rate_np(T) * (1 + math.exp(-Q / T))


def neutron_story(x0, T0, T1=0.2):
    """Neutron share followed from T0 down to T1, started at x0 instead of equilibrium."""
    def rhs(lnT, y):
        T = math.exp(lnT)
        eq = 1 / (1 + math.exp(Q / T))
        dt_dlnT = -2 * seconds(T)
        return [-relax_rate(T) * (y[0] - eq) * dt_dlnT]
    s = solve_ivp(rhs, [math.log(T0), math.log(T1)], [x0], method="LSODA", rtol=1e-9, atol=1e-12)
    return s.y[0, -1]


def wipes_since(T):
    return quad(lambda l: relax_rate(math.exp(l)) * 2 * seconds(math.exp(l)),
                math.log(0.05), math.log(T), limit=200)[0]


def ringdown_time(m_sun, spin):
    """e-folding time (s) of the slowest ringing mode (Berti, Cardoso & Will 2006 fit)."""
    f = (1.5251 - 1.1568 * (1 - spin) ** 0.1292) / (2 * math.pi) * C ** 3 / (G * m_sun * MSUN)
    quality = 0.7000 + 1.4187 * (1 - spin) ** -0.4990
    return quality / (math.pi * f)


def main(quick=False):
    if quick:
        print("  (nothing to shorten in this toy)")
    print("The oldest legible page: the neutron share in the first seconds")
    print("  start at T (MeV)   age (s)   wipes since   final share if begun with 10% / 40% neutrons")
    for T in (3.0, 2.0, 1.0, 0.8, 0.6):
        a, b = neutron_story(0.1, T), neutron_story(0.4, T)
        print(f"  {T:15.1f} {seconds(T):9.2f} {wipes_since(T):13.2f}   {a:.4f} / {b:.4f}   gap kept {(b - a) / 0.3:.3f}")
    lo, hi = 0.3, 3.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if wipes_since(mid) < 1 else (lo, mid)
    t1 = seconds(lo)
    print(f"  one wipe since T = {lo:.2f} MeV, age {t1:.2f} s: before that this page is blank")
    xf = neutron_story(1 / (1 + math.exp(Q / 5.0)), 5.0, 0.2)
    left = xf * math.exp(-(seconds(0.075) * 1.78 - seconds(0.2)) / TAU_N)
    print(f"  neutron share left by helium time {left:.3f}, so helium is {2 * left:.3f} of the mass (measured about 0.245)")

    t_ring = ringdown_time(62.7, 0.68)
    print(f"\nA 62.7 solar-mass hole's own ringing dies in {t_ring * 1e3:.2f} ms per e-fold")
    # every row: name, exposed time (yr), time per wipe (yr), group
    dna_bases = 6.4e9                      # purines in a diploid human cell, half of 1.28e10 bases
    loss = 1.0e4 * 365.25                  # per cell per year, upper figure
    cross = 8.0e3 * 3.0857e13 / 220 / YR   # yr, 8 kpc at 220 km/s
    n_star = 1e11
    relax = n_star / (8 * math.log(n_star)) * cross
    synapse = 10.0 / 365.25 / math.log(2)
    rows = [
        ("Stars' orbits in our galaxy\n(nudges from other stars)", AGE_U * 10 / 13.787, relax, "kept"),
        ("Hot and cold spots of the\nmicrowave background", None, 0.0544, "kept"),
        ("Stardust grains older\nthan the Sun (upper limit)", 1.0, 1.0, "bound"),
        ("Planets' orbits,\nby calculation", AGE_SUN, 1e7 / math.log(10), "wiped"),
        ("The Sun's magnetic pattern", AGE_SUN, 11.0, "wiped"),
        ("Shape of a black hole,\none year after birth", 1.0, t_ring / YR, "wiped"),
        ("One brain protein,\nover 60 years", 60.0, synapse, "renewed"),
        ("One DNA letter,\nover 4 billion years", 4e9, dna_bases / loss, "renewed"),
    ]
    out = []
    print("\n  record                                          forgetting number N   log10")
    for name, span, wipe, group in rows:
        n = wipe if span is None else span / wipe
        out.append((name, n, group))
        print(f"  {name.replace(chr(10), ' '):48s} {n:12.3e}   {math.log10(n):6.1f}   {group}")
    print(f"  (galaxy: crossing {cross:.2e} yr, relaxation {relax:.1e} yr)")
    print(f"  (DNA: one letter-loss time {dna_bases / loss:.0f} yr; a life of 80 yr loses "
          f"{80 * loss / dna_bases:.3f} of its purines if nothing is repaired)")

    fig, ax = plt.subplots(figsize=(10, 6))
    colour = {"kept": "#2a78d6", "bound": "#2a78d6", "wiped": "#8a8a86", "renewed": "#e0662f"}
    for i, (name, n, group) in enumerate(out[::-1]):
        x = math.log10(n)
        ax.plot([0, x], [i, i], color=colour[group], lw=3, solid_capstyle="round")
        if group == "bound":
            ax.annotate("", xy=(-3, i), xytext=(0, i), arrowprops=dict(arrowstyle="-|>", color=colour[group], lw=3))
        else:
            ax.plot(x, i, "o", color=colour[group], ms=11)
    ax.axvline(0, color="#222", lw=1.2)
    ax.set_yticks(range(len(out)), [o[0] for o in out[::-1]], fontsize=9)
    ax.set_xlim(-8, 12.5)
    ax.set_xticks([-6, -3, 0, 3, 6, 9, 12], ["a millionth", "a thousandth", "once", "a thousand", "a million", "a billion", "a trillion"])
    ax.set_xlabel("how many times over the record has been wiped")
    ax.text(-0.25, len(out) - 0.45, "past still readable", ha="right", fontsize=10, color="#2a78d6")
    ax.text(0.25, len(out) - 0.45, "wiped, unless copied afresh", ha="left", fontsize=10, color="#555")
    ax.set_ylim(-0.7, len(out) + 0.1)
    from matplotlib.lines import Line2D
    ax.legend([Line2D([], [], color=c, lw=3, marker="o") for c in ("#2a78d6", "#8a8a86", "#e0662f")],
              ["left alone, and kept", "wiped, and gone", "wiped, and rewritten by life"], loc="lower right", fontsize=9, frameon=False)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.grid(axis="x", color="#e6e6e2", lw=0.8)
    ax.set_axisbelow(True)
    fig.suptitle("[Proposed here] In this list, only life keeps a record that gets wiped", fontsize=12, x=0.01, ha="left")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
