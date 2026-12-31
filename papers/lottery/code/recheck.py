"""The French Loto test worked out again from the lottery's own files, in separate code.

Plain Python only. Reads the operator's CSV files (loto2017.csv, loto_201902.csv, loto_201911.csv) directly.
Shares no code with the first analysis. Errors come from resampling whole draws, not from the jackknife.
    python3 recheck.py FOLDER_WITH_CSV
"""
import csv, math, random, sys
from datetime import datetime
C = math.comb
P = [C(5, k) * C(44, 5 - k) / C(49, 5) for k in range(6)]          # chance of matching k of 5 by luck
FILES = ("loto2017.csv", "loto_201902.csv", "loto_201911.csv")
LAST = "2026-12-30"                                                 # the paper stops here; change it to add later draws

def load(folder):
    draws = {}
    for name in FILES:
        text = open(f"{folder}/{name}", "rb").read().decode("latin-1").lstrip("\xef\xbb\xbf")
        for r in csv.DictReader(text.splitlines(), delimiter=";"):
            day = r["date_de_tirage"].strip()
            day = datetime.strptime(day, "%d/%m/%Y" if "/" in day else "%Y%m%d").date()
            if day.isoformat() > LAST: continue
            w = [int(r[f"nombre_de_gagnant_au_rang{i}"]) for i in range(1, 10)]
            assert day not in draws
            draws[day] = dict(day=day, balls=sorted(int(r[f"boule_{i}"]) for i in range(1, 6)), chance=int(r["numero_chance"]),
                              right={5: w[0], 4: w[2], 3: w[4], 2: w[6], "low": w[8]}, wrong={5: w[1], 4: w[3], 3: w[5], 2: w[7]})
    return [draws[d] for d in sorted(draws)]

def solve(f, target, lo=-0.5, hi=1.0):
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < target else (lo, mid)
    return (lo + hi) / 2

def lean_planned(num, low, k):      # (k balls + Chance) over (0 or 1 ball + Chance), summed over draws first
    r = num / low
    return solve(lambda e: P[k] * (1 + e) ** k / (P[0] + P[1] * (1 + e)), r)

def lean_all(num, tot, k):          # the same against every ticket with the right Chance number
    return solve(lambda e: P[k] * (1 + e) ** k / sum(P[j] * (1 + e) ** j for j in range(6)), num / tot)

def resample(columns, stat, reps=4000, seed=5):
    n = len(columns[0]); rnd = random.Random(seed); out = []
    for _ in range(reps):
        c = [0] * n
        for i in rnd.choices(range(n), k=n): c[i] += 1
        out.append(stat(*[sum(a * b for a, b in zip(c, col) if a) for col in columns]))
    out.sort(); m = sum(out) / reps
    return math.sqrt(sum((x - m) ** 2 for x in out) / (reps - 1)), out[int(0.95 * reps)]

if __name__ == "__main__":
    D = load(sys.argv[1]); reps = int(sys.argv[2]) if len(sys.argv) > 2 else 4000
    low = [d["right"]["low"] for d in D]; tot = [sum(d["right"].values()) for d in D]
    print(f"{len(D)} draws, {D[0]['day']} to {D[-1]['day']}")
    print(f"tickets with the right Chance number: {sum(tot):,}; times 10 = {sum(tot)/1e8:.3f} billion tickets")
    print(f"  the same worked back from the smallest prize alone: {sum(low)/(P[0]+P[1])/1e8:.3f} billion")
    for k in (4, 3, 2):
        num = [d["right"][k] for d in D]
        for name, den, f in (("planned", low, lean_planned), ("all tickets", tot, lean_all)):
            e = f(sum(num), sum(den), k); se, top = resample([num, den], lambda a, b: f(a, b, k), reps)
            print(f"  {k} balls, {name:11s}: {sum(num):>9,} tickets, times fair {sum(num)/sum(den)/(P[k]/(P[0]+P[1]) if den is low else P[k]):.4f}, lean {100*e:+.3f} % a ball, give or take {100*se:.3f}, 95 % ceiling {100*max(top, e+1.645*se):.3f}")
    five = [d["right"][5] + d["wrong"][5] for d in D]
    print(f"  all five balls: {sum(five):,} tickets, {sum(tot)*10*P[5]:,.0f} expected")
    for y in range(2017, 2027):
        S = [d for d in D if d["day"].year == y]; n = sum(d["right"][4] for d in S); t = sum(sum(d["right"].values()) for d in S)
        print(f"    {y}: {len(S):3d} draws, {t/1e8:.3f} billion tickets, 4 balls {n/t/P[4]:.3f} times fair")
