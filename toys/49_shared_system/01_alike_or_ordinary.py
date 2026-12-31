"""Level 1 - alike, or ordinary: which likenesses between a mind and a black hole mean anything.
Status: [Proposed here] (labels as in the README's label table).

This study's author asked on 26 December 2026 whether a fundamental consciousness and
black holes might share a kind of system. Any two things are alike in some ways,
so each working principle of a hole is asked of an awake person and also of seven
ordinary things. A likeness counts as RARE only if at most 2 of the 7 ordinary
things have it even in part. Scores: 1 yes, 0.5 in part or disputed, 0 no; they
are judgements, one line of reasons each in the section text.

The guard: put each ordinary thing in the mind's seat and run the same count. If
a whirlpool scores as well as a mind, the count is not evidence about minds.

"Opposite" is given one meaning too: on a ratio with a natural middle of 1, the two sit on
opposite sides. Four such ratios are printed, with a phone as the control. The hole swallows
only the microwave background, with a catching area of 27 pi (GM/c^2)^2.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import C, G, H, HBAR, KB, np, plt, quick_flag, savefig  # noqa: E402

THINGS = ["black hole", "awake mind", "sealed box", "locked computer", "living cell", "company", "whirlpool", "star", "line of the sea"]
#            principle                                        relation     hole mind box comp cell comp whirl star sea
ROWS = [
    ("Inside hidden from outside, in practice",              "alike",     1, 1,   1, 1, .5, 1, 0, .5, 1),
    ("Shows little, holds much",                             "alike",     1, 1,   1, 1, 1, 1, 0, 1, 0),
    ("Far more goes in than comes out",                      "alike",     1, 1,   0, 1, .5, .5, 1, 0, 0),
    ("News reaches every part in a few steps",               "alike",     1, 1,   0, 1, .5, 1, 0, 0, 0),
    ("Crossing the edge feels like nothing",                 "alike",     1, 1,   0, 0, 0, 0, 1, 0, 1),
    ("Where the edge lies depends on the viewer",            "alike",     .5, 1,  0, 0, 0, 0, 0, 0, 1),
    ("What is true now is settled by what comes next",       "alike",     1, 1,   0, .5, 0, .5, 0, 0, 0),
    ("Hidden even with every outside measurement in hand",   "alike?",    1, .5,  0, 0, 0, 0, 0, 0, 0),
    ("Loses its record at once",                             "opposite",  1, 0,   0, 0, 0, 0, 1, 1, 0),
    ("As disordered as its size allows",                     "opposite",  1, 0,   0, 0, 0, 0, 0, 0, 0),
    ("Struck, it answers with one simple tone",              "opposite",  1, 0,   .5, 0, 0, 0, 0, 1, 0),
    ("Nothing at all can come out",                          "unlike",    1, 0,   0, 0, 0, 0, .5, 0, 0),
    ("Room inside is set by its surface",                    "unlike",    1, 0,   0, 0, 0, 0, 0, 0, 0),
    ("What went in returns late and all at once",            "unlike",    1, 0,   0, 1, 0, 0, 0, .5, 0),
    ("Can never be switched off or divided",                 "unlike",    1, 0,   0, 0, 0, 0, 0, 0, 0),
    ("Two true accounts that no one can hold together",      "unlike",    1, 0,   0, 0, 0, 0, 0, 0, 0),
]
M_SUN, LN2 = 1.98847e30, np.log(2)
T_CMB, T_BODY = 2.7255, 310.0
ZETA3 = 1.2020569
GLOW_BITS = 41.0                          # bits a second from a 10-sun hole (toy 48.3)
PERSON_IN, PERSON_OUT = 1e9, 10.0         # bits a second (Zheng & Meister 2025, section 13)
BRAIN_W, BRAIN_KG, BRAIN_MAX = 20.0, 1.4, 2.9e42   # W, kg, bits at the Bekenstein bound (section 16)
S_WATER = 3.9e3                           # J/K per kg, entropy of water near body heat
MEM_PERSON, MEM_HOLE = 33.0, 0.005        # memory over one whole moment (toy 48.5)
PHONE_IN, PHONE_OUT = 2e8, 5e7            # bits a second, camera and network in, screen and network out: illustrative
PHONE_KG, PHONE_R, PHONE_S = 0.2, 0.08, 0.5e3      # J/K per kg, rough solid
PHONE_KEEP = 3.15e8 / 0.01                # a stored photo lasting 10 years over a 10 ms refresh
RARE = 2                                    # most ordinary things that may share a rare likeness
BLUE, ORANGE, GREY = "#257de0", "#f47230", "#8a8984"


def table():
    return np.array([r[2:] for r in ROWS], float)


def rare_matches(t, seat, others):
    """Rows where the thing in `seat` matches the hole and at most RARE of `others` do, even in part."""
    match = (t[:, 0] >= 0.5) & (t[:, seat] >= 0.5)
    return match & ((t[:, others] > 0).sum(1) <= RARE)


def entropy_bits(M):
    return 4 * np.pi * G * M ** 2 / (HBAR * C) / LN2


def cmb_catch(M):
    """Bits a second and watts a hole takes from the microwave background."""
    sigma = 27 * np.pi * (G * M / C ** 2) ** 2
    n = 16 * np.pi * ZETA3 * (KB * T_CMB / (H * C)) ** 3
    watts = sigma * C * (np.pi ** 2 / 15) * (KB * T_CMB) ** 4 / (HBAR * C) ** 3
    return n * C * sigma * 3.602 / LN2, watts


def gain_bits(M):
    """Entropy the hole gains a second, in bits: watts over its own temperature."""
    t_h = HBAR * C ** 3 / (8 * np.pi * G * M * KB)
    return cmb_catch(M)[1] / (KB * t_h) / LN2


def max_bits(kg, radius):
    return 2 * np.pi * radius * kg * C / (HBAR * LN2)


def tide_per_metre(M):
    return C ** 6 / (4 * G ** 2 * M ** 2)


def opposites():
    """Four ratios with a natural middle at 1: do a mind and a hole sit on opposite sides, and where is a phone?"""
    M = 10 * M_SUN
    print("  the opposites in numbers, for a 10-sun hole in the dark, a person and a phone")
    caught, watts = cmb_catch(M)
    full_brain = S_WATER * BRAIN_KG / (KB * LN2) / BRAIN_MAX
    full_phone = PHONE_S * PHONE_KG / (KB * LN2) / max_bits(PHONE_KG, PHONE_R)
    shed = BRAIN_W / T_BODY / (KB * LN2)
    print(f"  traffic, 10-sun hole: {caught:.1e} bits/s in, {GLOW_BITS:.0f} out, ratio {caught / GLOW_BITS:.0e}; person: 1e9 in, 10 out, ratio {PERSON_IN / PERSON_OUT:.0e}")
    print(f"  the hole swallows {watts:.1e} W of microwave background")
    print(f"  memory over one whole moment: hole {MEM_HOLE}, person {MEM_PERSON:.0f}, phone {PHONE_KEEP:.0e}")
    print(f"  disorder held over the most possible: hole 1, brain {full_brain:.0e}, phone {full_phone:.0e}")
    print(f"  disorder: the hole gains {gain_bits(M):.1e} bits/s; the brain sheds {shed:.1e} bits/s into the room at 20 W and 310 K")
    print(f"  a time-reversed hole would have traffic ratio {GLOW_BITS / caught:.0e}; a person's is {PERSON_IN / PERSON_OUT:.0e}, on the ordinary hole's side")
    earth = 2 * 9.82 / 6.371e6
    m_gentle = C ** 3 / (2 * G * np.sqrt(earth)) / M_SUN
    print(f"  the edge of a hole pulls apart less than Earth's own surface does ({earth:.2e} per s^2) above {m_gentle:.2g} suns")
    for name, m in (("10 suns", 10), ("Sgr A*", 4.3e6), ("M87*", 6.5e9), ("4e10 suns", 4e10)):
        print(f"    {name}: tide at the edge {tide_per_metre(m * M_SUN) / earth:.1e} times Earth's")


def main(quick=False):
    t = table()
    controls = list(range(2, len(THINGS)))
    if quick:
        print("  (nothing to shorten in this toy)")
    print("  principle                                            relation   ordinary things sharing it")
    for r, row in zip(ROWS, t):
        print(f"  {r[0]:52s} {r[1]:9s}  {int((row[controls] > 0).sum())} of 7")
    mind = rare_matches(t, 1, controls)
    print(f"  likenesses: {int(((t[:, 0] >= .5) & (t[:, 1] >= .5)).sum())} of {len(ROWS)}; rare ones: {int(mind.sum())}")
    counts = {THINGS[1]: int(mind.sum())}
    for c in controls:
        counts[THINGS[c]] = int(rare_matches(t, c, [k for k in controls if k != c]).sum())
    print("  the guard, rare likenesses to a hole with each thing in the mind's seat:")
    print("   ", ", ".join(f"{k} {v}" for k, v in counts.items()))
    no_sea = rare_matches(t, 1, [c for c in controls if THINGS[c] != "line of the sea"])
    print(f"  leaving out the line of the sea as a control changes the mind's count to {int(no_sea.sum())}")
    sea = THINGS.index("line of the sea")
    print(f"  of the mind's rare likenesses, {int((mind & (t[:, sea] > 0)).sum())} belong to the line of the sea as well")
    opp = np.array([r[1] == "opposite" for r in ROWS])
    n_opp = [(t[opp][:, c] < 0.5).sum() for c in controls]
    print(f"  opposites: {int(opp.sum())}; ordinary things on the mind's side of each, out of 7:",
          [int((row[controls] < 0.5).sum()) for row in t[opp]], "; per thing", [int(k) for k in n_opp])

    opposites()

    fig, ax = plt.subplots(figsize=(11.5, 7.4))
    col = {"alike": BLUE, "alike?": BLUE, "opposite": ORANGE, "unlike": GREY}
    n = len(ROWS)
    xs = [0, 1] + [k + 0.6 for k in controls]
    for i, (r, row) in enumerate(zip(ROWS, t)):
        y = n - 1 - i
        if mind[i]:
            ax.axhspan(y - 0.5, y + 0.5, color=BLUE, alpha=0.10, lw=0)
        for x, v, k in zip(xs, row, range(len(row))):
            c = col[r[1]] if k == 1 else "#3a3a38"
            ax.scatter(x, y, s=120, facecolor=c if v == 1 else "white", edgecolor=c if v > 0 else "#d5d4cf", lw=1.6, zorder=3)
            if v == 0.5:
                ax.scatter(x, y, s=34, color=c, zorder=4)
        ax.text(9.5, y, r[1], va="center", fontsize=9.5, color="#3a3a38")
        ax.plot(9.25, y, "s", ms=7, color=col[r[1]])
    ax.set_yticks(range(n), [r[0] for r in ROWS][::-1], fontsize=9.5)
    ax.set_xticks(xs, [s.replace(" ", "\n", 1) for s in THINGS], fontsize=9)
    ax.xaxis.tick_top()
    ax.plot([1.8, 1.8], [-0.5, n - 0.5], color="#d5d4cf", lw=1)
    ax.text(5.6, -1.0, "seven ordinary things", ha="center", fontsize=9, color="#5a5a56")
    ax.set_xlim(-0.6, 11.2)
    ax.set_ylim(-1.4, n - 0.4)
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    fig.text(0.01, 0.012, "Filled: yes.  Dot in a ring: in part, or disputed.  Pale ring: no.  Shaded rows: likenesses that at most two ordinary things share.", fontsize=9, color="#3a3a38")
    fig.suptitle("[Proposed here] Most likenesses between a mind and a black hole are ordinary; four are not", fontsize=11.5, x=0.01, ha="left")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
