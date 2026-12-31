"""Level 2 - replace a quarter of it: what comes back, and what can a watcher read?
Status: [Proposed here]. It illustrates a point built into the models; it does not prove it.

A quarter of each body is swapped for new parts of the same kind. New star material obeys the
same laws as the old, so the map of which part answers which poke is unchanged. New brain-like
cells arrive with fresh random links, because nothing on file says what the old wiring was. The
second question is how much of the hidden activity a watcher can work out from 8 surface parts.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig  # noqa: E402
from _people_stars import N, WARM, make, patch_near, run  # noqa: E402


def answer_map(name, hurt, trials):
    """Row: a poke at one spot. Column: how strongly one part answers it."""
    def body():
        m = make(name)
        if hurt:
            if hasattr(m, "refill"):
                m.refill(patch_near(m, 5, N // 4))
        return m
    calm = run(body(), name, WARM + 80, trials, 2)[:, WARM:]
    rows = []
    for s in range(0, N, 2):
        hit = run(body(), name, WARM + 80, trials, 2, [(WARM, [s], 5 * calm.std())])[:, WARM:]
        rows.append(np.sqrt(((hit - calm) ** 2).mean((0, 1))))
    return np.array(rows)


def watcher(name, lag=12):
    """Share of the hidden parts' activity predicted, on fresh data, from 8 surface parts."""
    m = make(name)
    mid = m.p - m.p.mean(0)
    rim = np.argsort(-np.linalg.norm(mid, axis=1))[:16]
    seen = rim[np.argsort(np.arctan2(mid[rim, 1], mid[rim, 0]))][::2]
    hidden = np.setdiff1d(np.arange(N), seen)
    x = run(m, name, WARM + 1500, 2, 3)[:, WARM:]

    def past(y):
        return np.concatenate([y[lag - j:len(y) - j, seen] for j in range(lag)], 1)
    a, b, y, v = past(x[0]), past(x[1]), x[0][lag:, hidden], x[1][lag:, hidden]
    mu, sd, ym = a.mean(0), a.std(0) + 1e-9, y.mean(0)
    a, b = (a - mu) / sd, (b - mu) / sd
    guess = ym + b @ np.linalg.solve(a.T @ a + 10 * np.eye(a.shape[1]), a.T @ (y - ym))
    return max(0.0, 1 - ((v - guess) ** 2).sum() / ((v - v.mean(0)) ** 2).sum())


def main(quick=False):
    trials = 8 if quick else 24
    fig, ax = plt.subplots(2, 3, figsize=(11, 6.6))
    for row, (name, title) in zip(ax, (("person", "Person-like"), ("star", "Star-like"))):
        before, after = answer_map(name, False, trials), answer_map(name, True, trials)
        lost = 1 - max(0.0, np.corrcoef(before.ravel(), after.ravel())[0, 1])
        print(f"  {title}: share of the old map of answers lost after the swap {lost:.1f}")
        top = np.percentile(before, 98)
        for a, m, t in zip(row, (before, after, np.abs(after - before)), ("before", "a quarter replaced", "what changed")):
            a.imshow(m, aspect="auto", cmap="Blues", vmin=0, vmax=top)
            a.set_xticks([])
            a.set_yticks([])
            a.set_title(f"{title}, {t}", fontsize=10)
        if lost < 1e-9:
            row[2].text(0.5, 0.5, "nothing", transform=row[2].transAxes, ha="center", va="center", fontsize=12, color="0.4")
    ax[1, 1].set_xlabel("which part answers (across), to a poke at which spot (down)")
    seen = {n: watcher(n) for n in ("star", "storm")}
    print(f"  watching 8 surface parts recovers {100 * seen['star']:.0f} % of the star-like body's hidden activity and {100 * seen['storm']:.0f} % of the storm's")
    print("  for the person-like body it runs from almost none to almost all as the settings change, so nothing is concluded from it")
    fig.suptitle("[Proposed here] New star material follows the old laws; new brain cells do not know the old links", fontsize=11.5, x=0.01, ha="left")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
