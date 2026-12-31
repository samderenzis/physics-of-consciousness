"""Section 90's lottery test, run from the lotteries' own files. For readers who download them.

The French lottery's site doesn't allow its tables to be passed on, so none is kept in this repository.
From its own history pages, download and unzip into one folder:
  Loto          loto2017.csv, loto_201902.csv, loto_201911.csv
  EuroMillions  euromillions_4.csv, euromillions_201902.csv, euromillions_202002.csv  (optional)
Then, with nothing but Python 3:
  python data/section90_lottery/from_the_files.py FOLDER
It prints the numbers in record.tsv and totals.tsv beside this file. The errors come from leaving out ten
draws in a row at a time, as in plan.md. Change LAST to take in later draws.
"""
import csv
import math
import os
import sys
from datetime import datetime

LOTO = ("loto2017.csv", "loto_201902.csv", "loto_201911.csv")
EURO = ("euromillions_4.csv", "euromillions_201902.csv", "euromillions_202002.csv")
LAST = {"loto": "2026-12-30", "euro": "2025-10-28"}


def odds(n):
    """Chance of matching k of 5 balls out of n by luck, for k from 0 to 5."""
    return [math.comb(5, k) * math.comb(n - 5, 5 - k) / math.comb(n, 5) for k in range(6)]


def rows(path):
    with open(path, "rb") as f:
        text = f.read().decode("latin-1").lstrip("\xef\xbb\xbf")
    for r in csv.DictReader([line for line in text.splitlines() if line.strip()], delimiter=";"):
        s = (r.get("date_de_tirage") or "").strip()
        if s:
            form = "%Y%m%d" if "/" not in s else "%d/%m/%Y" if len(s) == 10 else "%d/%m/%y"
            yield datetime.strptime(s, form).date().isoformat(), r


def read_loto(folder):
    """One entry a draw: day, the five balls, tickets with the bonus by balls matched, all with five balls."""
    draws = {}
    for name in LOTO:
        for day, r in rows(os.path.join(folder, name)):
            if day <= LAST["loto"]:
                w = [int(r[f"nombre_de_gagnant_au_rang{i}"]) for i in range(1, 10)]
                draws[day] = (day, [int(r[f"boule_{i}"]) for i in range(1, 6)], {4: w[2], 3: w[4], 2: w[6], "small": w[8]}, w[0] + w[1])
    return [draws[d] for d in sorted(draws)]


def read_euro(folder):
    """The same for EuroMillions, winners in all countries together. A draw is known by the lottery's own number for it."""
    draws = {}
    for name in EURO:
        for day, r in rows(os.path.join(folder, name)):
            if day <= LAST["euro"]:
                w = {i: int(r[f"nombre_de_gagnant_au_rang{i}_Euro_Millions_en_europe"] or 0) for i in range(1, 14)}
                if w[11] > 0:
                    draws[r["annee_numero_de_tirage"].strip()] = (day, [int(r[f"boule_{i}"]) for i in range(1, 6)], {4: w[4], 3: w[6], 2: w[8], "small": w[11]}, w[1] + w[2] + w[3])
    return sorted(draws.values(), key=lambda d: d[0])


def lean(times_fair, k, p, low):
    """The lean a ball that lifts the k-ball prize this many times above fair odds, against the smallest prize."""
    share = sum(p[j] for j in low)
    a, b = -0.9, 3.0
    for _ in range(80):
        e = (a + b) / 2
        if (1 + e) ** k * share / sum(p[j] * (1 + e) ** j for j in low) < times_fair:
            a = e
        else:
            b = e
    return (a + b) / 2


def judge(draws, k, p, low):
    """(lean, error) both ways: draw by draw, then from the totals with ten draws in a row left out at a time."""
    fair = p[k] / sum(p[j] for j in low)
    top, small = [d[2][k] for d in draws], [d[2]["small"] for d in draws]
    one = [lean(a / b / fair, k, p, low) for a, b in zip(top, small) if a]
    m = sum(one) / len(one)
    first = m, math.sqrt(sum((x - m) ** 2 for x in one) / (len(one) - 1) / len(one))
    a, b, left = sum(top), sum(small), []
    for i in range(0, len(draws), 10):
        left.append(lean((a - sum(top[i:i + 10])) / (b - sum(small[i:i + 10])) / fair, k, p, low))
    n, m = len(left), sum(left) / len(left)
    return first, (lean(a / b / fair, k, p, low), math.sqrt((n - 1) / n * sum((x - m) ** 2 for x in left)))


def report(name, draws, n, low, bonus):
    p = odds(n)
    share = sum(p[j] for j in low)
    tickets = sum(d[2]["small"] for d in draws) / share * bonus
    print(f"{name}: {len(draws)} draws, {draws[0][0]} to {draws[-1][0]}, about {tickets / 1e9:.2f} billion tickets")
    print(f"  all five balls: {sum(d[3] for d in draws):,} tickets, {tickets * p[5]:,.0f} by luck")
    for k in (4, 3, 2):
        for way, (e, s) in zip(("draw by draw", "totals"), judge(draws, k, p, low)):
            print(f"  {k} balls, {way:12s}: lean {100 * e:+.3f} % a ball, give or take {100 * s:.3f}, at most {100 * (e + 1.655 * s):.2f}")
    return p


def main(folder):
    draws = read_loto(folder)
    report("French Loto", draws, 49, (0, 1), 10)
    print("  kind\tgroup\tdraws\tfour\tsmall     (as in totals.tsv)")
    groups = [("all", "all", draws)]
    groups += [("year", y, [d for d in draws if d[0][:4] == y]) for y in sorted({d[0][:4] for d in draws})]
    groups += [("balls_31_or_lower", c, [d for d in draws if sum(b <= 31 for b in d[1]) == c]) for c in range(6)]
    for kind, name, g in groups:
        print(f"  {kind}\t{name}\t{len(g)}\t{sum(d[2][4] for d in g)}\t{sum(d[2]['small'] for d in g)}")
    if all(os.path.exists(os.path.join(folder, f)) for f in EURO):
        report("EuroMillions", read_euro(folder), 50, (1,), 66)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
