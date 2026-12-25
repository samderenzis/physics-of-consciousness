"""Rater agreement for the section 17 trait scores (Cohen's kappa).

The 81 scores of section 17 (nine traits against nine structures, scored
0, 1 or 2) are this study's own judgements. They are to be rescored blind
by two raters, each working alone on a copy of the sheet

    data/section17_rescoring_rater_a.csv
    data/section17_rescoring_rater_b.csv

(columns: structure, trait, score; the raters see neither the study's scores
nor each other's). The scoring rules are in section 17 of README.md ("Blind rescoring").

Once both sheets are filled, run from the repository root:

    python tools/kappa.py

It prints, for rater A against rater B and for each rater against the
study's original scores (from toy 17.1):
  * raw agreement,
  * unweighted Cohen's kappa,
  * linearly weighted kappa (scores are ordered, so a 0-versus-2 disagreement
    counts twice a 0-versus-1),
and lists the cells where the raters disagree. It exits with 1 while any
score is missing. `python tools/kappa.py --selftest` checks the formulas
against a worked example.
"""
import csv
import importlib.util
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHEETS = {r: os.path.join(ROOT, "data", f"section17_rescoring_rater_{r}.csv") for r in "ab"}
CATS = (0, 1, 2)


def cohen_kappa(x, y, cats=CATS, weights=None):
    """Cohen's kappa for two raters. weights=None (unweighted) or 'linear'."""
    k = len(cats)
    idx = {c: i for i, c in enumerate(cats)}
    obs = [[0.0] * k for _ in range(k)]
    for a, b in zip(x, y):
        obs[idx[a]][idx[b]] += 1
    n = float(len(x))
    rows = [sum(r) for r in obs]
    cols = [sum(obs[i][j] for i in range(k)) for j in range(k)]
    if weights == "linear":
        w = [[abs(i - j) / (k - 1) for j in range(k)] for i in range(k)]
    else:
        w = [[0.0 if i == j else 1.0 for j in range(k)] for i in range(k)]
    do = sum(w[i][j] * obs[i][j] for i in range(k) for j in range(k)) / n
    de = sum(w[i][j] * rows[i] * cols[j] for i in range(k) for j in range(k)) / n**2
    return float("nan") if de == 0 else 1 - do / de


def original_scores():
    path = os.path.join(ROOT, "toys", "17_tunnel_physics_comparison", "01_trait_matrix.py")
    sys.path.insert(0, os.path.join(ROOT, "toys"))
    spec = importlib.util.spec_from_file_location("trait_matrix", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return {(s, t): v for s, row in mod.STRUCT.items() for t, v in zip(mod.TRAITS, row)}, mod


def write_templates():
    """(Re)write the two blank sheets from the structures and traits of toy 17.1."""
    _, mod = original_scores()
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    for path in SHEETS.values():
        with open(path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["structure", "trait", "score"])
            for s in mod.STRUCT:
                for t in mod.TRAITS:
                    w.writerow([s, t, ""])
    print("wrote blank sheets: " + ", ".join(os.path.relpath(p, ROOT) for p in SHEETS.values()))


def read_sheet(path):
    with open(path, newline="") as f:
        return {(r["structure"], r["trait"]): r["score"].strip() for r in csv.DictReader(f)}


def report(name, x, y):
    agree = sum(a == b for a, b in zip(x, y)) / len(x)
    print(f"  {name:34s} agreement {agree:5.1%}   kappa {cohen_kappa(x, y):5.2f}   "
          f"weighted kappa {cohen_kappa(x, y, weights='linear'):5.2f}")


def selftest():
    # 2 x 2 example: 20 yes/yes, 5 yes/no, 10 no/yes, 15 no/no -> po 0.70, pe 0.50, kappa 0.40
    x = [1] * 25 + [0] * 25
    y = [1] * 20 + [0] * 5 + [1] * 10 + [0] * 15
    k = cohen_kappa(x, y, cats=(0, 1))
    assert abs(k - 0.4) < 1e-12, k
    assert abs(cohen_kappa([0, 1, 2] * 5, [0, 1, 2] * 5, weights="linear") - 1) < 1e-12
    print(f"selftest passed (kappa = {k:.2f} for the worked example)")
    return 0


def main(argv):
    if "--selftest" in argv:
        return selftest()
    if "--write-templates" in argv:
        write_templates()
        return 0
    orig, _ = original_scores()
    sheets = {r: read_sheet(p) for r, p in SHEETS.items()}
    keys = list(orig)
    missing = {r: sum(1 for c in keys if sheets[r].get(c, "") == "") for r in sheets}
    if any(missing.values()):
        print("blind rescoring not complete: "
              + ", ".join(f"rater {r.upper()} has {m} of {len(keys)} scores missing" for r, m in missing.items()))
        print("no agreement statistics are reported until both sheets are full")
        return 1
    bad = [(r, c, v) for r, s in sheets.items() for c, v in s.items() if v not in {"0", "1", "2"}]
    if bad:
        print("scores must be 0, 1 or 2; first problem: rater {} {} = {!r}".format(*bad[0]))
        return 1
    a = [int(sheets["a"][c]) for c in keys]
    b = [int(sheets["b"][c]) for c in keys]
    o = [orig[c] for c in keys]
    print(f"agreement on {len(keys)} cells (scores 0, 1, 2):")
    report("rater A vs rater B", a, b)
    report("rater A vs original scores", a, o)
    report("rater B vs original scores", b, o)
    dis = [(c, x, y) for c, x, y in zip(keys, a, b) if x != y]
    print(f"cells where A and B disagree ({len(dis)}):")
    for (s, t), x, y in dis:
        print(f"  {s:28s} {t:24s} A={x} B={y}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
