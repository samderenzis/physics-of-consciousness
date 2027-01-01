"""Scores and verdicts for the three tunnels of sections 94 and 95, on the sheets the older ones were scored on.

  python toys/_sides_scores.py

The scores that don't depend on a picture were fixed before any program existed (data/section94_fixed_rules.md). The first three
are read off the programs. The same hand built the models and scored them, so the totals lean and are not evidence.
"""
import importlib.util
import os

from _common import np
from _sides import FALL, fall_evenly, film
from _view import sky, verdict

HERE = os.path.dirname(os.path.abspath(__file__))


def load(folder, name):
    path = os.path.join(HERE, folder, name)
    spec = importlib.util.spec_from_file_location(name[:2] + folder[:2], path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# pull, sounds, time, review, no return, beyond (kind), the same (harsh), then peace, coming back, some have none
LATER = {"The light behind the static": ([1, 2, 1, 1, 0, 1], [0, 1, 0, 0, 0, 0], [1, 1, 2]),
         "The quiet between": ([1, 2, 1, 1, 1, 2], [0, 1, 0, 0, 0, 1], [1, 1, 2]),
         "Two halves of one silence": ([2, 1, 1, 0, 2, 2], [1, 0, 0, 0, 1, 1], [1, 1, 1])}
WITNESS = {"The light behind the static": [1, 0, 1, 1, 0, 0, 0], "The quiet between": [1, 0, 1, 1, 1, 0, 0], "Two halves of one silence": [0, 0, 1, 0, 1, 1, 0]}


def films():
    """Each tunnel at its fixed settings, and its dull version."""
    S, u = sky(), np.linspace(0, 1, 40)
    gap, half = load("95_both_sides_noisy", "01_the_quiet_between.py"), load("95_both_sides_noisy", "04_two_halves_of_one_silence.py")
    alone, x = film(fall_evenly(FALL), S), np.linspace(0.05, 0.95, 40)
    return {"The light behind the static": (verdict(alone, S), verdict(film(np.ones(40), S), S)),
            "The quiet between": (verdict(film(gap.quieter(u), S), S), verdict(alone, S)),
            "Two halves of one silence": (verdict(half.neck(x, S)[0], S), verdict(half.neck(x, S, linked=False)[0], S))}


def main():
    facts, play = load("40_new_tunnel_models", "01_new_scores.py"), load("76_tunnels_in_a_changed_state", "05_dice_and_scores.py").SCORES
    old = {**facts.OLD, **{n: s[0] for n, s in facts.NEW.items()}, **{n: s[:9] for n, s in play.items()}}
    print("tunnel | A shape | B grows | C dull version fails | D no contradiction | verdict | kind, harsh out of 18 | of 24")
    for n, (v, d) in films().items():
        a, b, c, w = v["tunnel"], v["grows"], not (d["tunnel"] and d["grows"]), min(WITNESS[n]) >= 0
        end = "didn't hold up" if not a or not w else "still standing" if b and c else "works, with a catch"
        if n.startswith("Two halves") and end == "still standing":
            end = "works, with a catch (the touching is an extra assumption, fixed beforehand)"
        first = [2 if a else 1, 1, 2 if b else 0]
        kind, harsh = sum(first) + sum(LATER[n][0]), sum(first) + sum(LATER[n][1])
        above, level = sum(sum(s) > kind for s in old.values()), sum(sum(s) == kind for s in old.values())
        print(f"  {n} | {a} | {b} | {c} | {w} | {end} | {kind}, {harsh} ({above} of {len(old)} older ones above, {level} level) | {kind + sum(LATER[n][2])}")
    print("  the best older ones: " + ", ".join(f"{n} {sum(s)}" for n, s in sorted(old.items(), key=lambda z: -sum(z[1]))[:5]))


if __name__ == "__main__":
    main()
