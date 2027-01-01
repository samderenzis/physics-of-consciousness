"""Level 4 - two answers to the crowd problem: matched rhythm, and a bond that cannot be shared out.
Status: [Proposed here] (coupled modes and entanglement monogamy are Established; both readings of telepathy are proposed here).

Matched rhythm. Section 13 draws tuning as a bell curve chosen by hand. Two
weakly linked oscillators give the curve for free: the share of a pattern
that moves from one to the other is

    T = g^2 / (g^2 + d^2),   averaging T/2 over a long session

with g the link strength and d the difference between the two rhythms, both
in Hz. Real alpha rhythms wander, so d is never zero: 0.9 Hz within a person
and 2.8 Hz between people (Haegens et al. 2014). The published 32 % then
fixes g, and with g fixed the model has to say what matched pairs score.

Exclusive bond. If the thing two minds share behaves like entanglement, it
obeys the monogamy law tau(A:B) + tau(A:C) <= tau(A:BC) (Coffman, Kundu &
Wootters 2000): a full bond with one leaves nothing for another. That solves
the crowd problem outright and predicts that adding senders makes it weaker.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

H0, H1 = 0.25, 0.32
WITHIN, BETWEEN = 0.9, 2.8          # Hz, SDs of alpha peak frequency (Haegens et al. 2014)
Z_A, Z_B = 2.807, 0.842             # two-sided alpha 0.005, power 0.8, as in toy 62.5


def n_per_arm(p1, p2):
    """Trials per arm to tell two hit rates apart (the formula of toy 62.5)."""
    pbar = (p1 + p2) / 2
    return ((Z_A * np.sqrt(2 * pbar * (1 - pbar)) + Z_B * np.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) / (p1 - p2)) ** 2


def share(g, sd):
    """Average share delivered when the rhythm difference is Gaussian with this SD (Hz)."""
    d = np.linspace(-8 * sd, 8 * sd, 8001)
    w = np.exp(-0.5 * (d / sd) ** 2)
    return float(np.sum(w * 0.5 * g ** 2 / (g ** 2 + d ** 2)) / np.sum(w))


def hit_rate(g, sd):
    """Four-choice hit rate if the delivered share is the chance of simply knowing."""
    return H0 + (1 - H0) * share(g, sd)


def solve_link(target, sd):
    """Link strength that gives this hit rate, by bisection."""
    lo, hi = 1e-6, 100.0
    for _ in range(80):
        mid = np.sqrt(lo * hi)
        lo, hi = (mid, hi) if hit_rate(mid, sd) < target else (lo, mid)
    return float(np.sqrt(lo * hi))


def check_transfer(g, d, steps=4000):
    """Average transfer from the two-mode equations themselves, to test the formula."""
    ham = 2 * np.pi * np.array([[d / 2, g / 2], [g / 2, -d / 2]])
    w, v = np.linalg.eigh(ham)
    t = np.linspace(0, 200 / np.hypot(g, d), steps)
    amp = (v[1] * v[0]) @ np.exp(-1j * np.outer(w, t))
    return float(np.mean(np.abs(amp) ** 2))


def concurrence2(rho):
    """Wootters' tangle of a two-qubit state."""
    yy = np.kron([[0, -1j], [1j, 0]], [[0, -1j], [1j, 0]])
    ev = np.sqrt(np.clip(np.sort(np.linalg.eigvals(rho @ yy @ rho.conj() @ yy).real)[::-1], 0, None))
    return max(0.0, ev[0] - ev[1] - ev[2] - ev[3]) ** 2


def monogamy_check(count, gen):
    """Largest value of [tau(AB)+tau(AC)] - tau(A:BC) over random three-party states."""
    worst = -np.inf
    for _ in range(count):
        psi = gen.standard_normal(8) + 1j * gen.standard_normal(8)
        psi = (psi / np.linalg.norm(psi)).reshape(2, 2, 2)
        ab = np.einsum("abc,xyc->abxy", psi, psi.conj()).reshape(4, 4)
        ac = np.einsum("abc,xby->acxy", psi, psi.conj()).reshape(4, 4)
        a = np.einsum("abc,xbc->ax", psi, psi.conj())
        worst = max(worst, concurrence2(ab) + concurrence2(ac) - 4 * np.linalg.det(a).real)
    return worst


