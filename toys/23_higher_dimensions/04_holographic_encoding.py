"""Level 4 - upward by encoding: a lower-dimensional boundary that holds a higher bulk.
Status: [Contested] (labels as in the README's label table).

In AdS/CFT holography a system living on a lower-dimensional boundary is
exactly equivalent to a gravitating space one dimension higher. Nothing
travels between them: the bulk is an encoded way of describing the boundary.
Which boundary region "contains" a bulk point is set by the entanglement
wedge: on a time slice drawn as the Poincare disk, a boundary arc of
half-angle a holds every bulk point outside the geodesic it spans, and that
geodesic comes no closer to the centre than (1 - sin a) / cos a. So a point
at disk radius rho needs a centred arc of half-angle a = pi/2 - 2 arctan(rho),
a fraction 1/2 - (2/pi) arctan(rho) of the boundary; the centre needs half,
and no region smaller than half can hold it (Almheiri, Dong and Harlow 2015).

The "all or nothing" character of that encoding is the same as a threshold
secret-sharing code. The toy builds a Shamir (k, n) code over the prime field
GF(257): a bulk value is the constant term of a random polynomial of degree
k - 1 and the n boundary pieces are its values at n points. It checks that
any k pieces recover the value and, by counting polynomials, that k - 1
pieces leave every value equally likely (checked by brute force over GF(11)):
zero bits about the bulk.
"""
import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

P = 257


def boundary_fraction(rho):
    """Fraction of the boundary circle a centred arc needs to hold a point at disk radius rho."""
    return 0.5 - 2 / np.pi * np.arctan(np.asarray(rho, float))


def shares(secret, k, n, g):
    coeffs = [secret] + list(g.integers(0, P, size=k - 1))
    xs = np.arange(1, n + 1)
    ys = [sum(int(c) * pow(int(x), i, P) for i, c in enumerate(coeffs)) % P for x in xs]
    return list(zip(xs.tolist(), ys))


def recover(pts):
    """Lagrange interpolation at x = 0 over GF(P)."""
    s = 0
    for i, (xi, yi) in enumerate(pts):
        num, den = 1, 1
        for j, (xj, _) in enumerate(pts):
            if i != j:
                num = num * (-xj) % P
                den = den * (xi - xj) % P
        s = (s + yi * num * pow(den, P - 2, P)) % P
    return s


# The holographic route's falsifier said "all-or-nothing rather than graded" and gave
# no number, so here is the number. A threshold loss is a logistic in the fraction
# removed; a graded loss is a straight line. The two are hardest to separate at an
# intermediate sharpness, where the logistic most resembles the line, and that worst
# case is what a test has to be designed for.
SIGMA = 0.15               # spread of a neuropsychological score, as a fraction of range
F_CRIT = 0.6               # where the threshold model puts its edge
SHARPNESS = (200.0, 40.0, 15.0, 8.0, 6.0, 5.0, 4.8, 4.0, 3.0, 2.0)


def graded_loss(fraction):
    """Performance left after removing this fraction, if loss is graded."""
    return 1.0 - fraction


def threshold_loss(fraction, edge=F_CRIT, sharpness=40.0):
    """Performance left, if nothing is lost until an edge and then everything is."""
    return 1.0 / (1.0 + np.exp(sharpness * (fraction - edge)))


def widest_gap(sharpness, steps=999):
    """The largest vertical distance between the two shapes, and where it falls."""
    fractions = np.arange(1, steps + 1) / (steps + 1.0)
    gaps = np.abs(threshold_loss(fractions, F_CRIT, sharpness) - graded_loss(fractions))
    best = int(np.argmax(gaps))
    return float(gaps[best]), float(fractions[best])


def patients_for(gap, sigma=SIGMA, za=2.576, zb=0.842):
    """Patients needed to tell a gap of this size from nothing."""
    return max(2, int(np.ceil(((za + zb) * sigma / gap) ** 2)))


