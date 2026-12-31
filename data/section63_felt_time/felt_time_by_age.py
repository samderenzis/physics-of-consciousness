"""Test B of fixed-before-data.md: does the age effect on felt speed grow in step with the span asked about?

Group means and spreads from Gagnon-Harvey and others (2021), Timing & Time Perception, table of
ratings by age group (1 slow to 7 fast, 894 people), read twice through a summarising reader.
Second table: Wittmann and others (2015), PMC4690970, table A4 (0 to 100 slider, 423 people).
"""
import numpy as np
n = np.array([146, 370, 233, 145]); A = np.array([15.42, 23.16, 40.11, 68.98])
SPAN = {"yesterday": 1/365, "week": 7/365, "month": 1/12, "year": 1, "3 years": 3, "5 years": 5, "10 years": 10}
M = {"yesterday": [4.78, 5.18, 5.39, 5.77], "week": [5.32, 5.88, 5.82, 6.19], "month": [5.47, 6.24, 6.08, 6.25],
     "year": [5.79, 6.11, 6.00, 6.15], "3 years": [5.29, 5.85, 5.87, 6.17], "5 years": [5.23, 5.81, 5.99, 6.31],
     "10 years": [4.03, 4.43, 5.39, 5.97]}
S = {"yesterday": [1.89, 1.72, 1.68, 1.70], "week": [1.79, 1.48, 1.59, 1.31], "month": [1.80, 1.27, 1.45, 1.32],
     "year": [1.50, 1.33, 1.53, 1.35], "3 years": [1.59, 1.44, 1.49, 1.35], "5 years": [1.53, 1.39, 1.44, 1.24],
     "10 years": [1.77, 1.93, 1.66, 1.44]}
W_n = np.array([248, 51, 47, 31, 29, 17]); W_A = np.array([24.0, 34.5, 44.5, 54.5, 64.5, 74.0])  # ages: middle of each band
W_M = {"week": [71.8, 70.0, 72.4, 74.9, 67.7, 67.9], "month": [73.4, 76.9, 71.5, 77.3, 66.6, 66.8],
       "year": [75.6, 79.0, 73.2, 78.0, 70.5, 71.5], "10 years": [60.3, 72.1, 72.1, 76.5, 72.7, 77.7]}
W_S = {"week": [20, 22, 20, 19, 19, 16], "month": [18, 19, 18, 17, 21, 21], "year": [19, 18, 14, 15, 21, 13], "10 years": [21, 21, 17, 16, 16, 12]}


def slope(x, y, w):
    d = x - (w * x).sum() / w.sum()
    return (w * d * y).sum() / (w * d * d).sum(), 1 / np.sqrt((w * d * d).sum())


def ratios(A, n, M, S, keep=slice(None)):
    b = {k: slope(-1 / A[keep], np.array(M[k])[keep], (n / np.array(S[k]) ** 2)[keep]) for k in M}
    t, e = b["10 years"]
    return {k: (v / t, np.hypot(s, v / t * e) / abs(t)) for k, (v, s) in b.items()}


if __name__ == "__main__":
    for name, r in (("Gagnon-Harvey 2021, all ages", ratios(A, n, M, S)), ("Gagnon-Harvey 2021, adults only", ratios(A, n, M, S, slice(1, None))),
                    ("Wittmann 2015 (seen before the rule was written)", ratios(W_A, W_n, W_M, W_S))):
        print(name)
        for k, (v, s) in r.items():
            print(f"  {k:10s} predicted {SPAN[k]/10:5.2f}   seen {v:5.2f} +- {s:.2f}")
