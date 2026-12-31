"""Did every ball come up about equally often?   python3 fair_balls.py FOLDER_WITH_CSV EUROMILLIONS_TABLE   (needs SciPy)
The second file is the one that euromillions.py BUILD writes."""
import csv, sys
from collections import Counter
from scipy.stats import chi2
from recheck import load
def test(name, draws, n):
    c = Counter(b for d in draws for b in d); m = 5 * len(draws) / n
    x = sum((c[i] - m) ** 2 for i in range(1, n + 1)) / m * (n - 1) / (n - 5)      # five different balls a draw, not five free throws
    print(f"{name}: {len(draws)} draws, chi-square {x:.1f} on {n - 1}, p = {chi2.sf(x, n - 1):.2f}")
test("French Loto", [d["balls"] for d in load(sys.argv[1])], 49)
test("EuroMillions", [[int(b) for b in r["balls"].split("-")] for r in csv.DictReader(open(sys.argv[2]), delimiter="\t")], 50)