def shape_block():
    """What it would take to tell a threshold loss from a graded one."""
    print("(c) threshold against graded loss, which the falsifier never sized:")
    rows = []
    for sharpness in SHARPNESS:
        gap, where = widest_gap(sharpness)
        need = patients_for(gap)
        rows.append((sharpness, gap, where, need))
        print(f"    sharpness {sharpness:6.1f}: widest gap {gap:.3f} at a removed"
              f" fraction of {where:.2f}, {need:>3} patients")
    worst = min(rows, key=lambda r: r[1])
    print(f"    The worst case is a sharpness of {worst[0]:.1f}, where the logistic most")
    print(f"    resembles the line: the gap bottoms out at {worst[1]:.3f} and the test")
    print(f"    needs {worst[3]} patients measured to a spread of {SIGMA}.")
    print("    Both sharper and flatter thresholds are easier, so that is the design")
    print("    figure. It is a floor: the threshold shape fits two free parameters,")
    print("    its edge and its sharpness, which a real comparison would have to pay")
    print("    for. And the statistics were never the obstacle. Calibrated partial")
    print("    lesions are, which is why a century of lesion work has not settled it.")
    return worst


def main(quick=False):
    print("Poincare disk: share of the boundary needed to hold a bulk point")
    for rho in (0.0, 0.25, 0.5, 0.75, 0.9, 0.99):
        print(f"  radius {rho:4.2f}: {100 * boundary_fraction(rho):5.1f} % of the boundary (a centred arc)")
    g = rng(2304)
    k, n = 4, 7
    trials = 50 if quick else 300
    ok_k, ok_less = 0, 0
    for _ in range(trials):
        secret = int(g.integers(0, P))
        sh = shares(secret, k, n, g)
        sub = [sh[i] for i in g.choice(n, size=k, replace=False)]
        ok_k += recover(sub) == secret
        sub3 = [sh[i] for i in g.choice(n, size=k - 1, replace=False)]
        ok_less += recover(sub3) == secret
    print(f"\nShamir ({k},{n}) code over GF({P}): {ok_k}/{trials} recovered from {k} pieces; "
          f"{ok_less}/{trials} from {k - 1} (chance is {trials / P:.1f})")
    # brute-force check for a small field that k-1 shares really leave the secret uniform
    Ps, kk = 11, 3
    xs = (1, 2)
    counts = np.zeros((Ps, Ps, Ps), int)
    for s in range(Ps):
        for a in range(Ps):
            for b in range(Ps):
                y = tuple((s + a * x + b * x * x) % Ps for x in xs)
                counts[y[0], y[1], s] += 1
    flat = counts.reshape(-1, Ps)
    print(f"  brute force over GF(11), k=3: every possible pair of pieces fits each bulk value exactly "
          f"{flat.min()} to {flat.max()} time(s), so two pieces carry 0 bits about it")
    print("  combinations of 4 out of 7 pieces that hold the bulk value:", len(list(combinations(range(n), k))))

    fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
    rr = np.linspace(0, 0.999, 300)
    ax[0].plot(rr, 100 * boundary_fraction(rr))
    ax[0].axhline(50, color="k", lw=0.5, ls="--")
    ax[0].set(xlabel="bulk point's disk radius (0 = centre)", ylabel="% of boundary needed",
              title="Deeper means more boundary at once")
    th = np.linspace(0, 2 * np.pi, 400)
    ax[1].plot(np.cos(th), np.sin(th), "k", lw=0.8)
    for a in (0.3, 0.7, 1.2, 1.5):
        cx, r = 1 / np.cos(a), np.tan(a)
        phi = np.linspace(np.pi - (np.pi / 2 - a), np.pi + (np.pi / 2 - a), 200)
        ax[1].plot(cx + r * np.cos(phi), r * np.sin(phi), lw=1, label=f"arc half-angle {a:.1f}")
    ax[1].plot(0, 0, "ko", ms=3)
    ax[1].set(aspect="equal", xticks=[], yticks=[], title="Geodesics bounding what an arc holds")
    ax[1].legend(fontsize=6, loc="lower left")
    savefig(fig, __file__)
    print()
    worst = shape_block()
    print()
    print(f"[figure] telling a threshold loss from a graded one costs"
          f" {worst[3]} patients at its worst case,")
    print(f"         a sharpness of {worst[0]:.1f} where the gap is only"
          f" {worst[1]:.3f} of the score's range")


if __name__ == "__main__":
    main(quick=quick_flag())
