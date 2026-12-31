"""The two pictures.   python3 figures.py FOLDER_WITH_CSV OUT_FOLDER"""
import sys, os
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from recheck import load, P
BLUE, ORANGE, INK, GREY, LINE = "#257de0", "#f47230", "#191919", "#666666", "#dddddd"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "text.color": INK, "axes.labelcolor": GREY, "xtick.color": GREY, "ytick.color": INK, "axes.edgecolor": LINE, "svg.fonttype": "none"})
D = load(sys.argv[1]); out = sys.argv[2]
def bare(ax):
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.tick_params(length=0)
# 1: birthdays
fig, ax = plt.subplots(figsize=(7, 2.4)); fair = P[4] / (P[0] + P[1])
for c in range(6):
    S = [d for d in D if sum(b <= 31 for b in d["balls"]) == c]; r = sum(d["right"][4] for d in S) / sum(d["right"]["low"] for d in S) / fair
    ax.bar(c, r, width=.66, color=BLUE); ax.text(c, r - .05, f"{r:.2f}", ha="center", va="top", color="white", fontweight="bold"); ax.text(c, .06, f"{len(S)} draws", ha="center", color="white", fontsize=8)
ax.axhline(1, color=INK, lw=1, ls=(0, (4, 3))); ax.text(-.33, 1.05, "luck", ha="right", fontsize=9)
ax.set(xlabel="how many of the five balls drawn were 31 or lower", ylim=(0, 2.15), xlim=(-.75, 5.45), yticks=[]); bare(ax)
fig.tight_layout(); fig.savefig(f"{out}/fig1_birthdays.png", dpi=250); plt.close()
# 2: the result, figures from table 1 of the paper (first_analysis.py and euromillions.py)
rows = [("French Loto, 4 balls", .211, .311, 1), ("3 balls", .055, .261, 0), ("2 balls", .022, .240, 0), None, ("EuroMillions, 4 balls", -.247, .378, 1), ("3 balls", -.300, .314, 0), ("2 balls", -.134, .290, 0)]
fig, ax = plt.subplots(figsize=(7, 2.9)); y = 0; ticks = []
for r in rows:
    if r is None: y -= .6; continue
    n, e, s, main = r
    ax.plot([e - 1.655*s, e + 1.655*s], [y, y], color=BLUE, lw=3 if main else 1.6, solid_capstyle="round", alpha=1 if main else .75)
    ax.plot(e, y, "o", ms=9 if main else 6, color=BLUE, mec="white", mew=1.5); ticks.append((y, n)); y -= 1
ax.axvline(0, color=INK, lw=1); ax.axvline(1, color=ORANGE, lw=2)
ax.text(0, .75, "luck", ha="center", fontsize=9); ax.text(1, .75, "the mark set beforehand: 1 %", ha="center", fontsize=9)
ax.set_yticks([t[0] for t in ticks], [t[1] for t in ticks]); ax.set(xlim=(-1.1, 1.45), ylim=(y+.4, .6), xlabel="lean toward the numbers still to be drawn, % a ball"); bare(ax)
fig.tight_layout(); fig.savefig(f"{out}/fig2_result.png", dpi=250)
