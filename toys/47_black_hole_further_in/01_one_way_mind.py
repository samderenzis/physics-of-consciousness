"""Level 1 - the one-way mind: what a horizon does to a mind spread across it.
Status: [Proposed here] (labels as in the README's label table).

A horizon lets signals in and none out. A mind with one half held outside and
one half falling in therefore keeps its outside-to-inside link and loses the
inside-to-outside one. Every theory that needs a closed loop for one mind
(IIT, recurrent processing) must say that such a mind stops being one, and a
theory that needs only broadcast need not. Sendall (2025, 2026 revision,
arXiv:2512.23105) argued the loop part in general terms. Computed here:
  * the last question: the latest moment, on the falling half's own clock, at
    which it can send a message and still live to hear the reply. Units r_s = c = 1,
    fall from rest far away. The infaller's advanced time obeys
        dv/dr = -r / (1 + sqrt r),
    which is smooth at the horizon, and a reply catches it before r = 0 only if
        int_0^{r_q} r dr / (1 + sqrt r)  >=  2 [ r*(r_out) - r*(r_q) ],
    r*(r) = r + ln|r - 1|;
  * the toy Phi of toys/_phi.py for two coupled halves as the return link fades;
  * the same for a true scrambler, to test section 16's claim about horizons.
An intact head that falls as one piece never loses its loop: both ends cross.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import C, G, np, plt, quick_flag, rng, savefig  # noqa: E402
from _phi import phi, phi_subsystem, xor_of  # noqa: E402
from scipy.integrate import quad  # noqa: E402
from scipy.optimize import brentq  # noqa: E402

M_SUN = 1.98847e30
HOLES = {"10 Msun": 10, "Sgr A*": 4.3e6, "M87*": 6.5e9}
BLUE, ORANGE, AQUA, GREY = "#257de0", "#f47230", "#00b894", "#8a8a8a"


def r_star(r):
    return r + np.log(abs(r - 1.0))


def v_left(r):
    """Advanced time still to run before the singularity, for a fall from rest far away."""
    return quad(lambda x: x / (1 + np.sqrt(x)), 0, r)[0]


def last_question(r_out, think=0.0):
    """Radius of the last message that still gets a reply, and proper time before the crossing."""
    gap = lambda r: v_left(r) - 2 * (r_star(r_out) - r_star(r)) - think  # noqa: E731
    r_q = brentq(gap, 1 + 1e-13, r_out)
    return r_q, 2 / 3 * (r_q ** 1.5 - 1)


def halves(to_inner, to_outer):
    """Six nodes: outer half 0-2, inner half 3-5. Each node is the majority of its two
    own neighbours and one node of the other half; a link of strength w delivers the
    true bit a fraction w of the time and a coin toss otherwise."""
    def node(a, b, cross, w):
        def gate(s):
            real = float(s[a] + s[b] + s[cross] >= 2)
            noise = 0.5 * float(s[a] + s[b] >= 2) + 0.5 * float(s[a] + s[b] >= 1)
            return w * real + (1 - w) * noise
        return gate
    out = [node((i + 1) % 3, (i + 2) % 3, 3 + i, to_outer) for i in range(3)]
    inn = [node(3 + (i + 1) % 3, 3 + (i + 2) % 3, i, to_inner) for i in range(3)]
    return out + inn


def phis(to_inner, to_outer):
    g = halves(to_inner, to_outer)
    return phi(g, 6)[0], phi_subsystem(g, [0, 1, 2]), phi_subsystem(g, [3, 4, 5])


def scrambler_phis(n, trials, g):
    """Toy Phi of random reversible maps on n bits: honest scramblers, not parity rings."""
    vals = []
    for _ in range(trials):
        perm = g.permutation(2 ** n)
        gates = [lambda b, i=i, p=perm: (p[int(sum(int(x) << j for j, x in enumerate(b)))] >> i) & 1
                 for i in range(n)]
        vals.append(phi(gates, n)[0])
    return np.array(vals)


def main(quick=False):
    print("The last question: a falling half and a half waiting outside at r_out")
    rows = {}
    for r_out in (1.5, 3.0, 10.0):
        r_q, tau = last_question(r_out)
        rows[r_out] = (r_q, tau)
        times = "  ".join(f"{name} {tau * 2 * G * m * M_SUN / C ** 3:.3g} s" for name, m in HOLES.items())
        print(f"  waiting at {r_out:4.1f} r_s: last answered message leaves at r = {r_q:.4f} r_s,"
              f" {tau:.4f} r_s/c before the crossing ({times})")
    print("  The loop is broken BEFORE the horizon, and nothing marks the moment for the faller.")
    head = 0.2
    print(f"  An intact head falls whole: its internal round trip stays {2 * head / C * 1e9:.2f} ns, because the")
    print("  part that sent the signal and the part that hears it are both inside by then.")

    print("\nToy Phi of one mind in two halves (bits)")
    cases = {"both ways": (1, 1), "in only": (1, 0), "out only": (0, 1), "cut": (0, 0)}
    res = {k: phis(*v) for k, v in cases.items()}
    for k, (w, o, i) in res.items():
        print(f"  {k:10s} whole {w:.3f}   outer half {o:.3f}   inner half {i:.3f}")
    ws = np.linspace(0, 1, 9 if quick else 33)
    whole = np.array([phis(1, w) for w in ws])
    k = np.argmax(whole[:, 0] > np.maximum(whole[:, 1], whole[:, 2]))
    print(f"  the whole stops being the largest complex when the return link falls below {ws[k]:.2f}")
    print("  one direction lost = Phi of the whole is zero, exactly as if both were lost")

    g = rng(16)
    parity = phi([xor_of(1, 2, 3), xor_of(0, 2, 3), xor_of(0, 1, 3), xor_of(0, 1, 2)], 4)[0]
    sc = scrambler_phis(4, 40 if quick else 300, g)
    print("\nDoes a horizon-like scrambler score high? Section 16 used a parity ring, which is not one.")
    print(f"  parity ring {parity:.2f} bits; random reversible maps on the same 4 bits:")
    print(f"  mean {sc.mean():.2f}, 5th to 95th percentile {np.percentile(sc, 5):.2f} to {np.percentile(sc, 95):.2f},"
          f" above zero in {np.mean(sc > 0.05):.0%}")
    print("  so the claim survives the fairer test: this measure cannot call a scrambling horizon mindless.")

    fig, ax = plt.subplots(1, 3, figsize=(16.2, 4.6))
    # panel 1: spacetime in advanced time minus r (light goes in at 45 degrees)
    r = np.linspace(1e-4, 3.6, 400)
    T = np.array([-v_left(x) for x in r]) - r          # t~ = v - r, singularity at t~ = 0
    a = ax[0]
    a.plot(r, T, color=ORANGE, lw=2)
    a.axvline(3.0, color=BLUE, lw=2)
    a.axvline(1.0, color="k", lw=1, ls="--")
    r_q = rows[3.0][0]

    def outgoing(r0, r1, num=200):
        x = np.linspace(r0, r1, num)
        t0 = -v_left(r0) - r0
        return x, t0 + (x + 2 * np.log(x - 1)) - (r0 + 2 * np.log(r0 - 1))
    for r0, col, ls in ((r_q, "k", "-"),):
        x, tt = outgoing(r0, 3.0)
        a.plot(x, tt, color=col, lw=1.3, ls=ls)
        back = np.linspace(0.0, 3.0, 50)
        a.plot(back, tt[-1] + (3.0 - back), color=col, lw=1.3, ls=ls)
    a.plot([r_q], [-v_left(r_q) - r_q], "o", color="k", ms=6)
    a.annotate("last question\nthat gets an answer", (r_q, -v_left(r_q) - r_q), (1.2, -4.6), fontsize=8,
               arrowprops=dict(arrowstyle="-", lw=0.6))
    a.text(3.05, -1.2, "half waiting outside", rotation=90, ha="left", va="center", fontsize=8)
    a.text(1.45, -2.45, "falling half", fontsize=8, ha="right")
    a.text(0.96, 0.75, "horizon", rotation=90, ha="right", va="center", fontsize=8)
    a.set(xlim=(0, 3.4), ylim=(-6, 1.4), xlabel="distance from centre (horizon radii)",
          ylabel="time (r_s / c, infalling-light clock)", title="The loop breaks before the crossing")
    b = ax[1]
    b.plot(ws, whole[:, 0], color=BLUE, lw=2, label="whole mind")
    b.plot(ws, whole[:, 1], color=ORANGE, lw=2, label="outer half alone")
    b.plot(ws, whole[:, 2], color=AQUA, lw=2, ls="--", label="inner half alone")
    b.invert_xaxis()
    b.set(xlabel="share of the inside-to-outside link still working", ylabel="toy Phi (bits)",
          title="Fading one link splits one mind into two")
    b.legend(fontsize=8, frameon=False)
    d = ax[2]
    x = np.arange(4)
    for j, (lab, col) in enumerate((("whole mind", BLUE), ("outer half", ORANGE), ("inner half", AQUA))):
        d.bar(x + (j - 1) * 0.27, [res[c][j] for c in cases], 0.25, color=col, label=lab)
    d.set_xticks(x, ["links both\nways", "only outside\nto inside\n(a horizon)", "only inside\nto outside", "both cut"],
                 fontsize=8)
    d.set(ylabel="toy Phi (bits)", title="Losing one direction counts as losing both", ylim=(0, 1.75))
    d.legend(fontsize=8, frameon=False, ncol=3, loc="upper center")
    for q in ax:
        q.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
