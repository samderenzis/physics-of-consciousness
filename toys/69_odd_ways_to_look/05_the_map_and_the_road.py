"""Level 5 - Do the features hang together: a map, and one road or a bag of loose pieces?

Status: [Proposed here] Depth is taken out first: someone who says yes a lot links everything with everything.
What is left over is tested against worlds where depth is all there is. Then a question from island ecology:
do poor islands hold a subset of what rich ones hold? On one road, anyone with a rare feature also has all
the common ones, and the score is 1.00.
Data: 285 people, 16 questions; 66 people from a near-death archive, 11 of the same questions.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title
from _weird import AQUA, BLUE, INK, ORANGE, SOFT, blank, finish
from _odd import DATA, leftover, rasch_fit, rasch_world, survey

r = rng(9106)
g = rng(9108)
names, _, S = survey()
X = (S > 0).astype(float)
iu = np.triu_indices(16, 1)


def halves(X, n):
    v = []
    for _ in range(n):
        p = r.permutation(len(X))
        h = len(X) // 2
        v.append(np.corrcoef(leftover(X[p[:h]])[iu], leftover(X[p[h:]])[iu])[0, 1])
    return np.mean(v)


def layout(D, d, steps=300):
    J = np.eye(len(D)) - 1 / len(D)
    w, v = np.linalg.eigh(-.5 * J @ D ** 2 @ J)
    Y = v[:, ::-1][:, :d] * np.sqrt(np.maximum(w[::-1][:d], 1e-9))
    for _ in range(steps):
        E = np.sqrt(((Y[:, None] - Y[None]) ** 2).sum(-1)) + 1e-9
        B = -D / E
        np.fill_diagonal(B, 0)
        np.fill_diagonal(B, -B.sum(1))
        Y = B @ Y / len(D)
    return Y


def the_map(quick, ax):
    """What turns up together, in both halves of the people and in the archive."""
    n = 20 if quick else 100
    b, sd, _ = rasch_fit(X)
    real, luck = halves(X, 30), [halves(rasch_world(b, sd, 285, r).astype(float), 4) for _ in range(n)]
    print(f"the same map in both halves: {real:.2f}; worlds with depth only reach {np.quantile(luck, .95):.2f} at most in 95 of 100")
    rows = [l.rstrip("\n").split("\t") for l in open(os.path.join(DATA, "archive_asked.tsv"), encoding="utf-8")]
    A = np.array([[float(v) if v else np.nan for v in q] for q in rows[1:]])
    ix = [names.index(q) for q in rows[0]]
    ju = np.triu_indices(11, 1)
    CA, CS = leftover(A), leftover(X[:, ix])
    obs = np.corrcoef(CA[ju], CS[ju])[0, 1]
    mix = [np.corrcoef(CA[np.ix_(p, p)][ju], CS[ju])[0, 1] for p in (r.permutation(11) for _ in range(2000))]
    print(f"the map in {len(A)} archive people: {obs:.2f} alike, by shuffled names {np.mean(np.array(mix) >= obs):.3f}")
    C = leftover(X)
    near = np.abs(iu[0] - iu[1]) == 1
    print(f"dull cause: questions printed next to each other link {C[iu][near].mean():+.2f}, the rest {C[iu][~near].mean():+.2f}")
    fits = np.zeros((10 if quick else 40, 5))
    for q in fits:
        p = r.permutation(285)
        a, c = 1 - leftover(X[p[:142]]), 1 - leftover(X[p[142:]])
        for d in range(1, 6):
            Y = layout(a, d, 100)
            q[d - 1] = np.corrcoef(np.sqrt(((Y[:, None] - Y[None]) ** 2).sum(-1))[iu], c[iu])[0, 1]
    print("how well a map with 1 to 5 directions, drawn from one half, fits the other half:", fits.mean(0).round(2))
    show = dict(time="time changed", thoughts="fast thoughts", past="scenes of\nthe past", understanding="sudden\nunderstanding", peace="peace", joy="joy", oneness="oneness",
                light="light", senses="sharp senses", elsewhere="aware of\nelsewhere", future="the future", body="out of body", otherworld="another world", being="a being", dead="the dead", border="a border")
    Y = layout(1 - C, 2)
    group = {**{k: AQUA for k in ("time", "thoughts", "past", "senses", "elsewhere", "future", "body", "understanding")},
             **{k: ORANGE for k in ("peace", "joy", "oneness", "light")}, **{k: BLUE for k in ("otherworld", "being", "dead", "border")}}
    for i, j in zip(*iu):
        if C[i, j] > .12:
            ax.plot(*Y[[i, j]].T, color="#c9c9c9", lw=1 + 9 * (C[i, j] - .1), zorder=1)
    for (x, y), k in zip(Y, names):
        ax.scatter(x, y, s=110, color=group[k], zorder=3, edgecolor="white", linewidth=1.5)
        ax.annotate(show[k], (x, y), (0, 9), textcoords="offset points", ha="center", va="bottom", fontsize=12, zorder=4)
    blank(ax)
    ax.margins(.13)
    ax.text(.5, -.02, "Colours are the questionnaire's own parts. Green joins two of them.", transform=ax.transAxes, ha="center", va="top", color=SOFT, fontsize=12)
    ax.set_title("What turns up together, once depth is taken out", loc="left")


def road(X):
    X = X[:, np.argsort(-X.mean(0), kind="stable")]
    return 1 - (X != (np.arange(X.shape[1])[None] < X.sum(1)[:, None])).mean()


def one_road(quick, ax):
    """How well everyone fits on one road, against loose pieces."""
    rows = [l.rstrip("\n").split("\t") for l in open(os.path.join(DATA, "archive_asked.tsv"), encoding="utf-8")][1:]
    A = np.array([[int(v) for v in q] for q in rows if all(q)])
    sets = [("285 people, online survey", (S > 0).astype(int)), (f"{len(A)} people, near-death archive", A)]
    for y, (name, X) in zip((1, 0), sets):
        b, sd, _ = rasch_fit(X.astype(float))
        n = 60 if quick else 400
        bag = [road((g.random(X.shape) < X.mean(0)).astype(int)) for _ in range(n)]
        depth = [road(rasch_world(b, sd, len(X), g)) for _ in range(n)]
        print(f"{name}: {road(X):.3f}; loose pieces {np.quantile(bag, .025):.3f} to {np.quantile(bag, .975):.3f}; depth only {np.quantile(depth, .025):.3f} to {np.quantile(depth, .975):.3f}; pass mark 0.90")
        ax.hlines(y, *np.quantile(bag, [.025, .975]), color=ORANGE, lw=12, label="loose pieces" if y else None)
        ax.scatter(road(X), y, s=200, color=BLUE, zorder=3, edgecolor="white", linewidth=2, label="real people" if y else None)
        ax.text(.655, y + .2, name, fontsize=12)
    ax.axvline(1, color=INK, lw=2)
    ax.text(.995, 1.62, "a perfect\nroad", ha="right", va="top")
    ax.set_ylim(-.5, 1.7)
    ax.set_xlim(.65, 1.005)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xlabel("How well everyone fits on one road")
    ax.legend(loc="lower right", bbox_to_anchor=(.97, .0))
    ax.set_title("One road, or a loose bag?", loc="left")


def main(quick=False):
    print(toy_title(__file__))
    fig = plt.figure(figsize=(8.4, 12.6))
    grid = fig.add_gridspec(2, 1, height_ratios=[1.6, 1])
    the_map(quick, fig.add_subplot(grid[0]))
    one_road(quick, fig.add_subplot(grid[1]))
    finish(fig, __file__, "Beings, the dead, a border and another world turn up together. It is not one road, and not quite a loose bag.")


if __name__ == "__main__":
    main(quick=quick_flag())
