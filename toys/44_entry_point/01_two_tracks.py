"""Level 1 - two tracks: when experience and knowing yourself arrive.
Status: [Contested] (labels as in the README's label table).

The measured events of early development, put on one clock and sorted into two
tracks: signs that bear on experience at all, and signs that bear on knowing
that it is you. Ages before birth are gestational weeks (from the last period);
postovulatory ages have two weeks added, section 35's conversion.
Also: how long the early brain is silent for, taken from Vesoulis et al. 2015
(table 5), with a straight line through it; and where 247 attendees of two
consciousness meetings put each beginning (Passos-Ferreira & Chalmers 2026).
The two groupings of events are this study's own choice.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig  # noqa: E402

BLUE, ORANGE = "#257de0", "#f47230"
WK = 52.18 / 12                                     # weeks in a month
TERM = 40.0
POST = 2.0                                          # postovulatory to gestational weeks

# start, end (gestational weeks; after birth = 40 + age), short label, source
EXPERIENCE = [
    (22 + POST, 26 + POST, "wiring from the senses enters the outer brain", "Kostovic 2024; Rados 2006"),
    (30, 30, "its hubs are already linked to each other", "Ball 2014"),
    (34, 34, "brain activity stops falling silent", "Dereymaeker 2016"),
    (35, 37, "touch and pain get different responses", "Fabrizi 2011"),
    (35, 35, "notices a broken pattern in sounds", "Moser 2021"),
    (40, 40, "birth: arousal surge; main networks separate", "Lagercrantz 2025; Hu 2022"),
    (TERM + 3 * WK, TERM + 4 * WK, "waking response outgrows the sleeping one", "Rossi Sebastiano 2026"),
    (TERM + 5 * WK, TERM + 5 * WK, "adult-type late response to a seen face, three times slower", "Kouider 2013"),
]
SELF = [
    (40, 40, "tells own body from the rest", "Filippetti 2013; Rochat 2003"),
    (TERM + 2 * WK, TERM + 2 * WK, "places itself among things", "Rochat 2003"),
    (TERM + 18 * WK, TERM + 24 * WK, "knows itself in a mirror (varies with upbringing)", "Kartner 2012; Cebioglu 2021"),
    (TERM + 36 * WK, TERM + 48 * WK, "knows it is the same self over time", "Rochat 2003"),
    (TERM + 48 * WK, TERM + 60 * WK, "knows how others see it", "Rochat 2003"),
]
# Vesoulis et al. 2015, table 5: share of the recording spent silent (>5 s under 10 microvolts)
AGE = np.array([26.0, 28.0, 30.0, 32.5])            # group centres, read from <27, 27-29, 29-31, >31
SILENT = np.array([38.0, 35.0, 33.0, 24.0])         # per cent, mean
SD = np.array([14.0, 9.0, 12.0, 9.0])
N = np.array([8, 16, 21, 19])
LONGEST = np.array([31.0, 41.0, 24.0, 17.0])        # seconds, mean of the longest silence
WHEN = ["before 24 weeks", "24 weeks to birth", "at birth", "birth to 6 months", "after 6 months", "no view"]
CONS = np.array([32, 108, 24, 32, 16, 34])          # of 247, table 5
SELFC = np.array([10, 16, 6, 55, 120, 38])          # of 247, table 6


def age_text(w):
    return f"{w:.0f} weeks of pregnancy" if w < TERM else ("birth" if w == TERM else f"{(w - TERM) / WK:.0f} months old")


def main(quick=False):
    for name, rows in (("Track 1, signs that bear on experience", EXPERIENCE), ("Track 2, signs of knowing yourself", SELF)):
        print(name)
        for a, b, what, src in rows:
            print(f"  {age_text(a):24s} {what}  [{src}]")
    cluster = [r for r in EXPERIENCE if 34 <= r[0] <= 37]
    print(f"\n{len(cluster)} of the {len(EXPERIENCE)} experience signs fall between 34 and 37 weeks, ten weeks after the first wiring.")
    first_self = SELF[2][0]
    print(f"From the end of that run (37 weeks) to the mirror is {(first_self - 37) / WK:.0f} months: the two tracks are far apart.")

    print("\nHow silent the early brain is (18 infants, 64 recordings)")
    for a, s, sd, n, q in zip(AGE, SILENT, SD, N, LONGEST):
        print(f"  about {a:4.1f} weeks: silent {s:.0f} % of the time (sd {sd:.0f}, n {n}), longest silence {q:.0f} s")
    w = np.sqrt(N) / SD
    slope, icpt = np.polyfit(AGE, SILENT, 1, w=w)
    zero = -icpt / slope
    print(f"  a straight line through these falls {-slope:.1f} points a week and reaches zero at {zero:.0f} weeks.")
    print("  Measured separately: mostly unbroken from about 34 weeks, unbroken in every state by 44 to 46.")

    tot = 247
    print("\nWhere 247 attendees of two meetings put each beginning")
    for lab, c, s in zip(WHEN, CONS, SELFC):
        print(f"  {lab:20s} consciousness {c / tot:5.0%}   self-consciousness {s / tot:5.0%}")
    print(f"  by birth: consciousness {CONS[:3].sum() / tot:.0%}, self-consciousness {SELFC[:3].sum() / tot:.0%}")
    print("  The split between the two is where most of them already stand. A vote is not a measurement.")

    fig, ax = plt.subplots(2, 1, figsize=(12.6, 9.6), height_ratios=[1.75, 1])
    a = ax[0]

    def x(wk):                                      # linear before birth, compressed after it
        wk = np.asarray(wk, float)
        return np.where(wk <= TERM, wk, TERM + 9 * np.log1p(np.maximum(wk - TERM, 0) / 9))
    a.axvspan(x(34), x(37), color="0.93", lw=0)
    a.text(float(x(35.5)), len(EXPERIENCE) + len(SELF) + 0.75, "34 to 37 weeks:\nthree changes together", ha="center", va="bottom", fontsize=9, color="0.25")
    a.axvline(TERM, color="0.6", lw=1)
    y = len(EXPERIENCE) + len(SELF)
    for rows, col in ((EXPERIENCE, BLUE), (SELF, ORANGE)):
        for s, e, what, _ in rows:
            xs, xe = float(x(s)), float(x(e))
            a.plot([xs, xe], [y, y], color=col, lw=7, solid_capstyle="round")
            a.plot([xs], [y], "o", color=col, ms=9)
            left = xs > x(TERM + 12 * WK)
            a.text((xs - 0.6) if left else xe + 0.7, y, what, va="center", ha="right" if left else "left", fontsize=9.5, color="0.15",
                   bbox=dict(fc="white", ec="none", pad=1.2, alpha=0.85))
            y -= 1
    ticks = [24, 28, 32, 36, 40] + [TERM + m * WK for m in (3, 6, 12, 24, 48)]
    a.set_xticks([float(x(t)) for t in ticks], ["24 wk", "28", "32", "36", "birth", "3 mo", "6 mo", "1 yr", "2 yr", "4 yr"])
    a.set(yticks=[], xlim=(22.5, float(x(TERM + 64 * WK)) + 1), ylim=(0.2, len(EXPERIENCE) + len(SELF) + 2.1))
    a.set_title("Two tracks: signs of experience (blue) and of knowing yourself (orange)", loc="left", fontsize=12)
    b = ax[1]
    k = np.arange(len(WHEN))
    b.bar(k - 0.19, 100 * CONS / tot, 0.35, color=BLUE, label="consciousness begins")
    b.bar(k + 0.19, 100 * SELFC / tot, 0.35, color=ORANGE, label="self-consciousness begins")
    for i in k:
        b.text(i - 0.19, 100 * CONS[i] / tot + 1, f"{100 * CONS[i] / tot:.0f}", ha="center", fontsize=9, color="0.2")
        b.text(i + 0.19, 100 * SELFC[i] / tot + 1, f"{100 * SELFC[i] / tot:.0f}", ha="center", fontsize=9, color="0.2")
    b.set_xticks(k, WHEN)
    b.set(ylabel="per cent of 247 people", ylim=(0, 58))
    b.set_title("What attendees of two consciousness meetings think (2025)", loc="left", fontsize=12)
    b.legend(frameon=False, loc="upper left", bbox_to_anchor=(0.0, 1.0))
    for q in ax:
        q.spines[["top", "right", "left"]].set_visible(False)
    b.set_yticks([])
    b.set_ylabel("per cent")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
