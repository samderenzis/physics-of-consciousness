"""Level 1 - the backwards timeline, and when each ingredient of a mind first appears.
Status: [Proposed here] for the list of ingredients; the dates and entropies are established.

Runs the standard cosmology (Planck 2018) to put an age on each step, works out the
entropy at each step from the massive star's gas to the hole, and draws the whole trace
from today back to the first second on one line.
"""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig  # noqa: E402
from scipy.integrate import quad  # noqa: E402

H0 = 67.4 / 3.0856775814913673e19
OM, OR = 0.315, 9.2e-5
OL = 1 - OM - OR
YR = 3.15576e7
T0 = 2.72548


def age_yr(z):
    f = lambda a: 1 / (a * H0 * math.sqrt(OM * a ** -3 + OR * a ** -4 + OL))
    return quad(f, 0, 1 / (1 + z), limit=400)[0] / YR


def bh_entropy(m):
    return 1.049e77 * m * m


def main(quick=False):
    if quick:
        print("  (nothing to shorten in this toy)")
    now = age_yr(0)
    print(f"age now {now / 1e9:.2f} billion years")
    print("\nAges worked out here")
    for name, z in (("MoM-z14, the earliest confirmed galaxy", 14.44), ("QSO1, a giant black hole with almost no galaxy", 7.04),
                    ("whole universe at body heat, 310 K", 310 / T0 - 1), ("  at 100 C", 373.15 / T0 - 1), ("  at 0 C", 273.15 / T0 - 1),
                    ("light set free (redshift 1090)", 1089.9)):
        print(f"  {name:48s} z = {z:8.2f}   {age_yr(z):.3e} yr after the start")
    z_mu = 1.98e6
    t_mu = age_yr(z_mu)
    print(f"  {'light forgets how it was heated, before':48s} z = {z_mu:.2e}   {t_mu * 365.25:.0f} days")

    print("\nEntropy, in units of the Boltzmann constant")
    nucleons = 1.98847e30 / 1.6605e-27
    star, hole = 20.0, 10.0
    s_star = 20 * nucleons * star          # about 20 per nucleon, Egan & Lineweaver 2010
    print(f"  a {star:.0f}-Sun star, about 20 per nucleon   {s_star:.1e}")
    print(f"  the {hole:.0f}-Sun hole it leaves             {bh_entropy(hole):.1e}   ({bh_entropy(hole) / s_star:.0e} times more)")
    print(f"  the hole in our galaxy, 4.3 million Suns   {bh_entropy(4.3e6):.1e}")
    ratio = 3.1e104 / (5.40e89 + 5.16e89)
    print(f"  all giant holes over all light and neutrinos in the visible universe: {ratio:.0e} (Egan & Lineweaver 2010)")
    print(f"  what an outsider is told about one hole: 3 numbers; what is hidden: {bh_entropy(hole) / math.log(2):.1e} bits")

    print("\nA body's atoms")
    mass = {"H": 9.5, "O": 65.0, "C": 18.5, "N": 2.6}
    aw = {"H": 1.008, "O": 15.999, "C": 12.011, "N": 14.007}
    num = {k: mass[k] / aw[k] for k in mass}
    tot = sum(num.values())
    print(f"  hydrogen: {mass['H']:.1f} % of the weight, {100 * num['H'] / tot:.0f} % of the atoms, made in the first minutes")
    print(f"  everything else: {100 - mass['H']:.1f} % of the weight, made in stars")

    # figure
    sun = now - 4.568e9
    ev = [
        (1 / YR, "1 second", "Neutron share frozen:\noldest readable page", "record"),
        (200 / YR, "3 minutes", "Hydrogen left unburned:\nfuel for every star", "fuel"),
        (t_mu, f"{t_mu * 365.25 / 30.4:.0f} months", "Before this, light forgets\nhow it was heated", "wipe"),
        (age_yr(1089.9), "370,000 years", "Light set free:\nthe microwave background", "record"),
        (age_yr(310 / T0 - 1), f"{age_yr(310 / T0 - 1) / 1e6:.0f} million", "All space at body heat,\nbut nothing to live on", "wipe"),
        (1.8e8, "about 200 million", "First stars: self-control,\ncarbon, first black holes", "make"),
        (age_yr(7.04), "750 million", "Giant holes already here,\nsome before their galaxy", "wipe"),
        (sun, "9.2 billion", "Sun and Earth,\nfrom older stars' ashes", "make"),
        (now - 4.2e9, "about 9.6 billion", "Life: records that\nare copied and mended", "record"),
        (now - 6e8, "13.2 billion", "Nervous systems", "make"),
    ]
    col = {"record": "#2a78d6", "fuel": "#c98a00", "wipe": "#8a8a86", "make": "#e0662f"}
    # evenly spaced steps: a log axis would crush the last ten billion years
    fig, ax = plt.subplots(figsize=(8.2, 9.6))
    ax.set_xlim(0, 10)
    ax.set_ylim(-0.7, len(ev) + 0.35)
    ax.axis("off")
    ax.annotate("", xy=(3.2, -0.55), xytext=(3.2, len(ev) + 0.1), arrowprops=dict(arrowstyle="-|>", color="#444", lw=2))
    ax.text(3.2, len(ev) + 0.18, "Today, 13.8 billion years", ha="center", fontsize=11, weight="bold")
    for i, (t, when, what, kind) in enumerate(ev):
        ax.plot(3.2, i, "o", color=col[kind], ms=15)
        ax.text(2.8, i, when, ha="right", va="center", fontsize=11)
        ax.text(3.65, i, what, ha="left", va="center", fontsize=11)
    order = [("record", "a record begins"), ("fuel", "fuel is set aside"), ("make", "something new is built"), ("wipe", "a past is hidden, or nothing starts")]
    for j, (key, lab) in enumerate(order):
        ax.plot(7.45, 1.0 - 0.32 * j, "o", color=col[key], ms=9)
        ax.text(7.65, 1.0 - 0.32 * j, lab, va="center", fontsize=9)
    fig.suptitle("[Proposed here] The trace, read backwards from the top", fontsize=11, x=0.01, ha="left")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
