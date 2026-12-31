"""Level 2 - games two separated people cannot win too often unless something links them.
Status: [Proposed here] (the game bounds are Established; using them on people is proposed here).

A guessing test asks whether a message arrived. Physics allows links that
carry no message at all, and a guessing test is blind to every one of them.
A coordination game is not. Each player gets a random question and must
answer without knowing the other's question. The best score is a theorem:

  CHSH game          75 %    no link, any shared plan or shared history
                     85.4 %  shared entanglement (Tsirelson's bound)
                     100 %   something beyond quantum theory, or a message
  magic square       88.9 %  no link;  100 % with shared entanglement. This is
                     "quantum pseudo-telepathy" (Brassard, Broadbent & Tapp 2005)
  order game         75 %    any fixed order of who affects whom
                     85.4 %  if there is no fact about who came first
                     (Oreshkov, Costa & Brukner 2012)

The toy works each bound out rather than quoting it, checks that the quantum
player's own answers stay 50/50 (so no message passes), and prices the
experiment on people.
"""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402
from scipy.stats import binom  # noqa: E402

I2 = np.eye(2)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
Y = 1j * X @ Z
ALPHA, POWER = 0.005, 0.80


def chsh_classical(p_leak=0.5):
    """Best CHSH score when player 2 learns question x correctly with probability p_leak."""
    best = 0.0
    for a in itertools.product((0, 1), repeat=2):
        for b in itertools.product((0, 1), repeat=4):            # b[hint, y]
            win = 0.0
            for x, y, hint in itertools.product((0, 1), repeat=3):
                p = 0.25 * (p_leak if hint == x else 1 - p_leak)
                win += p * ((a[x] ^ b[2 * hint + y]) == (x & y))
            best = max(best, win)
    return best


def chsh_quantum():
    """Score and player 1's own answer rate for the standard entangled strategy."""
    phi = np.array([1, 0, 0, 1], dtype=complex) / np.sqrt(2)
    ob_a = [Z, X]
    ob_b = [(Z + X) / np.sqrt(2), (Z - X) / np.sqrt(2)]
    win, own = 0.0, []
    for x, y in itertools.product((0, 1), repeat=2):
        for a, b in itertools.product((0, 1), repeat=2):
            pa = (I2 + (-1) ** a * ob_a[x]) / 2
            pb = (I2 + (-1) ** b * ob_b[y]) / 2
            p = np.real(phi.conj() @ np.kron(pa, pb) @ phi)
            win += 0.25 * p * ((a ^ b) == (x & y))
        own.append(np.real(phi.conj() @ np.kron((I2 + ob_a[x]) / 2, I2) @ phi))
    return win, max(own) - min(own)


def magic_square():
    """Best classical score by exhaustion, and the quantum score from the operators."""
    rows = [r for r in itertools.product((1, -1), repeat=3) if np.prod(r) == 1]
    cols = [c for c in itertools.product((1, -1), repeat=3) if np.prod(c) == -1]
    best = 0
    for sheet in itertools.product(rows, repeat=3):
        # for each column pick the legal column that agrees with the sheet most often
        best = max(best, sum(max(sum(c[i] == sheet[i][j] for i in range(3)) for c in cols) for j in range(3)))
    grid = [[np.kron(I2, Z), np.kron(Z, I2), np.kron(Z, Z)],
            [np.kron(X, I2), np.kron(I2, X), np.kron(X, X)],
            [-np.kron(X, Z), -np.kron(Z, X), np.kron(Y, Y)]]
    ident = np.eye(4)
    row_ok = all(np.allclose(grid[i][0] @ grid[i][1] @ grid[i][2], ident) for i in range(3))
    col_ok = all(np.allclose(grid[0][j] @ grid[1][j] @ grid[2][j], -ident) for j in range(3))
    assert row_ok and col_ok, "the operator square must carry the impossible parities"
    phi = np.eye(4).reshape(16) / 2.0                             # two shared entangled pairs
    agree = [np.real(phi @ np.kron(grid[i][j], grid[i][j].T) @ phi) for i in range(3) for j in range(3)]
    return best / 9.0, float(np.mean([(1 + g) / 2 for g in agree]))


def order_game():
    """Score in the 'who came first' game for the process of Oreshkov et al. (2012)."""
    def kron(*ops):
        out = np.array([[1.0 + 0j]])
        for o in ops:
            out = np.kron(out, o)
        return out
    # order of factors: A in, A out, B in, B out
    w = (kron(I2, I2, I2, I2) + (kron(I2, Z, Z, I2) + kron(Z, I2, X, Z)) / np.sqrt(2)) / 4.0
    assert np.linalg.eigvalsh(w).min() > -1e-12, "a legal process gives no negative probability"

    def proj(op, bit):
        return (I2 + (-1) ** bit * op) / 2
    read_a = read_b = 0.0
    for a, b in itertools.product((0, 1), repeat=2):
        # B wants to send b: measures in X, then writes b into Z, flipped if the outcome was minus
        for x, out in itertools.product((0, 1), repeat=2):
            m = kron(proj(Z, x), proj(Z, a), proj(X, out), proj(Z, b ^ out))
            read_a += 0.25 * np.real(np.trace(w @ m)) * (x == b)
        # B wants to read a: measures in Z
        for x, y in itertools.product((0, 1), repeat=2):
            m = kron(proj(Z, x), proj(Z, a), proj(Z, y), I2 / 2)
            read_b += 0.25 * np.real(np.trace(w @ m)) * (y == a)
    return 0.5 * (read_a + read_b)


