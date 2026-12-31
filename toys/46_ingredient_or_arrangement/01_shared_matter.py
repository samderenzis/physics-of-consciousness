"""Level 1 - shared matter: how much of a person is in a star, counted three ways.
Status: [Established]. Published abundances in, arithmetic out.

By weight a person is oxygen and carbon and the Sun is hydrogen and helium. By atom the two are
closer, and by kind of particle they are nearly the same. The toy counts all three as an overlap:
the share of one that finds its match in the other. It then asks two questions about the other
ingredients. Could dark matter pass a message, given how rarely it can knock into itself (the
loosest published limit)? And do electrons line up on their own in either place, going by their
magnetic pull on a neighbour against heat?
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import KB, U, np, plt, quick_flag, savefig  # noqa: E402

YEAR, MAGNETON = 3.156e7, 9.274e-24                   # s; J/T
MASS = dict(H=1.008, He=4.003, C=12.011, N=14.007, O=15.999, Ne=20.18, Na=22.99, Mg=24.305, Si=28.09,
            P=30.97, S=32.06, Cl=35.45, K=39.10, Ca=40.08, Fe=55.85)
PROTONS = dict(H=1, He=2, C=6, N=7, O=8, Ne=10, Na=11, Mg=12, Si=14, P=15, S=16, Cl=17, K=19, Ca=20, Fe=26)
BODY = dict(O=65, C=18, H=10, N=3, Ca=1.5, P=1, S=0.25, K=0.25, Na=0.15, Cl=0.15, Mg=0.05, Fe=0.006)   # % by weight
SUN = dict(H=909650, He=88890, O=774, C=330, Ne=112, N=102, Fe=43, Mg=35, Si=32, S=15)                 # per million atoms
CROSS = 0.2                                           # m^2/kg, loosest clump-collision limit (Wittman et al. 2018)
RHO, SPEED, AGE = 0.4 * 1.783e-21, 2.2e5, 13.8e9      # kg/m^3 and m/s near the Sun; years
DARK_ENERGY, DARK_MATTER, ORDINARY = 0.689, 0.11933, 0.02242     # Planck 2018; the last two times h^2


def shares(m):
    total = sum(m.values())
    return {k: v / total for k, v in m.items()}


def overlap(a, b):
    return sum(min(a.get(k, 0), b.get(k, 0)) for k in set(a) | set(b))


def particles(weights):
    """Shares of up quarks, down quarks and electrons, from shares by weight."""
    p = sum(v / MASS[k] * PROTONS[k] for k, v in weights.items())
    n = sum(v / MASS[k] * (round(MASS[k]) - PROTONS[k]) for k, v in weights.items())
    return shares({"up quarks": 2 * p + n, "down quarks": p + 2 * n, "electrons": p})


def main(quick=False):
    if quick:
        print("  (nothing to shorten in this toy)")
    body, sun = shares(BODY), shares({k: v * MASS[k] for k, v in SUN.items()})
    atoms = [shares({k: v / MASS[k] for k, v in m.items()}) for m in (body, sun)]
    kinds = [particles(m) for m in (body, sun)]
    found = [overlap(body, sun), overlap(*atoms), overlap(*kinds)]
    print("  what a person and the Sun have in common")
    for name, v in zip(("elements, by weight", "atoms, counted", "kinds of particle"), found):
        print(f"    {name:22s} {100 * v:3.0f} %")
    print(f"  hydrogen makes {100 * atoms[0]['H']:.0f} % of a person's atoms, from the first minutes; the other {100 * (1 - body['H']):.0f} % of the weight was made in stars")
    h2 = 0.6766 ** 2
    print(f"  the universe: dark energy {100 * DARK_ENERGY:.0f} %, dark matter {100 * DARK_MATTER / h2:.0f} %, ordinary matter {100 * ORDINARY / h2:.1f} %")
    print(f"  a dark matter particle near the Sun is knocked by another at most {AGE * YEAR * RHO * CROSS * SPEED:.0f} times in the age of the universe")
    for name, density, heat in (("brain", 3.3e29, 310), ("centre of the Sun", 6e31, 1.57e7)):
        pull = 1e-7 * MAGNETON ** 2 * density
        print(f"  heat against the magnetic pull between neighbouring electrons, {name}: {KB * heat / pull:,.0f} times stronger")

    fig, ax = plt.subplots(1, 3, figsize=(13, 4.4))
    groups = [("By weight", body, sun, ["O", "C", "H", "He", "N"]), ("By atom", *atoms, ["H", "O", "C", "He", "N"]),
              ("By kind of particle", *kinds, ["up quarks", "down quarks", "electrons"])]
    for a, (title, x, y, keys), v in zip(ax, groups, found):
        at = np.arange(len(keys))
        a.bar(at - 0.2, [100 * x.get(k, 0) for k in keys], 0.38, color="#257de0", label="person")
        a.bar(at + 0.2, [100 * y.get(k, 0) for k in keys], 0.38, color="#f47230", label="the Sun")
        a.set_xticks(at, keys)
        a.set_title(f"{title}: {100 * v:.0f} % in common", fontsize=10.5)
        a.spines[["top", "right"]].set_visible(False)
    ax[0].set_ylabel("share (%)")
    ax[0].legend(frameon=False)
    fig.suptitle("[Established] A person and the Sun: different elements, nearly the same particles", fontsize=11.5, x=0.01, ha="left")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
