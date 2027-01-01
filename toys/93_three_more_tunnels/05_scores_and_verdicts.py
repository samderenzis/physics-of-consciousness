"""Level 5 - Scores and verdicts: the three new tunnels on the sheets the others were scored on.
Status: [Proposed here] The same hand built the models and scored them, so the totals lean and are not evidence.

Nothing new is measured here. The scores that don't depend on a picture were written down before any of the
three was built (data/section93_fixed_rules.md), and the first three traits are read off the programs. Section 17's rule: 2 by
itself, 1 partly, the wrong way round or with extra assumptions, 0 absent. The older scores are section 17's,
section 40's and section 76's own, unchanged.
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _weird import BLUE, finish  # noqa: E402


def load(folder, name):
    path = os.path.join(os.path.dirname(HERE), folder, name)
    spec = importlib.util.spec_from_file_location(name[:2] + folder[:2], path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


#   sections 17's nine: shape, dark with a light, grows | pull, sounds, time, review, no return, beyond || peace, coming back, some have none
LATER = {"Moving by itself": ([2, 0, 0, 0, 0, 0], [2, 0, 0, 0, 0, 0], [0, 1, 2]),
         "A shiny pipe": ([0, 1, 0, 0, 0, 2], [0, 0, 0, 0, 0, 1], [0, 2, 1]),
         "A whirlpool": ([2, 2, 1, 0, 2, 2], [2, 1, 0, 0, 0, 1], [0, 1, 1])}
WITNESS = {"Moving by itself": [1, 0, 0, 1, 0, 0, 0], "A shiny pipe": [0, 0, 1, 0, 0, 0, 1], "A whirlpool": [1, 0, 0, 0, 1, 0, 1]}


def run_all():
    """Tests A, B and C, straight from the three programs at their fixed settings."""
    move, pipe, pool = (load("93_three_more_tunnels", n) for n in ("01_moving_by_itself.py", "02_shiny_pipe.py", "03_whirlpool.py"))
    view = move.sky()
    u = np.linspace(0, 1, 40)
    lean, flat = (abs(move.votes(c)) * move.FULL * move.LIFE for c in (move.CELLS, move.EVEN))
    ones = np.array([np.ones_like(view["theta"]) * view["ok"]] * 40)
    return {"Moving by itself": (move.verdict(move.film_of(lean * u, view), view), move.verdict(move.film_of(flat * u, view), view)),
            "A shiny pipe": (pipe.verdict(pipe.walk(view), view), pipe.verdict(pipe.walk(view, shine=False), view)),
            "A whirlpool": (pool.verdict(pool.straight(view)[0], view), pool.verdict(ones, view))}


def first_three(v, name):
    """Shape, light and growth from the picture. A light put in by hand at the far end scores 1, as in section 40."""
    shape = 2 if v["tunnel"] else 1
    light = 1 if name != "Moving by itself" else (2 if v["tunnel"] else 1)
    return [shape, light, 2 if v["grows"] else 0]


def main(quick=False):
    print(toy_title(__file__))
    got, facts = run_all(), load("40_new_tunnel_models", "01_new_scores.py")
    kind, harsh, end = {}, {}, {}
    print("model | tunnel | grows | dull version does both | contradicts a witness count | verdict")
    for n, (v, d) in got.items():
        bad = [facts.FACTS[j][0] for j, w in enumerate(WITNESS[n]) if w < 0]
        both = d["tunnel"] and d["grows"]
        end[n] = ("didn't hold up" if not v["tunnel"] or bad else "still standing" if v["grows"] and not both else "works, with a catch")
        print(f"  {n:18s} {str(v['tunnel']):5s} {str(v['grows']):5s} {str(both):5s} {', '.join(bad) or 'none'} | {end[n]}")
        a = first_three(v, n)
        kind[n], harsh[n] = a + LATER[n][0], a + LATER[n][1]
    old = dict(facts.OLD)
    old.update({n: s[0] for n, s in facts.NEW.items()})
    play = load("76_tunnels_in_a_changed_state", "05_dice_and_scores.py").SCORES
    old.update({n: s[:9] for n, s in play.items()})
    every = {**old, **kind}
    names = sorted(every, key=lambda n: -sum(every[n]))
    print(f"section 17's nine traits, out of 18, {len(old)} older ones and the three")
    for n in kind:
        above = sum(sum(s) > sum(kind[n]) for s in old.values())
        level = sum(sum(s) == sum(kind[n]) for s in old.values())
        print(f"  {n:18s} {sum(kind[n]):2d}, scored harshly {sum(harsh[n]):2d}: {above} older ones above it, {level} level with it")
    print("  the best: " + ", ".join(f"{n} {sum(every[n])}" for n in names[:6]))
    twelve = {n: sum(s) for n, s in play.items()}
    twelve.update({n: sum(kind[n]) + sum(LATER[n][2]) for n in kind})
    print("section 76's twelve traits, out of 24: " + ", ".join(f"{n.split(' ', 1)[1] if n[0] == '7' else n} {twelve[n]}" for n in sorted(twelve, key=lambda n: -twelve[n])[:8]))
    print("  and " + ", ".join(f"{n} {twelve[n]}" for n in kind))
    A, g, draws = np.array([every[n] for n in names]), rng(935), 2000 if quick else 20000
    where = np.zeros((draws, 3))
    for k in range(draws):
        t = np.clip(A + g.choice([-1, 0, 1], A.shape, p=[0.2, 0.6, 0.2]), 0, 2).sum(1)
        where[k] = [np.sum(t > t[names.index(n)]) + 1 for n in kind]
    print("place among all if every score may slip a point (middle nine tenths): "
          + ", ".join(f"{n} {np.percentile(where[:, i], 5):.0f} to {np.percentile(where[:, i], 95):.0f}" for i, n in enumerate(kind)))
    pair = max(((np.maximum(kind["Moving by itself"], s).sum(), n) for n, s in old.items() if n.startswith(("S8", "N1", "N2"))))
    alone = {n: sum(old[n]) for n in old if n.startswith(("S8", "N1", "N2"))}
    print("does the feeling of moving add anything to a tunnel made in the head? "
          + ", ".join(f"{n} {alone[n]} becomes {np.maximum(kind['Moving by itself'], old[n]).sum()}" for n in alone) + f" (best {pair[0]})")

    fig, ax = plt.subplots(figsize=(11, 14))
    ax.imshow(A, cmap="Oranges", vmin=0, vmax=3, aspect="auto")
    for r, n in enumerate(names):
        for c in range(9):
            ax.text(c, r, every[n][c], ha="center", va="center", color="#191919", fontsize=11)
        if n in kind:
            ax.add_patch(plt.Rectangle((-0.48, r - 0.47), 8.96, 0.94, fill=False, ec=BLUE, lw=3))
    ax.set_xticks(range(9), facts.TRAITS, rotation=40, ha="right")
    ax.set_yticks(range(len(names)), [f"{n}   {sum(every[n])}" for n in names], fontsize=12)
    for lab, n in zip(ax.get_yticklabels(), names):
        lab.set_fontweight("bold" if n in kind else "normal")
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0)
    finish(fig, __file__, "The three new ones (in blue) on section 17's nine traits, beside the older ones. Our own scores, so read them as a sketch", 62)


if __name__ == "__main__":
    main(quick=quick_flag())
