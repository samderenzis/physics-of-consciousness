"""Level 5 - If souls are reused, how long is the queue?
Status: [Speculative] arithmetic on an idea found in many traditions, not support for it.

Births and populations are the Population Reference Bureau's estimates (2022), which put about 117
billion people ever born. The far past in that table is mostly guesswork.

First case: a fixed number of souls, made at the start, just enough for the largest crowd the
United Nations expects (10.3 billion, in the 2080s). Everyone not alive is waiting. Second case:
nobody waits longer than the 16 months that is the middle value in collected cases of children
who say they remember a life (Haraldsson and others 2000, as reported by the Psi Encyclopedia). Then new souls have
to be made as the crowd grows.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

# year, people alive, births per 1,000 a year (Population Reference Bureau, 2022)
TABLE = [(-50000, 2.0e6, 80), (-8000, 5.0e6, 80), (1, 3.0e8, 80), (1200, 4.5e8, 60),
         (1650, 5.0e8, 60), (1750, 7.95e8, 50), (1850, 1.265e9, 40), (1900, 1.656e9, 40),
         (1950, 2.499e9, 34.5), (2000, 6.149e9, 22), (2022, 7.9635e9, 17), (2050, 9.752e9, 14)]
EVER_BORN = 117.02e9
PEAK = 10.3e9
GAP_YEARS = 16 / 12


def births_line(rows):
    """Births a year for every year from the table, growing smoothly between its rows, and their sum."""
    years = np.arange(rows[0][0], 2101)
    rate = np.exp(np.interp(years, [r[0] for r in rows], [np.log(r[1] * r[2] / 1000) for r in rows]))
    return years, rate, np.cumsum(rate)


def queue_wait(year, alive, lines):
    """Years until everyone ahead in the queue has been born, first come first served."""
    years, rate, total = lines
    start = np.searchsorted(years, year)
    ahead = PEAK - alive
    end = np.searchsorted(total, total[start] + ahead)
    if end >= len(years):
        return ahead / rate[-1]
    return float(years[end] - year)


def main(quick=False):
    rows = [r for r in TABLE if r[0] in (-50000, 1, 1850, 2022)] if quick else TABLE
    lines = births_line(TABLE)
    print(f"Fixed stock of {PEAK / 1e9:.1f} billion souls: {EVER_BORN / PEAK:.1f} lives each so far, on average\n")
    print("  year      alive (millions)   births a year (millions)   wait for the next life (years)")
    years, waits = [], []
    for year, alive, rate in rows:
        births = alive * rate / 1000
        wait = queue_wait(year, alive, lines)
        years.append(year)
        waits.append(wait)
        print(f"  {year:7d}   {alive / 1e6:12.0f}   {births / 1e6:18.1f}   {wait:22.0f}")

    now = next(r for r in TABLE if r[0] == 2022)
    stock_now = now[1] * (1 + now[2] / 1000 * GAP_YEARS)
    print(f"\nIf nobody waits longer than {GAP_YEARS * 12:.0f} months instead")
    print("  a life before    people alive today who could have had one, at most")
    share = {}
    for year, alive, rate in TABLE:
        if year in (1, 1200, 1750, 1850, 1900, 1950, 2000):
            share[year] = alive * (1 + rate / 1000 * GAP_YEARS) / stock_now
            print(f"  {year:8d}        {share[year]:8.0%}")

    fig, (a, b) = plt.subplots(2, 1, figsize=(7, 8.8))
    faint_grid(a)
    x = np.arange(len(years))
    a.plot(x, waits, "o-", color=ORANGE, ms=8)
    a.set_yscale("log")
    names = [f"{-y:,} BC" if y < 0 else str(y) for y in years]
    a.set_xticks(x, names, rotation=45, ha="right")
    a.set_yticks([10, 100, 1000, 10000], ["10", "100", "1,000", "10,000"])
    for i in (0, years.index(1), years.index(2022)):
        a.annotate(f"{waits[i]:,.0f} years", (x[i], waits[i]), (8, 6), textcoords="offset points")
    a.set_ylim(2, max(waits) * 4)
    a.set_title("Fixed number of souls: years to the next life")
    b.bar(range(len(share)), [100 * v for v in share.values()], color=BLUE, width=0.62)
    for i, v in enumerate(share.values()):
        b.text(i, 100 * v + 2, f"{v:.0%}", ha="center")
    b.set_xticks(range(len(share)), [str(y) for y in share])
    b.set_yticks([])
    b.spines["left"].set_visible(False)
    b.set_ylim(0, 92)
    b.set_title("Short waits: people today who could have lived before...")
    fig.text(0.02, 0.005, "Populations: Population Reference Bureau 2022. Early figures are guesses.",
             fontsize=10, color=SOFT)
    finish(fig, __file__, "Reused souls would once have waited thousands of years. The queue is now 18 years and shrinking")


if __name__ == "__main__":
    main(quick=quick_flag())
