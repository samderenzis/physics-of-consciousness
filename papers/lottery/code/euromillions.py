"""The EuroMillions part of plan.md, which the first run couldn't reach. Winners in all countries together.
    python3 euromillions.py BUILD FILE...   >  table      |   python3 euromillions.py RUN table.tsv
Way 1 and way 2 are the functions of the first analysis, unchanged (first_analysis.py)."""
import sys, csv
from datetime import datetime
RANK = {"s5": 1, "s4": 4, "s3": 6, "s2": 8, "s1": 11, "m4": 5, "m3": 9, "m2": 12, "z4": 7, "z3": 10, "z2": 13, "m5": 2, "z5": 3}   # s = both stars, m = one star, z = none
FIRST, LAST = "2016-09-27", "2026-12-30"
def day(s):
    for f in ("%d/%m/%Y", "%d/%m/%y", "%Y%m%d"):
        try: return datetime.strptime(s, f).date().isoformat()
        except ValueError: pass
    raise ValueError(s)
def build(files):
    seen, clash, bad = {}, 0, []
    for p in files:
        L = [l for l in open(p, "rb").read().decode("latin-1").lstrip("\xef\xbb\xbf").splitlines() if l.strip()]
        for r in csv.DictReader(L, delimiter=";"):
            d = day(r["date_de_tirage"].strip())
            if not FIRST <= d <= LAST: continue
            col = {i: next(k for k in r if k and k.startswith(f"nombre_de_gagnant_au_rang{i}_") and k.endswith("en_europe")) for i in range(1, 14)}
            w = {k: int(r[col[i]] or 0) for k, i in RANK.items()}
            row = ("-".join(str(x) for x in sorted(int(r[f"boule_{i}"]) for i in range(1, 6))), "-".join(str(x) for x in sorted(int(r[f"etoile_{i}"]) for i in (1, 2))), w)
            number = r["annee_numero_de_tirage"].strip()                   # the lottery's own number for the draw
            if number in seen and seen[number][1:] != row: clash += 1
            seen[number] = (d, *row)                                       # the later file in the list wins
    print("date\tballs\tstars\t" + "\t".join(RANK))
    for d, b, s, w in sorted(seen.values(), key=lambda t: t[0]):
        if min(w[k] for k in RANK if k not in ("s5", "m5", "z5", "s4")) <= 0 or not w["s4"] < w["s2"] < w["s1"] or not w["s3"] < w["s1"]: bad.append((d, w)); continue
        print(d, b, s, *[w[k] for k in RANK], sep="\t")
    print(len(seen) - len(bad), "kept;", len(bad), "left out:", bad, "; rows that differ between files:", clash, file=sys.stderr)
def run(path):
    import numpy as np
    from first_analysis import odds, load, col, way1, way2, show
    P = odds(50); R = load(path); a, b = col(R, "s4"), col(R, "s1")
    print(f"EuroMillions: {len(R)} draws, {R[0]['date']} to {R[-1]['date']}, about {b.sum()/P[1]*66/1e9:.2f} billion tickets, {a.sum():,.0f} with 4 balls and both stars, {(a == 0).sum()} draws with none")
    e, s, m, v = way1(a, b, P[4]/P[1], 4, (1,), P); show("Way 1, as written", e, s, m-1)
    e, s, m, J4 = way2(a, b, P[4]/P[1], 4, (1,), P); show("Way 2, totals    ", e, s, m-1); E4 = e
    for k in (3, 2):
        e, s, m, J = way2(col(R, f"s{k}"), b, P[k]/P[1], k, (1,), P); show(f"   {k} balls        ", e, s, m-1)
        if k == 2: d = J-J4; s = ((m-1)/m*((d-d.mean())**2).sum())**.5; print(f"   2 balls against 4: apart by {100*(e-E4):+.3f}, give or take {100*s:.3f}, z {(e-E4)/s:+.2f}")
if __name__ == "__main__":
    build(sys.argv[2:]) if sys.argv[1] == "BUILD" else run(sys.argv[2])
