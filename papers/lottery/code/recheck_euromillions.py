"""EuroMillions worked out again: plain Python, straight from the operator's files, errors by resampling draws.
    python3 recheck_euromillions.py FOLDER_WITH_CSV"""
import csv, math, random, sys
from datetime import datetime
C = math.comb
P = [C(5, k) * C(45, 5-k) / C(50, 5) for k in range(6)]
RANKS = {(5,2):1,(5,1):2,(5,0):3,(4,2):4,(4,1):5,(3,2):6,(4,0):7,(2,2):8,(3,1):9,(3,0):10,(1,2):11,(2,1):12,(2,0):13}
LAST = "2025-10-28"                                                 # the paper stops here; change it to add later draws
D = {}
for name in ("euromillions_4.csv", "euromillions_201902.csv", "euromillions_202002.csv"):
    p = f"{sys.argv[1]}/{name}"
    for r in csv.DictReader(open(p, "rb").read().decode("latin-1").lstrip("\xef\xbb\xbf").splitlines(), delimiter=";"):
        if not (r.get("date_de_tirage") or "").strip(): continue
        s = r["date_de_tirage"].strip(); d = datetime.strptime(s, "%d/%m/%Y" if len(s) == 10 else "%d/%m/%y" if "/" in s else "%Y%m%d").date()
        if d.isoformat() > LAST: continue
        w = {m: int(r[f"nombre_de_gagnant_au_rang{i}_Euro_Millions_en_europe"]) for m, i in RANKS.items()}
        if w[(1,2)] > 0: D[d] = (w, sorted(int(r[f"boule_{i}"]) for i in range(1, 6)))
days = sorted(D); W = [D[d][0] for d in days]; n = len(W)
tot = {m: sum(w[m] for w in W) for m in RANKS}; N = tot[(1,2)] / P[1] * 66
print(f"{n} draws, {days[0]} to {days[-1]}; {N/1e9:.2f} billion tickets worked back from 1 ball and both stars, {tot[(2,0)]/P[2]*66/45.0/1e9:.2f} from 2 balls and no star")
f = lambda a, b, k: (a / b / (P[k] / P[1])) ** (1 / (k-1)) - 1
rnd = random.Random(8)
for k in (5, 4, 3, 2):
    a, b = [w[(k,2)] for w in W], [w[(1,2)] for w in W]; e = f(sum(a), sum(b), k); S = []
    for _ in range(1000):
        i = rnd.choices(range(n), k=n); S.append(f(sum(a[j] for j in i), sum(b[j] for j in i), k))
    m = sum(S)/1000; se = math.sqrt(sum((x-m)**2 for x in S)/999)
    print(f"  {k} balls and both stars: {sum(a):,} tickets, {N*P[k]/66:,.0f} by luck, lean {100*e:+.3f} give or take {100*se:.3f}, ceiling {100*(e+1.645*se):.3f}")
five = sum(tot[(5,s)] for s in (0,1,2)); print(f"  all five balls, any stars: {five:,}, {N*P[5]:,.0f} by luck")
for st, q in ((1, C(2,1)*C(10,1)/66), (0, C(10,2)/66)):
    print(f"  {st} star: " + ", ".join(f"{k} balls {tot[(k,st)]/(N*P[k]*q):.4f} times luck" for k in (5, 4, 3, 2) if (k,st) in tot))
print("  stars, 2 balls: both right", round(tot[(2,2)]/(tot[(2,0)]+tot[(2,1)]+tot[(2,2)])*66, 4), "times luck")