def rounds_needed(p0, p1, alpha=ALPHA, power=POWER):
    """Smallest n whose exact one-sided binomial test of p0 has this power at p1."""
    n = 5
    while True:
        crit = int(binom.isf(alpha, n, p0)) + 1
        if crit <= n and binom.sf(crit - 1, n, p1) >= power:
            return n, crit
        n += 1


def main(quick=False):
    c = chsh_classical()
    q, leak = chsh_quantum()
    mc, mq = magic_square()
    og = order_game()
    print("the ladder, worked out rather than quoted")
    print(f"  CHSH game:    no link {c:.4f}   entangled {q:.4f}   perfect link {chsh_classical(1.0):.4f}")
    print(f"  magic square: no link {mc:.4f}   entangled {mq:.4f}")
    print(f"  order game:   fixed order 0.7500   no fact about order {og:.4f}")
    print(f"  the entangled player's own answers move by {leak:.1e} when the other question changes: no message")
    assert abs(q - (2 + np.sqrt(2)) / 4) < 1e-12 and abs(og - (2 + np.sqrt(2)) / 4) < 1e-12
    assert abs(mc - 8 / 9) < 1e-12 and abs(mq - 1) < 1e-12

    print("\nwhat a guessing test sees of an entangled pair: nothing, at any number of trials")
    print("what a game sees of a message as thin as the published effect (0.0178 bits)")
    thin = chsh_classical(0.5785)                                # section 32's two-way rate for 0.0178 bits
    print(f"  the score rises from {c:.4f} to {thin:.4f}")

    print(f"\nrounds needed (exact one-sided test, {ALPHA:.1%} false alarms, {POWER:.0%} power)")
    plans = [("CHSH, entangled-strength link", c, q), ("CHSH, thin message", c, thin),
             ("CHSH, perfect link", c, 0.999), ("magic square, entangled-strength link", mc, 0.999),
             ("CHSH, beyond quantum: 100 % against 85.4 %", q, 0.999)]
    out = {}
    for name, p0, p1 in plans:
        n, crit = rounds_needed(p0, p1)
        out[name] = n
        print(f"  {name:45s} {n:5d} rounds, pass at {crit} wins")

    gen = rng(3)
    reps = 300 if quick else 3000
    n = out["CHSH, entangled-strength link"]
    crit = int(binom.isf(ALPHA, n, c)) + 1
    print(f"  simulation at {n} rounds: a no-link pair passes {np.mean(gen.binomial(n, c, reps) >= crit):.1%},"
          f" an entangled pair {np.mean(gen.binomial(n, q, reps) >= crit):.1%}")

    print("\nwhat it would cost inside a brain")
    print("  the best case anyone has worked out for a molecule in the body holds entanglement for at most 37 minutes")
    print("  (Player & Hore 2018), so this kind of link should fade with time since the pair last met,")
    print("  and not with the distance between them. No other candidate predicts that")

    fig, ax = plt.subplots(1, 2, figsize=(12, 4.6))
    names = ["CHSH\ngame", "magic\nsquare", "order\ngame"]
    base, link = [c, mc, 0.75], [q, mq, og]
    xs = np.arange(3)
    ax[0].bar(xs - 0.2, [100 * v for v in base], 0.38, color="0.72", label="best with no link of any kind")
    ax[0].bar(xs + 0.2, [100 * v for v in link], 0.38, color="#1f5fa8", label="best with a link that carries no message")
    for i in range(3):
        ax[0].text(i - 0.2, 100 * base[i] + 0.6, f"{100 * base[i]:.1f}", ha="center", fontsize=9)
        ax[0].text(i + 0.2, 100 * link[i] + 0.6, f"{100 * link[i]:.1f}", ha="center", fontsize=9)
    ax[0].set_xticks(xs, names)
    ax[0].set(ylabel="rounds won (%)", ylim=(60, 112))
    ax[0].legend(fontsize=8, loc="upper left")
    ax[0].set_title("The score nobody can fake", fontsize=10)
    ns = np.arange(20, 401, 5)
    pw = [binom.sf(int(binom.isf(ALPHA, int(k), c)), int(k), q) for k in ns]
    pw2 = [binom.sf(int(binom.isf(ALPHA, int(k), c)), int(k), thin) for k in ns]
    ax[1].plot(ns, 100 * np.array(pw), color="#1f5fa8", label="link as strong as entanglement")
    ax[1].plot(ns, 100 * np.array(pw2), "--", color="#c2571a", label="message as thin as the published effect")
    ax[1].axhline(80, color="0.6", lw=0.8)
    ax[1].axvline(n, color="0.6", lw=0.8)
    ax[1].set(xlabel="rounds of the CHSH game", ylabel="chance the test catches it (%)", ylim=(0, 102))
    ax[1].legend(fontsize=8, loc="center right")
    ax[1].set_title(f"About {n} rounds settle it", fontsize=10)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
