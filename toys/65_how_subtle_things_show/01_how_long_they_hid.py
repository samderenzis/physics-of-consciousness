"""Level 1 - how long each sign hid, and what it was blamed on first.
Status: [Established] for the dates and sizes, each from a source; [Proposed here] for the
comparison between the signs that were real and the ones that dissolved.

Thirty cases where something hidden gave itself away, or seemed to. For each: the year the
sign was first on the table, the year its cause was settled, whether the cause turned out to
be a new layer of the world or something ordinary, and what people blamed first. Every date
was checked at a source on 31 December 2026 except the seven named in sources.md; "not
recorded here" means no first explanation was confirmed, and those cases count as not blamed
on anything ordinary, which makes the share below a floor.

The point of the toy is the gap. If a fundamental layer under consciousness announces itself
the way earlier layers did, the history says how long such an announcement usually goes
unread, and how often the first reading is wrong.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from _common import np, plt, savefig, quick_flag, toy_title  # noqa: E402

# name, first year the sign was on the table, year the cause was settled (None = still open),
# verdict, what it was first blamed on
CASES = [
    ("Brownian twitch", 1827, 1908, "new layer", "the grains being alive"),
    ("Mercury's 43 arcsec", 1859, 1915, "new layer", "an unseen planet"),
    ("Uranus off course", 1821, 1846, "new layer", "nothing: a planet was predicted"),
    ("Solar neutrino deficit", 1968, 2002, "new layer", "the model of the Sun"),
    ("Microwave sky hiss", 1964, 1965, "new layer", "noise in the receiver"),
    ("Ice keeps entropy at 0 K", 1936, 1936, "new layer", "nothing: predicted first"),
    ("Hall steps exactly flat", 1980, 1982, "new layer", "nothing: seen at once"),
    ("2S and 2P not level", 1947, 1947, "new layer", "nothing: explained at once"),
    ("Charge comes in thirds", 1982, 1997, "new layer", "nothing: predicted first"),
    ("Protons have lumps inside", 1968, 1974, "new layer", "a mathematical trick"),
    ("Glowing bodies' colour", 1860, 1900, "new layer", "the shape of the oscillators"),
    ("Diamond holds less heat", 1876, 1907, "new layer", "not recorded here"),
    ("Helium line in the Sun", 1868, 1895, "new layer", "an error of the prism"),
    ("Metal noise hisses", 1927, 1928, "new layer", "not recorded here"),
    ("Magnets click as they turn", 1919, 1919, "new layer", "nothing: predicted first"),
    ("Galaxies spin too fast", 1933, None, "still open", "missing faint stars"),
    ("The sky's expansion speeds up", 1998, None, "still open", "dust in the way"),
    ("Superconductors", 1911, 1957, "new layer", "short circuits in the sample"),
    ("Helium flows without friction", 1938, 1941, "new layer", "a leak in the vessel"),
    ("Cuprates work at 90 K", 1986, None, "still open", "a flawed sample"),
    ("Atmospheric muon deficit", 1988, 1998, "new layer", "the detector's efficiency"),
    ("Muon magnetism off theory", 2001, 2026, "dissolved", "new particles"),
    ("Neutrinos beat light", 2011, 2012, "dissolved", "new physics"),
    ("Twist in the oldest light", 2014, 2015, "dissolved", "the birth of the universe"),
    ("A bump at 750 GeV", 2015, 2016, "dissolved", "a new particle"),
    ("Pioneer drifts off course", 1980, 2012, "dissolved", "new gravity"),
    ("A fifth force in old data", 1986, 1992, "dissolved", "a fifth force"),
    ("Cold fusion in a jar", 1989, 1989, "dissolved", "fusion at room temperature"),
    ("N-rays from everything", 1903, 1904, "dissolved", "a new ray"),
    ("Water that thickens", 1961, 1973, "dissolved", "a new form of water"),
]

# name, the sign's size as a fraction of the thing it sat in, source note
SIZES = [
    ("Mercury's 43 arcsec", 43.0 / 5600.0, "43 of about 5,600 arcsec a century"),
    ("Solar neutrino deficit", 1.0 - 0.34, "0.34 of the predicted rate"),
    ("2S and 2P not level", 1057e6 / 2.466e15, "1,057 MHz on a 2.466 PHz line"),
    ("Muon magnetism off theory", 2.5e-9 / 1.16592e-3, "2.5e-9 on an anomaly of 1.166e-3"),
    ("Hall steps exactly flat", 1e-9, "flat to one part in a billion"),
    ("Ice keeps entropy at 0 K", 0.80574 / 45.1, "0.806 of about 45 cal/K/mol"),
]


def years_hidden(cases, this_year):
    """(name, gap in years, verdict) for every case, open ones measured to this_year."""
    out = []
    for name, seen, settled, verdict, _blame in cases:
        end = this_year if settled is None else settled
        out.append((name, end - seen, verdict))
    return out


def blamed_on_the_ordinary(cases):
    """Share of cases first blamed on an instrument, a sample or a known cause."""
    ordinary = ("receiver", "detector", "alive", "prism", "impurities", "sample",
                "leak", "circuits", "dust", "stars", "model of the Sun", "trick")
    hits = [c for c in cases if any(w in c[4] for w in ordinary)]
    return len(hits) / len(cases), [c[0] for c in hits]


def main(quick=False):
    this_year = 2026
    gaps = years_hidden(CASES, this_year)
    real = np.array([g for _n, g, v in gaps if v == "new layer"])
    false = np.array([g for _n, g, v in gaps if v == "dissolved"])
    openg = np.array([g for _n, g, v in gaps if v == "still open"])

    print(toy_title(__file__))
    print(f"  cases: {len(CASES)}  real layers {len(real)}  dissolved {len(false)}  open {len(openg)}")
    print(f"  years hidden, real layers:  median {np.median(real):.0f}  "
          f"mean {real.mean():.0f}  longest {real.max():.0f}")
    print(f"  years hidden, dissolved:    median {np.median(false):.0f}  "
          f"mean {false.mean():.0f}  longest {false.max():.0f}")
    print(f"  still open, years so far:   median {np.median(openg):.0f}  longest {openg.max():.0f}")
    slow = real[real >= 30]
    print(f"  real layers that took 30 years or more: {len(slow)} of {len(real)} "
          f"({100 * len(slow) / len(real):.0f} %)")

    share, named = blamed_on_the_ordinary(CASES)
    print(f"  first blamed on an instrument, a sample or a known cause: "
          f"{share * 100:.0f} % ({len(named)} of {len(CASES)})")
    quick_check = sorted(n for n, g, v in gaps if v == "new layer" and g <= 2)
    print(f"  read correctly within two years: {len(quick_check)} of {len(real)} -> {quick_check}")

    print("  size of the sign where it can be put in one number:")
    for name, frac, note in SIZES:
        print(f"    {name:28s} {frac:.3g}   ({note})")
    smalls = np.array([f for _n, f, _s in SIZES])
    print(f"    smallest {smalls.min():.3g}, largest {smalls.max():.3g}: "
          f"{smalls.max() / smalls.min():.3g} times apart")

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.5, 5.6))
    colours = {"new layer": "#2b6cb0", "dissolved": "#c05621", "still open": "#718096"}
    order = sorted(gaps, key=lambda t: t[1])
    ypos = np.arange(len(order))
    ax.barh(ypos, [g for _n, g, _v in order],
            color=[colours[v] for _n, _g, v in order], height=0.72)
    ax.set_yticks(ypos)
    ax.set_yticklabels([n for n, _g, _v in order], fontsize=7)
    ax.set_xlabel("years from the sign to a settled cause")
    ax.set_title("How long each sign went unread", fontsize=10)
    for key, col in colours.items():
        ax.barh([], [], color=col, label=key)
    ax.legend(fontsize=8, loc="lower right")
    ax.grid(axis="x", alpha=0.3)

    bins = np.arange(0, 100, 10)
    ax2.hist([real, false], bins=bins, color=[colours["new layer"], colours["dissolved"]],
             label=["turned out to be a new layer", "dissolved into something ordinary"])
    ax2.axvline(np.median(real), color=colours["new layer"], ls="--",
                label=f"median {np.median(real):.0f} y")
    ax2.axvline(np.median(false), color=colours["dissolved"], ls="--",
                label=f"median {np.median(false):.0f} y")
    ax2.set_xlabel("years hidden")
    ax2.set_ylabel("cases")
    ax2.set_title("Real layers hide for longer than false alarms", fontsize=10)
    ax2.legend(fontsize=8)
    if not quick:
        ax2.set_xticks(bins)
    savefig(fig, __file__)
    return {"real": real, "false": false, "open": openg, "blamed": share}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  returned keys: {sorted(result)}")
