"""Level 2 - Coming apart: when the links under space fade round a small ball, the space there becomes a neck.
Status: [Proposed here] The borrowed physics is established or proposed by others; using it for a tunnel is this study's play.

Space is read off a real quantum ground state and nothing is drawn. The state is a
field on 40 shells round a point (Srednicki 1993). Two readings are taken from it:
  width of space at a shell   = how much is shared across that shell (area goes with entropy)
  length between two shells   = 1 + ln(shared before / shared now)   (Cao, Carroll and Michalakis 2017: length = -log of sharing)
Then the single link between shell n0 and the next is weakened by a factor g. Van Raamsdonk
(2010) argued that such regions pull apart and pinch off.
Dull versions: every link weakened alike, and ordinary shared chance instead of quantum links.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _view import say, sky, strip, throat_film, verdict  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

N = 40          # shells
BALL = 10       # the sliver is the inner ten


def chain(ell, g, n0, every):
    """The springs between shells for one angular pattern ell. Link n0 (or every link) is multiplied by g."""
    j = np.arange(1, N + 1.0)
    link = (j + 0.5) ** 2
    link[...] = link * g if every else np.where(j == n0, link * g, link)
    K = np.zeros((N, N))
    K[range(N), range(N)] = link / j ** 2 + ell * (ell + 1) / j ** 2
    K[range(1, N), range(1, N)] += link[:-1] / j[1:] ** 2
    off = -link[:-1] / (j[:-1] * j[1:])
    K[range(N - 1), range(1, N)] = off
    K[range(1, N), range(N - 1)] = off
    return K


def entropy(X, P):
    """Entropy of a set of shells from its position and momentum spreads."""
    nu = np.sqrt(np.maximum(np.linalg.eigvals(X @ P).real, 0.25 + 1e-15))
    return float(np.sum((nu + 0.5) * np.log(nu + 0.5) - (nu - 0.5) * np.log(nu - 0.5)))


def shared(g, n0=BALL, every=False, quantum=True, lmax=300):
    """How much is shared across each shell, and between each shell and the next, summed over all patterns."""
    across, nextto = np.zeros(N - 1), np.zeros(N - 1)
    ells = np.unique(np.r_[np.arange(0, 40), np.geomspace(40, lmax, 25).astype(int)])
    A, B = [], []
    for ell in ells:
        w, V = np.linalg.eigh(chain(ell, g, n0, every))
        if quantum:
            X, P = 0.5 * (V / np.sqrt(w)) @ V.T, 0.5 * (V * np.sqrt(w)) @ V.T
            a = [entropy(X[:n, :n], P[:n, :n]) if n <= N // 2 else entropy(X[n:, n:], P[n:, n:]) for n in range(1, N)]
            one = [entropy(X[i:i + 1, i:i + 1], P[i:i + 1, i:i + 1]) for i in range(N)]
            two = [entropy(X[i:i + 2, i:i + 2], P[i:i + 2, i:i + 2]) for i in range(N - 1)]
            b = [one[i] + one[i + 1] - two[i] for i in range(N - 1)]
        else:  # ordinary shared chance: the same springs, warm and not quantum
            X = (V / w) @ V.T
            ld = [np.linalg.slogdet(X[:n, :n])[1] for n in range(1, N)]
            lu = [np.linalg.slogdet(X[n:, n:])[1] for n in range(1, N)]
            a = 0.5 * (np.array(ld) + lu - np.linalg.slogdet(X)[1])
            r2 = np.array([X[i, i + 1] ** 2 / (X[i, i] * X[i + 1, i + 1]) for i in range(N - 1)])
            b = -0.5 * np.log(1 - r2)
        A.append((2 * ell + 1) * np.array(a))
        B.append((2 * ell + 1) * np.array(b))
    full = np.arange(0, lmax + 1)
    for n in range(N - 1):
        across[n] = np.interp(full, ells, np.array(A)[:, n]).sum()
        nextto[n] = np.interp(full, ells, np.array(B)[:, n]).sum()
    return across, nextto


def space(g, whole, **kw):
    """Length along, and radius of, the space that the state describes. whole: the same readings before any fading."""
    a, b = shared(g, **kw)
    a0, b0 = whole
    n = np.arange(1, N)
    keep_ = n <= 30                                  # the outermost shells feel the end of the box
    scale = np.mean(a0[4:25] / n[4:25] ** 2)
    radius = np.sqrt(a / scale)
    step = 1 + np.log(b0 / b)                        # length of each link, 1 when nothing has faded
    length = np.r_[0, np.cumsum(np.maximum(step, 0.0))][:-1] + 1
    # a shell surface sits in the middle of the link it cuts
    return (length + 0.5 * np.maximum(step, 0))[keep_], radius[keep_], step[keep_]


def main(quick=False):
    S = sky()
    lmax = 120 if quick else 300
    whole = shared(1.0, lmax=lmax)
    print(f"untouched space: shared amount / shell squared = {whole[0][9] / 100:.3f} at shell 10, "
          f"{whole[0][19] / 400:.3f} at shell 20 (constant means the width is right; Srednicki found 0.30)")
    fades = [1.0, 0.3, 0.1, 0.03, 0.01, 0.003]
    prof = {g: space(g, whole, lmax=lmax) for g in fades}
    print("fade g | radius at the neck | length of the faded link (whole space: 10.0 and 1.0)")
    for g in fades:
        ln, r, st = prof[g]
        print(f"  {g:5.3f} | {r[BALL - 1]:6.2f} | {st[BALL - 1]:5.2f}")

    def film_of(p):
        ln, r, _ = p
        return throat_film(ln, r, ln[4], ln[BALL] + 1, S)

    show = 0.01
    film, size = film_of(prof[show])
    v = verdict(film, S)
    print(say(f"one ring of links faded to {show}", v))
    print(say("nothing faded", verdict(film_of(prof[1.0])[0], S)))
    every = space(show, whole, every=True, lmax=lmax)
    print(say("dull: every link faded alike", verdict(film_of(every)[0], S)))
    wc = shared(1.0, quantum=False, lmax=lmax)
    plain = space(show, wc, quantum=False, lmax=lmax)
    print(say("dull: ordinary shared chance, one ring faded", verdict(film_of(plain)[0], S)))
    print(f"    neck radius {plain[1][BALL - 1]:.2f}, link length {plain[2][BALL - 1]:.2f} with ordinary chance")

    g_, tries = rng(501), 6 if quick else 30
    hits = grow = 0
    for _ in range(tries):
        n0, g = int(g_.integers(5, 20)), 10 ** g_.uniform(-4, 0)
        ln, r, _ = space(g, whole, n0=n0, lmax=120)
        q = verdict(throat_film(ln, r, ln[n0 // 2 - 1], ln[n0] + 1, S)[0], S)
        hits, grow = hits + q["tunnel"], grow + q["grows"]
    print(f"settings by dice (ball of 5 to 19 shells, fade 0.0001 to 1): {hits} of {tries} make a tunnel, {grow} grow")

    # the race: the neck shuts while the traveller walks
    G = np.geomspace(1, 1e-4, 13)
    necks = [space(g, whole, lmax=120) for g in G]
    print("the race: fading ten times weaker every T steps, traveller sets off when the fading starts, one shell a step")
    print("  T | neck radius when the traveller reaches it (a shell is 1)")
    for T in (3, 10, 30):
        pos = 5.0
        for t in range(400):
            i = min(len(G) - 1, int(round(3 * t / T)))
            ln, r, _ = necks[i]
            if pos >= ln[BALL - 1]:
                break
            pos += 1.0
        print(f"  {T:2d} | {r[BALL - 1]:.2f} after {t} steps")

    fig = plt.figure(figsize=(11, 10.5))
    gs = fig.add_gridspec(3, 4, height_ratios=[1.25, 1, 1])
    for c, g in enumerate((1.0, 0.1, 0.01, 0.003)):
        ax = fig.add_subplot(gs[0, c])
        ln, r, _ = prof[g]
        x = ln - ln[BALL - 1]
        ax.fill_betweenx(x, -r, r, color=BLUE, alpha=0.25, lw=0)
        ax.plot(r, x, color=BLUE)
        ax.plot(-r, x, color=BLUE)
        ax.set(xlim=(-16, 16), ylim=(-11, 14), title=f"links at {100 * g:g} %")
        ax.set_xticks([])
        if c:
            ax.set_yticks([])
        else:
            ax.set_ylabel("the sliver below, the whole above")
    picks = [0, 13, 21, 25]
    strip([fig.add_subplot(gs[1, c]) for c in range(4)], film, S, picks,
          ["setting off", "a third of the way", "halfway", "near the neck"])
    ax = fig.add_subplot(gs[2, :2])
    ax.plot(np.arange(len(size)), size, color=ORANGE)
    ax.set(xlabel="frame of the walk", ylabel="light radius (degrees)", title="The light waits, then rushes open")
    faint_grid(ax)
    ax = fig.add_subplot(gs[2, 2:])
    gg = [prof[g] for g in fades]
    ax.plot(fades, [p[1][BALL - 1] for p in gg], "o-", color=BLUE, label="width of the neck")
    ax.plot(fades, [p[2][BALL - 1] for p in gg], "s-", color=ORANGE, label="length of the neck")
    ax.set(xscale="log", xlabel="strength of the fading links", title="It thins and lengthens")
    ax.invert_xaxis()
    ax.legend()
    faint_grid(ax)
    ax.axhline(0, color=SOFT, lw=0.8)
    finish(fig, __file__, "Nobody drew this neck. It is how space reads when the links round a small ball fade.", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