def main(quick=False):
    print("A. matched rhythm")
    for g, d in ((1.0, 0.0), (1.0, 1.0), (0.5, 2.0)):
        exact, formula = check_transfer(g, d), 0.5 * g * g / (g * g + d * d)
        print(f"  link {g} Hz, difference {d} Hz: equations {exact:.3f}, formula {formula:.3f}")
        assert abs(exact - formula) < 0.01
    sd_random = np.sqrt(2 * (WITHIN ** 2 + BETWEEN ** 2))
    sd_matched = np.sqrt(2) * WITHIN
    g = solve_link(H1, sd_random)
    matched = hit_rate(g, sd_matched)
    print(f"  two strangers' rhythms differ by {sd_random:.2f} Hz (SD), a matched pair's by {sd_matched:.2f} Hz")
    print(f"  the published {H1:.0%} fixes the link at {g:.2f} Hz")
    bits = 2 + matched * np.log2(matched) + (1 - matched) * np.log2((1 - matched) / 3)
    print(f"  so the model must give matched pairs {matched:.1%}, which is {bits:.3f} bits a trial against 0.0178")
    n = n_per_arm(matched, H1)
    far = 6.0
    mism = H0 + (1 - H0) * np.mean([0.5 * g * g / (g * g + (far + sd_matched * z) ** 2)
                                    for z in np.linspace(-3, 3, 601)] * 1)
    print(f"  even a perfect match can't pass {hit_rate(1.0, 1e-4):.1%}, because the pattern swings back and forth"
          " and on average half of it is at the other end")
    print(f"  pairs chosen 6 Hz apart should drop to {mism:.1%}")
    print(f"  trials an arm: matched against random pairs {n:.0f}; matched against mismatched {n_per_arm(matched, mism):.0f}")
    print(f"  if instead rhythm does not matter, all three arms stay at {H1:.0%}")
    print(f"  the crowd: this link turns a stranger down by at most {1 / (g * g / (g * g + 36)):.0f} times, "
          "and the crowd problem needs 563, so rhythm alone cannot pick one person out")

    print("\nB. an exclusive bond")
    gen = rng(11)
    worst = monogamy_check(300 if quick else 4000, gen)
    print(f"  monogamy over random three-party states: the sum never beats the limit (closest {worst:+.4f})")
    assert worst < 1e-6
    ks = np.array([1, 2, 4, 8, 16])
    gain = H1 - H0
    bond = H0 + gain / np.sqrt(ks)
    adds = np.minimum(H0 + gain * np.sqrt(ks), 1.0)
    print("  senders looking at the same target:   " + "".join(f"{k:>8d}" for k in ks))
    print("  signals add up (a carrier):           " + "".join(f"{v:8.1%}" for v in adds))
    print("  a shared pool (no carrier, no bond):  " + "".join(f"{H1:8.1%}" for _ in ks))
    print("  an exclusive bond split between them: " + "".join(f"{v:8.1%}" for v in bond))
    print(f"  trials an arm to tell one sender from four: bond {n_per_arm(H1, bond[2]):.0f}, "
          f"adding signals {n_per_arm(adds[2], H1):.0f}")
    print(f"  one sender from sixteen: bond {n_per_arm(H1, bond[4]):.0f}, adding signals {n_per_arm(adds[4], H1):.0f}")

    fig, ax = plt.subplots(1, 2, figsize=(12, 4.6))
    d = np.linspace(0, 8, 200)
    curve = [H0 + (1 - H0) * np.mean(0.5 * g * g / (g * g + (x + sd_matched * np.linspace(-3, 3, 121)) ** 2)
                                     * np.exp(-0.5 * np.linspace(-3, 3, 121) ** 2))
             / np.mean(np.exp(-0.5 * np.linspace(-3, 3, 121) ** 2)) for x in d]
    ax[0].plot(d, 100 * np.array(curve), color="#1f5fa8", lw=2, label="matched-rhythm model")
    ax[0].axhline(100 * H1, color="#c2571a", ls="--", lw=1.2, label="rhythm does not matter")
    ax[0].axhline(100 * H0, color="0.6", lw=0.8)
    ax[0].text(0.1, 100 * H0 + 0.25, "luck", ha="left", fontsize=8, color="0.4")
    ax[0].set(xlabel="difference between the two people's alpha rhythms (Hz)", ylabel="hit rate (%)")
    ax[0].legend(fontsize=8)
    ax[0].set_title("Tuning, with the curve derived instead of drawn", fontsize=10)
    ax[1].plot(ks, 100 * adds, "^-", color="0.45", label="signals add up")
    ax[1].plot(ks, 100 * np.full(len(ks), H1), "s--", color="#c2571a", label="shared pool")
    ax[1].plot(ks, 100 * bond, "o-", color="#1f5fa8", label="exclusive bond")
    ax[1].axhline(100 * H0, color="0.6", lw=0.8)
    ax[1].text(16, 100 * H0 - 1.3, "luck", ha="right", fontsize=8, color="0.4")
    ax[1].set_xscale("log", base=2)
    ax[1].set_xticks(ks, [str(k) for k in ks])
    ax[1].set(xlabel="senders looking at the same target", ylabel="hit rate (%)", ylim=(22, 56))
    ax[1].legend(fontsize=8, loc="upper left")
    ax[1].set_title("Does a second sender help, or get in the way?", fontsize=10)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
