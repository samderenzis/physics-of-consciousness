## 65. How subtle things announce themselves

**Status: Proposed here, on an established record.** The physics cases and their dates are **Established**, with a few dates still to be confirmed. The checklist, the marks against consciousness and the tests are **Proposed here**. Every reading about a fundamental consciousness is **Speculative**.

### Plain summary

How do hidden things show themselves in ordinary physics, and would a consciousness that comes from something fundamental be any different? Physics has caught, or thought it caught, at least 30 hidden things, and it kept a record of how. Sorting them gives 20 signs in two families. **From above:** something new appears when parts are put together. **From below:** something already there shows through. The author's picture needs both at once, because it says that consciousness emerges and is also already part of the fundamental.

Three numbers from the record are worth keeping. A sign that turned out to be a real new layer went unread for 12 years in the middle case, and for 30 or more in a third of them. A false alarm was usually settled within a year. And at least 37 % of all of them were first blamed on an instrument, a sample or a cause already known.

Three of the signs were then tried on public brain recordings of 12 people, awake and at two depths of propofol, with the marks written down first. **One missed. The other two met their marks, but the marks turned out to prove little.**

- **Slowing down near an edge: missed.** The change expected before a tipping point showed in 4 of 12 people.
- **Needing the whole: undecided.** The mark was met, but the mark turned out to be a poor one.
- **Living on the edge: not shown.** What a patch of scalp shares with the rest grows as the 0.31 power of its size, which met the mark. But electrodes picked from anywhere on the head, which have no edge at all, meet it too.

Half of the checks run on famous signs also cry wolf. A straight line on a plot of event sizes, the best-known argument that the brain sits at a critical point, turns up every time in a system built from three ordinary timescales.

### Core formula

For a region of $r$ parts inside a whole, the information it shares with the rest goes as

$$I(r)\propto r^{a},\qquad a\approx\tfrac12\ \text{(an edge)},\qquad a\approx1\ \text{(a bulk)}$$

On a sheet, a region of area $r$ has an edge that goes as $r^{1/2}$. Awake, the scalp gives $a=0.31$. With each channel's rhythm kept and the links between channels destroyed it gives $0.74$. But a low exponent does not need an edge: a few signals that reach every electrode give one too (toy 65.4).

Near a tipping point, a system knocked off balance comes back at a rate $\lambda$ that falls to zero, so its memory of the last moment and its spread both run away:

$$\mathrm{AC}_1\approx e^{-\lambda\Delta t},\qquad \mathrm{Var}=\frac{\sigma^2}{1-e^{-2\lambda\Delta t}}$$

- $I$: the information shared. $a$: the exponent. $\mathrm{AC}_1$: how alike one moment is to the next. $\mathrm{Var}$: the spread. $\Delta t$: the time between moments. $\sigma$: the size of each knock.

### The record

| | a real new layer | turned out to be ordinary | still open |
|---|---|---|---|
| cases | 18 | 9 | 3 |
| middle case, years unread | 12 | 1 | 40 so far |
| longest | 81, the twitch of pollen in water | 32, the drift of the Pioneer probes | 93, galaxies that spin too fast |

- **[E]** Mercury strayed by 43 arcseconds in about 5,600 a century. For 56 years a planet nobody could find took the blame.
- **[E]** Two thirds of the Sun's neutrinos were missing for 34 years, and the model of the Sun was blamed first. So a sign need not be faint to go unread. What is hard is ruling out every ordinary cause.
- **[E]** The magnetism of the muon stood 5.1 standard deviations from theory in 2023. By 2026 a better calculation agreed to half a standard deviation, and nothing about the measurement had changed.
- **[P]** A study of consciousness should expect its first marks to be read as faults of the instrument. A sign that clears up fast is usually a false alarm.

### The twenty signs, held against consciousness

"Cries wolf" is how often the sign fires where there is nothing to find, from toy 65.5 unless marked. "Low" is a judgement.

| Sign | Where physics met it | Cries wolf | In a mind |
|---|---|---|---|
| **From above** | | | |
| one part has no value at all | temperature: one molecule has none | low | nobody has asked |
| it needs the whole | a magnet near its critical point | 92 % | undecided (toy 65.3) |
| same numbers in different stuff | liquids and magnets at critical points | low | not shown: ketamine behaves unlike propofol and xenon |
| it slows down near its edge | lakes, lasers, fisheries | 0 % in models; in the field, 47 % of all cases | missed (toy 65.2) |
| something switches on from zero | superconductors | low | partly: networks change abruptly at the loss of responsiveness |
| a protected number | Hall resistance, flat to one part in a billion | low | nobody has looked |
| it lives on the edge | topological materials | high, for the exponent alone (toy 65.4) | not shown: electrodes with no edge between them meet the mark too |
| pieces that shouldn't exist | a third of an electron's charge (Saminadayar et al. 1997) | low | nobody has looked |
| waves that only the whole has | sound in a solid | low | nobody has looked in this form |
| crackle in all sizes | clicks from a magnet | 100 % for the straight-line test | shown, but the test is worthless by itself |
| **From below** | | | |
| a jitter with no cause | pollen in water | low | room for it measured in section 51, no search run |
| noise that counts the unit | the electron's charge | low | nobody has looked |
| something left where nothing should be | ice at absolute zero | low | nobody has looked |
| a small, stubborn mismatch | Mercury; the two levels of hydrogen | high, see the muon | **not possible**: nothing about experience is known precisely |
| books that don't balance | solar neutrinos, spinning galaxies | low | there is no count with two sides |
| a hiss with no source | the oldest light | low | no "off" state of experience to compare with (section 36) |
| matches too strong for any local story | Bell's test | low | not shown by any telepathy test |
| something conserved, reason unknown | symmetries of nature | low | nobody has looked |
| parts that hold less than they should | cold diamond | low | nobody has looked |
| strong at home and faint here | gravity in extra dimensions | low | argued in section 36, never tested |

### What was tested, and what happened

All tests used OpenNeuro ds005620: awake with eyes closed and two depths of propofol, 62 scalp channels, 30 seconds each. The marks are in `data/section65_measures/fixed-before-data.md`.

**Slowing down: missed (toy 65.2).** The memory from one moment to the next had to rise in at least 9 of 12 people, by at least 0.05. It rose in 4, and the middle change was -0.003. One measure chosen after the miss did rise in 10 of 12, so it is a lead and not a result. **Missed again, in 504 people.** [section 97](97-the-switch-in-surgery.md#97-the-switch-tested-on-a-thousand-surgeries) repeats this test on 1,460 surgical recordings, through the loss of consciousness itself rather than at fixed depths, and misses it again: the measure rises in 57 % of patients against a mark of 60 %, and by 4 % against 20 %. The guess made here, that slow waves were doing the work, now has a number: the measure tracks the share of power below 4 Hz at Spearman +0.94. A real slowing would tie the two together as well, so the number fits the guess and doesn't prove it. **[E]** Published work points the same way: under propofol and xenon the brain moved away from the critical point and not towards an edge (Maschke et al. 2024).

**Needing the whole: undecided (toy 65.3).** The gap between awake and sedated in a complexity index was still growing at 62 channels, which is what the mark asked for. But toy 65.5 shows that this sign fires on 92 % of systems whose parts aren't linked at all. The solid part is the control: with the links between channels destroyed, only 4 % of the gap was left, so the gap is about links and not about rhythms. The sedated side also scores *higher*, which the steady rhythm of closed eyes explains by itself.

**An edge or a bulk: the mark was met, and it can't tell (toy 65.4).** The exponent was 0.31 awake, from 0.20 to 0.44 across the 12 people, where the mark for an edge was anything under 0.70. Sedation raised it by 0.05, in 9 of 12. That was the mark set in advance, and it was met. A second reading of the recordings added one more control: electrodes picked at random from the whole head, which make no patch and have no edge. They give 0.43 where neighbours in the same reading give 0.34, so they meet the mark as well. So does a made-up scalp where three signals reach every electrode and place means nothing (0.36). A low exponent says that much is shared by all, and not that it lives on an edge. What is left is small and steady: neighbours come out lower than scattered electrodes in 12 of 12 people, and blurring through the skull would do that.

**How often the signs cry wolf (toy 65.5).** Each mark is set to catch 80 % of the true cases.

| Sign | Fires where there is nothing |
|---|---|
| slowing down, against a drifting average, growing noise or a slower rhythm | 0 % |
| growing spread, against a drifting average | 0 % |
| growing spread, against growing noise | 100 % |
| straight line of event sizes, against three ordinary timescales | 100 % |
| straight line of event sizes, against a cascade that is dying out | 100 % |
| still growing with more parts, against parts that aren't linked | 92 % |

**[E]** The field is harsher than the model. In 126 ecological records a growing spread was right in 9 % of cases and a false alarm in 53 % (arXiv:2511.01168).

### Why this one may be different

1. **It is known from the inside.** **[P]** Physics has no match for this, only a mirror image. In free fall gravity can't be felt at all and is plain from outside.
2. **It doesn't reduce to its parts.** **[C]** This is less special than it looks. Critical points and protected numbers don't reduce either. What is special is that nobody can say what a derivation of experience would even look like.
3. **It was there already, and only its form emerges.** **[P]** This is the *least* unusual part of the author's picture. Section 36 has four cases in physics of just that shape. What each of those has, and this lacks, is a number.
4. **There is nothing to subtract from.** **[P]** This is the real difference. The strongest sign in the record needs a quantity known to many decimal places and a full theory to set beside it. Consciousness has neither.

### Extrapolated properties

- **[S]** **No minimum size.** If consciousness is already part of the fundamental and only its form emerges, nothing is being built, and there would be no smallest number of parts. Ordinary emergence has one: wetness needs a few hundred molecules. This is the study's reading and not a statement of the author's. *Wrong if* a smallest conscious system is found and holds up.
- **[S]** **Protected units.** If a mind is a whole of the right kind, something about it is exactly the same in everyone. *Wrong if* a search finds nothing flat to better than one part in a thousand.
- **[S]** **An edge state.** People near death often report a border. If experience lives on an edge, the inside of a brain would look quite ordinary, and so far it does. *Wrong if* recordings from inside the brain follow a bulk law.
- **[P]** **Structure and not a switch.** The sign that missed belongs to things about to tip over. The signs that belong to things with a shape are still open. If one of those is ever shown, models that make consciousness a phase change are reading the wrong sign.
- **[S]** **A second reading of the miss.** Something that is always there never switches on, so it has no edge to slow down at. On that reading the miss is what the author's picture expects. The ordinary view expects it too, so it is not a point for either.

### Predictions and falsifiers

- **[P]** **An edge law inside the brain.** Recordings from within the brain have no skull in the way. **Falsifier:** in 10 awake people, neighbouring contacts share no less, for their number, than contacts picked at random.
- **[P]** **Sedation moves it towards the bulk.** **Falsifier:** no rise in a fresh group of 12.
- **[P]** **Structure beats tipping.** On the same recordings, measures of shape should tell conscious from unconscious better than measures of slowing. **Falsifier:** slowing wins in 20 people.
- **[P]** **No surplus carrier.** Divide the spread of the wobble that deciding cells share by its average. **Falsifier:** more than 2 standard errors left over after known spiking. The expected answer is nothing, and the interesting one is the other.

### Evidence for

- **Peer-reviewed.** **[E]** Unconsciousness under propofol and xenon moves the brain's activity away from the critical point. Ketamine, with vivid dreams, doesn't (Maschke et al. 2024). Waking activity sits near an edge of its own (Toker et al. 2022).
- **Peer-reviewed.** **[E]** With a slow ramp of propofol, slowing does come first and then an abrupt change (Pullon et al. 2022). That is the best published support for the sign missed here, and fixed depths may simply have skipped the edge.
- **Derived here.** **[P]** The gap in complexity at 62 channels is 26 times the gap that is left with the links destroyed.
- **Derived here.** **[P]** The exponent is 0.31 against 0.74 without the links, so much is shared. That it is shared along an edge is not shown: scattered electrodes give 0.43 where neighbours give 0.34.

### Criticism

- **[C]** Thirty cases picked by one reader are not a sample. Quiet mistakes that nobody wrote up are missing, and in seven cases the first explanation could not be confirmed, so the 37 % is a floor.
- **[C]** A scalp is not a sheet of crystal. Neighbours in the file are only roughly neighbours on the head.
- **[C]** Twelve people, 30 seconds each, and closed eyes while awake.
- **[E]** **Sedated did not mean unaware.** Of the 29 clear answers people gave when woken from this sedation, 24 told of an experience and 5 of none (Bajwa et al. 2025). So all three tests set waking against a sleep that was mostly dreaming, and all three results say less about awareness than about the drug.
- **[P]** Four of the eight checks failed their own mark. Of the three tests above, one rests on a sign that did, and the mark of another turned out to be met by things with no edge.
- **[P]** Every case in the record was measured from outside with instruments. The one thing in question here is not, so a checklist from physics may not apply.

### Constraint ledger

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 for the record, the checklist and all five toys | none | a protected number with nothing to carry it would need an account of what holds it fixed |

### In light of the others

**What only this section says.** The signs physics uses divide into signs of a switch and signs of a shape, and here the first kind was missed and the second could not be read.

**What it shares.** Section 36 has the four ways a strong thing can look faint. Section 51 has the shared wobble that the unit test needs. Section 52 lacks a test, and an unexplained conserved quantity would be one. Sections 14, 15 and 17 have the border that people report. [Section 71](71-how-big-a-part.md#71-how-big-a-part-of-the-fundamental-is-consciousness) uses the 4 of 12 for its own question.

**Where it conflicts.** With models that make consciousness a phase change, which touches parts of section 2 and the still note and the price of agreement in section 57.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_how_long_they_hid.py`](../toys/65_how_subtle_things_show/01_how_long_they_hid.py) | how long each sign hid, and what it was blamed on first. |
| 2 | [`02_slowing_at_the_edge.py`](../toys/65_how_subtle_things_show/02_slowing_at_the_edge.py) | does the mind slow down as it approaches the edge of consciousness? |
| 3 | [`03_needs_the_whole.py`](../toys/65_how_subtle_things_show/03_needs_the_whole.py) | does the measure need the whole, or is it an average? |
| 4 | [`04_boundary_or_bulk.py`](../toys/65_how_subtle_things_show/04_boundary_or_bulk.py) | boundary or bulk: where does the shared information live? |
| 5 | [`05_how_often_it_cries_wolf.py`](../toys/65_how_subtle_things_show/05_how_often_it_cries_wolf.py) | how often each sign cries wolf. |

<details>
<summary><b>Level 1: <code>01_how_long_they_hid.py</code></b> (code, output, figure)</summary>

```python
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
```

Output of `python run_toys.py 65/01 -v`:

```text
How long each sign hid, and what it was blamed on first
  cases: 30  real layers 18  dissolved 9  open 3
  years hidden, real layers:  median 12  mean 21  longest 81
  years hidden, dissolved:    median 1  mean 9  longest 32
  still open, years so far:   median 40  longest 93
  real layers that took 30 years or more: 6 of 18 (33 %)
  first blamed on an instrument, a sample or a known cause: 37 % (11 of 30)
  read correctly within two years: 6 of 18 -> ['2S and 2P not level', 'Hall steps exactly flat', 'Ice keeps entropy at 0 K', 'Magnets click as they turn', 'Metal noise hisses', 'Microwave sky hiss']
  size of the sign where it can be put in one number:
    Mercury's 43 arcsec          0.00768   (43 of about 5,600 arcsec a century)
    Solar neutrino deficit       0.66   (0.34 of the predicted rate)
    2S and 2P not level          4.29e-07   (1,057 MHz on a 2.466 PHz line)
    Muon magnetism off theory    2.14e-06   (2.5e-9 on an anomaly of 1.166e-3)
    Hall steps exactly flat      1e-09   (flat to one part in a billion)
    Ice keeps entropy at 0 K     0.0179   (0.806 of about 45 cal/K/mol)
    smallest 1e-09, largest 0.66: 6.6e+08 times apart
```

![how long each sign hid, and what it was blamed on first](../figures/65_how_subtle_things_show/01_how_long_they_hid.png)

*Limits:* Thirty cases picked by one person from the history of physics. The false alarms are the famous ones, so quiet mistakes are missing and the 37 % is a floor. The years are dates of acceptance, which are arguable to within a few years in most cases.

</details>

<details>
<summary><b>Level 2: <code>02_slowing_at_the_edge.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - does the mind slow down as it approaches the edge of consciousness?
Status: [Proposed here] as a test of consciousness; the sign itself is [Established] physics.

Near a tipping point a system takes longer to recover from a knock, so its lag-1
autocorrelation and its variance both rise. That is how a freezing lake, a dying laser, a
collapsing fishery and an overturning ocean current announce themselves before they go.

The test, with its pass mark fixed before any data was touched (data/section65_measures/):
awake, sedated and more deeply sedated recordings from the same twelve people, lag-1
autocorrelation of the 1 to 45 Hz signal, median over channels. Pass needs a rise from awake
to sedated in at least 9 of 12 people and a median rise of at least 0.05.

The second half of the toy is a control that was added after seeing the result, and is
labelled as such, because propofol is known to add slow waves and slow waves raise the lag-1
autocorrelation on their own.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from _common import quick_flag, np, plt, savefig, toy_title  # noqa: E402
import _subtle_tools as st  # noqa: E402

PASS_PEOPLE = 9
PASS_RISE = 0.05


KEYS = {"ac1": "lag1", "var": "variance", "ac1_env": "lag1_envelope", "ac1_white": "lag1_after_fit"}


def per_person():
    """Lag-1 autocorrelation and variance per person per level, plus two controls."""
    got = {(k, lv): st.measure(name, lv)[1][:, 0] for k, name in KEYS.items() for lv in st.LEVELS}
    n = len(got["ac1", "awake"])
    return [{lv: {k: float(got[k, lv][i]) for k in KEYS} for lv in st.LEVELS} for i in range(n)]


def verdict(rows, key):
    """How many people rise from awake to sedated on this measure, and the median rise."""
    rises = np.array([rows[s]["sed"][key] - rows[s]["awake"][key] for s in range(len(rows))])
    return int((rises > 0).sum()), float(np.median(rises)), rises


def main(quick=False):
    rows = per_person()
    subs = range(len(rows))
    print(toy_title(__file__))
    print(f"  people with all three levels: {len(rows)}")

    n_up, med, rises = verdict(rows, "ac1")
    passed = (n_up >= PASS_PEOPLE) and (med >= PASS_RISE)
    print("  TEST FIXED BEFOREHAND, lag-1 autocorrelation of the 1 to 45 Hz signal")
    for lv in st.LEVELS:
        vals = np.array([rows[s][lv]["ac1"] for s in subs])
        print(f"    {lv:6s} median {np.median(vals):.4f}   range {vals.min():.4f} to {vals.max():.4f}")
    print(f"    awake -> sedated: up in {n_up} of {len(subs)} people, median rise {med:+.4f}")
    print(f"    pass mark: {PASS_PEOPLE} of {len(subs)} and a rise of {PASS_RISE:+.2f}"
          f"  ->  {'PASSED' if passed else 'MISSED'}")

    deeper = np.array([rows[s]["sed2"]["ac1"] - rows[s]["sed"]["ac1"] for s in subs])
    peak_mid = int(((rises > 0) & (deeper < 0)).sum())
    print(f"    recorded, not part of the pass: the deeper level goes further the same way in "
          f"{int((deeper > 0).sum())} of {len(subs)}, turns back in {int((deeper < 0).sum())}")
    print(f"    a peak at the middle level, which is the shape of an edge being crossed: "
          f"{peak_mid} of {len(subs)}")

    vup, vmed, _vr = verdict(rows, "var")
    # the recordings store tenths of a microvolt, so the variance is a hundred times too large in uV^2
    print(f"    variance: up in {vup} of {len(subs)}, median change {vmed / 100:+.0f} uV^2")

    print("  CONTROLS, added after seeing the result")
    for key, label in (("ac1_env", "autocorrelation of the amplitude envelope"),
                       ("ac1_white", "autocorrelation of what an AR(2) fit leaves over")):
        up, m, _r = verdict(rows, key)
        print(f"    {label}: up in {up} of {len(subs)}, median change {m:+.4f}")

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.5, 5.2))
    xs = np.arange(3)
    for sub in subs:
        ax.plot(xs, [rows[sub][lv]["ac1"] for lv in st.LEVELS], color="#90a4ae", lw=1, marker="o", ms=3)
    meds = [np.median([rows[s][lv]["ac1"] for s in subs]) for lv in st.LEVELS]
    ax.plot(xs, meds, color="#b71c1c", lw=2.5, marker="s", label="median")
    ax.set_xticks(xs)
    ax.set_xticklabels(["awake", "sedated", "deeper"])
    ax.set_ylabel("lag-1 autocorrelation")
    ax.set_title(f"Test fixed beforehand: {'passed' if passed else 'missed'} "
                 f"({n_up} of {len(subs)} up, {med:+.3f})", fontsize=10)
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)

    width = 0.38
    keys = ["ac1", "ac1_env", "ac1_white"]
    labels = ["raw signal", "envelope", "after an AR(2) fit"]
    for i, (key, lab) in enumerate(zip(keys, labels)):
        vals = [np.median([rows[s][lv][key] for s in subs]) for lv in st.LEVELS]
        base = vals[0]
        ax2.bar(np.arange(3) + (i - 1) * width / 1.2, [v - base for v in vals],
                width=width / 1.2, label=lab)
    ax2.axhline(0, color="k", lw=0.8)
    ax2.axhline(PASS_RISE, color="#b71c1c", ls="--", lw=1, label="pass mark")
    ax2.set_xticks(np.arange(3))
    ax2.set_xticklabels(["awake", "sedated", "deeper"])
    ax2.set_ylabel("change from awake, median over people")
    ax2.set_title("The rise survives only in the raw signal", fontsize=10)
    ax2.legend(fontsize=8)
    ax2.grid(axis="y", alpha=0.3)
    savefig(fig, __file__)
    return {"passed": passed, "n_up": n_up, "median_rise": med, "rows": rows}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  verdict: {'PASSED' if result['passed'] else 'MISSED'} "
          f"({result['n_up']} people, {result['median_rise']:+.4f}, {len(result['rows'])} records)")
```

Output of `python run_toys.py 65/02 -v`:

```text
Does the mind slow down as it approaches the edge of consciousness?
  people with all three levels: 12
  TEST FIXED BEFOREHAND, lag-1 autocorrelation of the 1 to 45 Hz signal
    awake  median 0.9826   range 0.9619 to 0.9858
    sed    median 0.9755   range 0.9509 to 0.9855
    sed2   median 0.9801   range 0.9611 to 0.9895
    awake -> sedated: up in 4 of 12 people, median rise -0.0032
    pass mark: 9 of 12 and a rise of +0.05  ->  MISSED
    recorded, not part of the pass: the deeper level goes further the same way in 8 of 12, turns back in 4
    a peak at the middle level, which is the shape of an edge being crossed: 2 of 12
    variance: up in 7 of 12, median change +131 uV^2
  CONTROLS, added after seeing the result
    autocorrelation of the amplitude envelope: up in 8 of 12, median change +0.0011
    autocorrelation of what an AR(2) fit leaves over: up in 10 of 12, median change +0.0859
```

![does the mind slow down as it approaches the edge of consciousness?](../figures/65_how_subtle_things_show/02_slowing_at_the_edge.png)

*Limits:* Twelve people, 30 s a level, three fixed levels rather than a slow ramp, so the edge may not be bracketed. The awake condition has eyes closed. The two control measures were chosen after the miss. Most people woken from this sedation told of an experience, so it wasn't a clean state without one.

</details>

<details>
<summary><b>Level 3: <code>03_needs_the_whole.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - does the measure need the whole, or is it an average?
Status: [Proposed here]; the two shapes it tests between are [Established] in physics.

Temperature is an average: measure it on a thousand molecules and you have it, and a
thousandfold more molecules add nothing. A true collective property does not settle that way.
Magnetisation near its critical point, and every quantity that needs the thermodynamic limit,
keeps changing as parts are added, by a power of the number of parts, and the exponent is the
fingerprint. Physics has a standard way of telling the two apart, finite-size scaling, and it
is a way nobody appears to have pointed at consciousness.

The test, with its pass mark fixed before the data was seen: take a standard complexity index
of the recording on 4, 8, 16, 32 and 62 channels, and watch the awake-minus-sedated gap. If
the gap is still growing at the largest size, the index is reading something that needs the
whole. If it has flattened, the index is an average and the number of parts stops mattering.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from _common import quick_flag, np, plt, savefig, toy_title  # noqa: E402
import _subtle_tools as st  # noqa: E402

PASS_SLOPE = 0.02          # of the gap at the largest size, per doubling


def per_doubling(sizes, gaps):
    """Change in the gap per doubling of the number of channels, over the last two sizes."""
    steps = np.log2(np.asarray(sizes, dtype=float))
    return float((gaps[-1] - gaps[-2]) / (steps[-1] - steps[-2]))


def main(quick=False):
    sizes, awake = st.measure("index", "awake")
    sed = st.measure("index", "sed")[1]
    sur_a, sur_s = (st.measure("index_unlinked", lv)[1] for lv in ("awake", "sed"))
    subs = range(len(awake))
    print(toy_title(__file__))
    print(f"  people {len(awake)}, sizes {', '.join(map(str, sizes))}, 20 random subsets each, 10 s of recording")
    print("  the index is the deflate-packed length of the binarised envelope, divided by the "
          "same bits shuffled. Higher means less repetitive.")

    gaps = awake - sed
    med_gap = np.median(gaps, axis=0)
    print("  size   awake   sedated    gap (awake minus sedated)")
    for j, size in enumerate(sizes):
        print(f"  {size:4d}   {np.median(awake[:, j]):.4f}  {np.median(sed[:, j]):.4f}   "
              f"{med_gap[j]:+.4f}")

    sign = "sedated scores higher" if med_gap[-1] < 0 else "awake scores higher"
    print(f"  direction at the largest size: {sign}. Eyes-closed alpha is itself highly "
          "repetitive, which pushes the awake value down, and that confound is not removed here.")

    slope = per_doubling(sizes, np.abs(med_gap))
    rel = slope / abs(med_gap[-1])
    per_person = np.array([per_doubling(sizes, np.abs(g)) / max(abs(g[-1]), 1e-9) for g in gaps])
    print(f"  size of the gap, per doubling over the last two sizes: {slope:+.4f} "
          f"({rel:+.3f} of the gap at {sizes[-1]} channels)")
    print(f"  per person: still growing in {int((per_person > PASS_SLOPE).sum())} of {len(subs)}, "
          f"flat or shrinking in {int((per_person <= PASS_SLOPE).sum())}")
    needs_whole = rel > PASS_SLOPE
    print(f"  pass mark {PASS_SLOPE:+.2f} per doubling  ->  "
          f"{'NEEDS THE WHOLE' if needs_whole else 'BEHAVES LIKE AN AVERAGE'}")

    print("  ADDED AFTER SEEING THE RESULT, because the index climbs with size on its own")
    sur_gap = np.median(sur_a - sur_s, axis=0)
    rel_gap = med_gap / ((np.median(awake, axis=0) + np.median(sed, axis=0)) / 2)
    for j, size in enumerate(sizes):
        print(f"    {size:4d} channels: gap {med_gap[j]:+.4f}, same gap in spectrum-matched "
              f"surrogates {sur_gap[j]:+.4f}, gap as a share of the index {rel_gap[j]:+.4f}")
    sur_slope = per_doubling(sizes, np.abs(sur_gap)) / max(abs(sur_gap[-1]), 1e-9)
    rel_slope = per_doubling(sizes, np.abs(rel_gap)) / max(abs(rel_gap[-1]), 1e-9)
    print(f"    per doubling: data {rel:+.3f}, surrogates {sur_slope:+.3f}, "
          f"as a share of the index {rel_slope:+.3f}")
    print("    the surrogates keep each channel's spectrum and throw the coupling away. "
          "Whatever they reproduce is not about the whole.")

    fit = np.polyfit(np.log2(sizes), np.log2(np.abs(med_gap)), 1)
    print(f"  the gap against the number of channels fits a power law with exponent "
          f"{fit[0]:.2f}. An exponent near 0 is an average; near 1, a quantity that grows "
          "with every part added.")

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.5, 5.2))
    ax.plot(sizes, np.median(awake, axis=0), "o-", color="#1565c0", label="awake, eyes closed")
    ax.plot(sizes, np.median(sed, axis=0), "s-", color="#6a1b9a", label="sedated")
    for i in range(len(subs)):
        ax.plot(sizes, awake[i], color="#1565c0", alpha=0.18, lw=0.8)
        ax.plot(sizes, sed[i], color="#6a1b9a", alpha=0.18, lw=0.8)
    ax.set_xscale("log", base=2)
    ax.set_xticks(sizes)
    ax.set_xticklabels([str(s) for s in sizes])
    ax.set_xlabel("channels in the subset")
    ax.set_ylabel("packed length, divided by shuffled")
    ax.set_title("The index itself, against the number of parts", fontsize=10)
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)

    ax2.plot(sizes, np.abs(med_gap), "o-", color="#b71c1c", label="size of the gap, median person")
    ax2.plot(sizes, np.abs(med_gap)[-1] * np.ones(len(sizes)), "--", color="#616161",
             label="what an average would look like")
    ax2.set_xscale("log", base=2)
    ax2.set_xticks(sizes)
    ax2.set_xticklabels([str(s) for s in sizes])
    ax2.set_xlabel("channels in the subset")
    ax2.set_ylabel("size of the awake minus sedated gap")
    ax2.set_title(f"{'Still growing' if needs_whole else 'Flattening'}: "
                  f"{rel:+.3f} of the final gap per doubling", fontsize=10)
    ax2.grid(alpha=0.3)
    ax2.plot(sizes, np.abs(sur_gap), "^--", color="#00695c",
             label="same gap with the coupling thrown away")
    ax2.legend(fontsize=8)
    savefig(fig, __file__)
    return {"needs_whole": needs_whole, "per_doubling": rel, "exponent": float(fit[0]),
            "gap": med_gap, "surrogate_gap": sur_gap, "relative_gap": rel_gap}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  verdict: {'needs the whole' if result['needs_whole'] else 'an average'}; "
          f"exponent {result['exponent']:.2f}, {result['per_doubling']:+.3f} per doubling, "
          f"final gap {result['gap'][-1]:+.4f}, surrogate gap {result['surrogate_gap'][-1]:+.4f}, "
          f"relative gap {result['relative_gap'][-1]:+.4f}")
```

Output of `python run_toys.py 65/03 -v`:

```text
Does the measure need the whole, or is it an average?
  people 12, sizes 4, 8, 16, 32, 62, 20 random subsets each, 10 s of recording
  the index is the deflate-packed length of the binarised envelope, divided by the same bits shuffled. Higher means less repetitive.
  size   awake   sedated    gap (awake minus sedated)
     4   0.2803  0.3718   -0.0441
     8   0.2756  0.3318   -0.0092
    16   0.2734  0.3363   -0.0208
    32   0.2762  0.3589   -0.0230
    62   0.4153  0.5950   -0.0629
  direction at the largest size: sedated scores higher. Eyes-closed alpha is itself highly repetitive, which pushes the awake value down, and that confound is not removed here.
  size of the gap, per doubling over the last two sizes: +0.0418 (+0.665 of the gap at 62 channels)
  per person: still growing in 10 of 12, flat or shrinking in 2
  pass mark +0.02 per doubling  ->  NEEDS THE WHOLE
  ADDED AFTER SEEING THE RESULT, because the index climbs with size on its own
       4 channels: gap -0.0441, same gap in spectrum-matched surrogates -0.0167, gap as a share of the index -0.1352
       8 channels: gap -0.0092, same gap in spectrum-matched surrogates -0.0087, gap as a share of the index -0.0302
      16 channels: gap -0.0208, same gap in spectrum-matched surrogates -0.0092, gap as a share of the index -0.0684
      32 channels: gap -0.0230, same gap in spectrum-matched surrogates -0.0010, gap as a share of the index -0.0725
      62 channels: gap -0.0629, same gap in spectrum-matched surrogates -0.0024, gap as a share of the index -0.1246
    per doubling: data +0.665, surrogates +0.591, as a share of the index +0.438
    the surrogates keep each channel's spectrum and throw the coupling away. Whatever they reproduce is not about the whole.
  the gap against the number of channels fits a power law with exponent 0.23. An exponent near 0 is an average; near 1, a quantity that grows with every part added.
```

![does the measure need the whole, or is it an average?](../figures/65_how_subtle_things_show/03_needs_the_whole.png)

*Limits:* The index is a deflate-packed length, not a true Lempel-Ziv count. Ten seconds of recording. The largest size uses all channels while smaller sizes average over random subsets, and the index climbs with size on its own, which is why the surrogate carries the result.

</details>

<details>
<summary><b>Level 4: <code>04_boundary_or_bulk.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - boundary or bulk: where does the shared information live?
Status: [Proposed here] for the application; the two laws it tests between are [Established].

A topological material looks ordinary inside and does its new trick only at the edge. The
mathematical mark of that is a boundary law: the information a region shares with the rest of
the system grows with the region's boundary, not with its area. An ordinary extensive system
obeys an area law instead, and the difference between the two exponents is how physicists tell
a surface phenomenon from a bulk one without knowing the mechanism.

Near-death accounts are full of edges: a border, a threshold, a line not to cross. That is a
report and not a measurement. This toy asks the measurable half of the question: on a scalp
recording, does a patch of channels share information with the rest in proportion to its
perimeter or to its area? The pass marks, fixed before the data was seen, are an exponent
below 0.7 for a boundary law and above 0.85 for a bulk one.

The mark was met, and a later review found that it proves little. Channels picked at random
from the whole head make no patch and have no edge, and they meet it too. So does a made-up
scalp where a few signals reach every channel and place means nothing. Both are printed last.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from _common import quick_flag, np, plt, rng, savefig, toy_title  # noqa: E402
import _subtle_tools as st  # noqa: E402

BOUNDARY_MAX = 0.70
BULK_MIN = 0.85

# The awake recordings read a second time from the raw files (OpenNeuro ds005620, same twelve
# people, same steps as data/section65_measures/make_measures.py): the exponent per person for
# runs of neighbouring channels, and for channels picked at random (mean of 20 orders).
NEIGHBOURS = np.array([0.277, 0.318, 0.314, 0.336, 0.394, 0.341, 0.445, 0.290, 0.368, 0.242, 0.367, 0.353])
SCATTERED = np.array([0.307, 0.373, 0.415, 0.412, 0.464, 0.437, 0.532, 0.360, 0.442, 0.289, 0.454, 0.443])


def fit_exponent(radii, mi):
    """Power-law exponent of the information against the size of the region."""
    good = mi > 0
    coef = np.polyfit(np.log(np.asarray(radii)[good]), np.log(mi[good]), 1)
    return float(coef[0]), float(np.exp(coef[1]))


def no_place(signals, radii, generator, channels=62, own=0.3):
    """Exponent for a made-up scalp where a few signals reach every channel and place means nothing."""
    reach = generator.normal(size=(channels, signals))
    cov = reach @ reach.T + own * np.eye(channels)
    sd = np.sqrt(np.diag(cov))
    cov = 0.99 * cov / np.outer(sd, sd) + 0.01 * np.eye(channels)
    logdet = lambda idx: np.linalg.slogdet(cov[np.ix_(idx, idx)])[1]  # noqa: E731
    every = np.arange(channels)
    shared = []
    for r in np.asarray(radii).astype(int):
        starts = np.linspace(0, channels - r, 12).astype(int)
        shared.append(np.mean([0.5 * (logdet(every[s:s + r]) + logdet(np.delete(every, np.s_[s:s + r]))
                                      - logdet(every)) for s in starts]))
    return fit_exponent(radii, np.array(shared))[0]


def main(quick=False):
    radii = st.measure("shared", "awake")[0]
    print(toy_title(__file__))
    print(f"  region sizes {radii[0]} to {radii[-1]} channels, 12 positions each")
    print("  channels are in the file's back-to-front order, so a run of indices is a patch "
          "of scalp. That is the weakest part of the setup.")

    exps = {}
    curves = {}
    for lv in st.LEVELS:
        curves[lv] = st.measure("shared", lv)[1]
        es = exps[lv] = np.array([fit_exponent(radii, mi)[0] for mi in curves[lv]])
        print(f"    {lv:6s} exponent median {np.median(es):.3f}  "
              f"range {min(es):.3f} to {max(es):.3f}")

    med = float(np.median(exps["awake"]))
    if med < BOUNDARY_MAX:
        call = "BOUNDARY LAW"
    elif med > BULK_MIN:
        call = "BULK LAW"
    else:
        call = "UNDECIDED"
    print(f"  awake median exponent {med:.3f}; marks were {BOUNDARY_MAX} and {BULK_MIN}  ->  {call}")
    print(f"  a perimeter on a sheet goes as r^0.5 and an area as r^1.0, so {med:.2f} sits "
          f"{'nearer the perimeter' if abs(med - 0.5) < abs(med - 1.0) else 'nearer the area'}")

    short = radii[: len(radii) // 2]
    e_short = [fit_exponent(short, curves["awake"][i][: len(short)])[0] for i in range(len(exps['awake']))]
    print(f"  fitted on the small regions only ({short[0]} to {short[-1]} channels): "
          f"median {np.median(e_short):.3f}. The large regions leave little 'rest' to share with, "
          "so they bend the fit down.")

    drop = np.median(exps["sed"]) - np.median(exps["awake"])
    print(f"  sedated minus awake: {drop:+.3f} in the exponent; deeper minus awake "
          f"{np.median(exps['sed2']) - med:+.3f}")
    per_person_drop = exps["sed"] - exps["awake"]
    print(f"  the exponent moves the same way in {int((per_person_drop < 0).sum())} of "
          f"{len(per_person_drop)} people (down) and {int((per_person_drop > 0).sum())} (up)")

    surrogate = [fit_exponent(radii, mi)[0] for mi in st.measure("shared_unlinked", "awake")[1]]
    print(f"  with the coupling thrown away, the exponent is {np.median(surrogate):.3f}, "
          "so the channel spectra alone don't give the low one")

    print("  ADDED IN A LATER REVIEW: does a low exponent need an edge?")
    print(f"    the raw files read again: neighbours {np.median(NEIGHBOURS):.2f}, channels picked anywhere on "
          f"the head {np.median(SCATTERED):.2f}; neighbours lower in {int((NEIGHBOURS < SCATTERED).sum())} of {len(SCATTERED)}")
    generator = rng(65)
    for signals in (1, 3, 6):
        made = np.median([no_place(signals, radii, generator) for _ in range(5 if quick else 20)])
        print(f"    a made-up scalp with {signals} signal(s) reaching every channel and no place in it: {made:.2f}")
    print(f"    all of these are under the mark of {BOUNDARY_MAX}, so meeting it does not show an edge")

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.5, 5.2))
    cols = {"awake": "#1565c0", "sed": "#6a1b9a", "sed2": "#00695c"}
    for lv in st.LEVELS:
        ax.plot(radii, np.median(curves[lv], axis=0), "o-", color=cols[lv], label=lv)
    ref = np.median(curves["awake"], axis=0)[0]
    ax.plot(radii, ref * (np.asarray(radii) / radii[0]) ** 0.5, "--", color="#9e9e9e",
            label="a perimeter law, r^0.5")
    ax.plot(radii, ref * (np.asarray(radii) / radii[0]) ** 1.0, ":", color="#424242",
            label="an area law, r^1.0")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("channels in the region")
    ax.set_ylabel("information shared with the rest (nats)")
    ax.set_title("Boundary or bulk", fontsize=10)
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3, which="both")

    ax2.boxplot([exps[lv] for lv in st.LEVELS], positions=[1, 2, 3])
    ax2.set_xticks([1, 2, 3])
    ax2.set_xticklabels(["awake", "sedated", "deeper"])
    ax2.axhline(0.5, color="#9e9e9e", ls="--", label="perimeter")
    ax2.axhline(1.0, color="#424242", ls=":", label="area")
    ax2.axhspan(BOUNDARY_MAX, BULK_MIN, color="#ffe082", alpha=0.5, label="undecided band")
    ax2.set_ylabel("fitted exponent")
    ax2.set_title(f"Awake median {med:.2f}: under the mark, but so is no edge at all", fontsize=10)
    ax2.axhline(np.median(SCATTERED), color="C3", ls="-.", lw=1, label="channels picked anywhere, awake")
    ax2.legend(fontsize=8)
    ax2.grid(axis="y", alpha=0.3)
    savefig(fig, __file__)
    return {"call": call, "awake_exponent": med, "exponents": exps,
            "surrogate": float(np.median(surrogate))}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  verdict: the mark for a {result['call']} is met and does not show an edge, at exponent {result['awake_exponent']:.3f} "
          f"(surrogate {result['surrogate']:.3f}, "
          f"{len(result['exponents'])} levels compared)")
```

Output of `python run_toys.py 65/04 -v`:

```text
Boundary or bulk: where does the shared information live?
  region sizes 2 to 32 channels, 12 positions each
  channels are in the file's back-to-front order, so a run of indices is a patch of scalp. That is the weakest part of the setup.
    awake  exponent median 0.313  range 0.200 to 0.444
    sed    exponent median 0.362  range 0.197 to 0.451
    sed2   exponent median 0.342  range 0.240 to 0.478
  awake median exponent 0.313; marks were 0.7 and 0.85  ->  BOUNDARY LAW
  a perimeter on a sheet goes as r^0.5 and an area as r^1.0, so 0.31 sits nearer the perimeter
  fitted on the small regions only (2 to 16 channels): median 0.402. The large regions leave little 'rest' to share with, so they bend the fit down.
  sedated minus awake: +0.050 in the exponent; deeper minus awake +0.029
  the exponent moves the same way in 3 of 12 people (down) and 9 (up)
  with the coupling thrown away, the exponent is 0.744, so the channel spectra alone don't give the low one
  ADDED IN A LATER REVIEW: does a low exponent need an edge?
    the raw files read again: neighbours 0.34, channels picked anywhere on the head 0.43; neighbours lower in 12 of 12
    a made-up scalp with 1 signal(s) reaching every channel and no place in it: 0.28
    a made-up scalp with 3 signal(s) reaching every channel and no place in it: 0.36
    a made-up scalp with 6 signal(s) reaching every channel and no place in it: 0.47
    all of these are under the mark of 0.7, so meeting it does not show an edge
```

![boundary or bulk: where does the shared information live?](../figures/65_how_subtle_things_show/04_boundary_or_bulk.png)

*Limits:* A low exponent does not need an edge: channels picked anywhere on the head meet the mark too, and so do a few signals that reach every channel. Scalp channels are not a lattice, and a run of file indices is only roughly a patch of scalp. The skull smears neighbours, and the surrogate keeps each spectrum but not the smearing. The neighbours-against-scattered figures come from a second reading of the raw files, whose patch exponents run about 0.03 higher than the first. The correlation matrix is pulled 1 % towards the identity so that near-copied channels cannot make it singular.

</details>

<details>
<summary><b>Level 5: <code>05_how_often_it_cries_wolf.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - how often each sign cries wolf.
Status: [Proposed here] for the calibration; every sign tested is [Established] physics.

A sign is only worth reading if it stays quiet when there is nothing to find. Each test in the
checklist is run here on systems that really have the thing, and on systems that have nothing
but a drifting parameter, a changing noise colour or a mixture of ordinary timescales. The
threshold is set to catch 80 % of the real cases, and the number reported is how often the
same threshold fires on the nulls.

The pass mark, fixed before the runs: a sign counts as reliable if it false-alarms on fewer
than 20 % of the nulls at the threshold that catches 80 % of the true cases.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from _common import np, plt, savefig, quick_flag, rng, toy_title  # noqa: E402

HIT_TARGET = 0.80
FALSE_ALARM_LIMIT = 0.20
# Burthe and others, 55 taxa and 126 data sets, as reported in the 2026 review of tipping
# points (arXiv:2511.01168): share of true positives and of false positives in the field.
FIELD = {"variance": (0.09, 0.53), "autocorrelation": (0.13, 0.47)}


def ar1_series(n, phi, noise, generator):
    """One AR(1) path with a given coefficient and noise level, both allowed to vary in time."""
    phi = np.broadcast_to(np.asarray(phi, dtype=float), (n,))
    noise = np.broadcast_to(np.asarray(noise, dtype=float), (n,))
    x = np.zeros(n)
    e = generator.normal(size=n)
    for t in range(1, n):
        x[t] = phi[t] * x[t - 1] + noise[t] * e[t]
    return x


def slowing_stat(x, halves=2):
    """Change in lag-1 autocorrelation between the first and last part of a series."""
    parts = np.array_split(x, halves * 2)
    def ac1(z):
        z = z - z.mean()
        return float((z[1:] * z[:-1]).sum() / max((z * z).sum(), 1e-12))
    return ac1(parts[-1]) - ac1(parts[0])


def variance_stat(x, halves=2):
    """Ratio of the variance in the last part to the first."""
    parts = np.array_split(x, halves * 2)
    return float(np.var(parts[-1]) / max(np.var(parts[0]), 1e-12))


def avalanches(x, threshold):
    """Sizes of the runs where a series stays above a threshold."""
    above = x > threshold
    sizes, run = [], 0
    for a in above:
        if a:
            run += 1
        elif run:
            sizes.append(run)
            run = 0
    if run:
        sizes.append(run)
    return np.array(sizes)


def power_law_r2(sizes):
    """How straight the sizes look on a log-log plot of their tail, the usual eyeball test."""
    if sizes.size < 30:
        return 0.0
    vals, counts = np.unique(sizes, return_counts=True)
    keep = counts > 0
    lx, ly = np.log(vals[keep]), np.log(counts[keep])
    if lx.size < 4:
        return 0.0
    coef = np.polyfit(lx, ly, 1)
    resid = ly - np.polyval(coef, lx)
    return float(1.0 - resid.var() / max(ly.var(), 1e-12))


def branching_series(n, ratio, generator):
    """A cascade whose events multiply by `ratio` on average: a power law exactly at 1."""
    out = np.zeros(n)
    active = 1.0
    for t in range(n):
        active = generator.poisson(max(active * ratio, 0.0)) if active > 0 else 0.0
        if active == 0 and generator.random() < 0.05:
            active = 1.0
        out[t] = active
    return out


def mixture_series(n, generator):
    """Three ordinary timescales added together. No criticality anywhere in it."""
    parts = [ar1_series(n, phi, 1.0, generator) for phi in (0.3, 0.8, 0.97)]
    return sum(parts)


def rate_at(stats_true, stats_null, target):
    """Threshold catching `target` of the true cases, and the share of nulls it also catches."""
    thr = float(np.quantile(stats_true, 1.0 - target))
    return thr, float(np.mean(np.asarray(stats_null) >= thr))


def main(quick=False):
    runs = 60 if quick else 300
    n = 1200 if quick else 3000
    generator = rng(5)
    print(toy_title(__file__))
    print(f"  {runs} runs of each kind, {n} steps each")

    ramp = np.linspace(0.5, 0.985, n)
    true_slow = [slowing_stat(ar1_series(n, ramp, 1.0, generator)) for _ in range(runs)]
    nulls = {
        "a drifting mean, nothing else": [
            slowing_stat(ar1_series(n, 0.8, 1.0, generator) + np.linspace(0, 5, n))
            for _ in range(runs)],
        "noise that grows, no edge": [
            slowing_stat(ar1_series(n, 0.8, np.linspace(0.5, 3.0, n), generator))
            for _ in range(runs)],
        "a slower rhythm takes over": [
            slowing_stat(ar1_series(n, 0.8, 1.0, generator) * np.linspace(1, 0.2, n)
                         + ar1_series(n, 0.99, 1.0, generator) * np.linspace(0.2, 1, n))
            for _ in range(runs)],
    }
    results = {}
    print("  SIGN 1, slowing down (lag-1 autocorrelation rises)")
    for name, st_null in nulls.items():
        thr, fa = rate_at(true_slow, st_null, HIT_TARGET)
        results[f"slowing / {name}"] = fa
        print(f"    threshold {thr:+.3f} catches 80 % of real edges; it also fires on "
              f"{fa * 100:4.0f} % of '{name}'")

    print("  SIGN 2, variance rises")
    true_var = [variance_stat(ar1_series(n, ramp, 1.0, generator)) for _ in range(runs)]
    var_nulls = {
        "noise that grows, no edge": [
            variance_stat(ar1_series(n, 0.8, np.linspace(0.5, 3.0, n), generator))
            for _ in range(runs)],
        "a drifting mean, nothing else": [
            variance_stat(ar1_series(n, 0.8, 1.0, generator) + np.linspace(0, 5, n))
            for _ in range(runs)],
    }
    for name, st_null in var_nulls.items():
        thr, fa = rate_at(true_var, st_null, HIT_TARGET)
        results[f"variance / {name}"] = fa
        print(f"    threshold {thr:.2f} times catches 80 % of real edges; it also fires on "
              f"{fa * 100:4.0f} % of '{name}'")

    print("  SIGN 3, a power law in the sizes of events")
    reps = max(runs // 6, 10)
    true_pl = [power_law_r2(avalanches(branching_series(n, 1.0, generator), 0.5))
               for _ in range(reps)]
    null_pl = [power_law_r2(avalanches(mixture_series(n, generator), 1.5))
               for _ in range(reps)]
    sub_pl = [power_law_r2(avalanches(branching_series(n, 0.8, generator), 0.5))
              for _ in range(reps)]
    thr, fa = rate_at(true_pl, null_pl, HIT_TARGET)
    results["power law / three ordinary timescales"] = fa
    _thr2, fa2 = rate_at(true_pl, sub_pl, HIT_TARGET)
    results["power law / a cascade that dies out"] = fa2
    print(f"    straightness of {thr:.3f} catches 80 % of truly critical cascades; it also "
          f"fires on {fa * 100:.0f} % of three ordinary timescales added together, and on "
          f"{fa2 * 100:.0f} % of cascades that are plainly dying out")

    print("  SIGN 4, the index keeps growing as parts are added")
    def growth(coupled):
        sizes = np.array([4, 8, 16, 32, 64])
        vals = []
        for s in sizes:
            field = generator.normal(size=(s, 400))
            if coupled:
                field = np.cumsum(field, axis=0) / np.sqrt(np.arange(1, s + 1))[:, None]
            vals.append(float(np.mean(np.abs(np.corrcoef(field)[np.triu_indices(s, 1)]))) * s)
        return float((vals[-1] - vals[-2]) / max(vals[-1], 1e-12))
    true_growth = [growth(True) for _ in range(reps)]
    null_growth = [growth(False) for _ in range(reps)]
    thr, fa = rate_at(true_growth, null_growth, HIT_TARGET)
    results["still growing / parts that are not linked at all"] = fa
    print(f"    a last step of {thr:.3f} catches 80 % of genuinely linked systems; it also "
          f"fires on {fa * 100:.0f} % of systems whose parts are not linked at all, because the "
          "index itself grows with the number of parts")

    print("  measured in the field, for comparison (Burthe and others, 126 ecological records)")
    for name, (tp, fp) in FIELD.items():
        print(f"    {name}: true positives {tp * 100:.0f} %, false positives {fp * 100:.0f} %")

    weak = {k: v for k, v in results.items() if v >= FALSE_ALARM_LIMIT}
    print(f"  signs that miss the {FALSE_ALARM_LIMIT * 100:.0f} % mark: {len(weak)} of "
          f"{len(results)}")
    for k, v in sorted(weak.items(), key=lambda kv: -kv[1]):
        print(f"    {k}: {v * 100:.0f} %")

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(12.5, 5.4))
    keys = list(results)
    vals = [results[k] * 100 for k in keys]
    cols = ["#c62828" if v >= FALSE_ALARM_LIMIT * 100 else "#2e7d32" for v in vals]
    ax.barh(np.arange(len(keys)), vals, color=cols)
    ax.axvline(FALSE_ALARM_LIMIT * 100, color="k", ls="--", lw=1, label="pass mark")
    ax.set_yticks(np.arange(len(keys)))
    ax.set_yticklabels(keys, fontsize=7)
    ax.set_xlabel("% of null systems the sign fires on, at 80 % hits")
    ax.set_title("How often each sign cries wolf", fontsize=10)
    ax.legend(fontsize=8)
    ax.grid(axis="x", alpha=0.3)

    ax2.hist(true_slow, bins=25, alpha=0.65, color="#2e7d32", label="really approaching an edge")
    ax2.hist(nulls["a slower rhythm takes over"], bins=25, alpha=0.65, color="#c62828",
             label="a slower rhythm takes over")
    ax2.set_xlabel("rise in lag-1 autocorrelation")
    ax2.set_ylabel("runs")
    ax2.set_title("This false alarm stays away from the real thing", fontsize=10)
    ax2.legend(fontsize=8)
    savefig(fig, __file__)
    return {"false_alarms": results, "weak": sorted(weak)}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  {len(result['weak'])} of {len(result['false_alarms'])} tests miss the mark: "
          f"{', '.join(result['weak'])}")
```

Output of `python run_toys.py 65/05 -v`:

```text
How often each sign cries wolf
  300 runs of each kind, 3000 steps each
  SIGN 1, slowing down (lag-1 autocorrelation rises)
    threshold +0.347 catches 80 % of real edges; it also fires on    0 % of 'a drifting mean, nothing else'
    threshold +0.347 catches 80 % of real edges; it also fires on    0 % of 'noise that grows, no edge'
    threshold +0.347 catches 80 % of real edges; it also fires on    0 % of 'a slower rhythm takes over'
  SIGN 2, variance rises
    threshold 4.42 times catches 80 % of real edges; it also fires on  100 % of 'noise that grows, no edge'
    threshold 4.42 times catches 80 % of real edges; it also fires on    0 % of 'a drifting mean, nothing else'
  SIGN 3, a power law in the sizes of events
    straightness of 0.509 catches 80 % of truly critical cascades; it also fires on 100 % of three ordinary timescales added together, and on 100 % of cascades that are plainly dying out
  SIGN 4, the index keeps growing as parts are added
    a last step of 0.481 catches 80 % of genuinely linked systems; it also fires on 92 % of systems whose parts are not linked at all, because the index itself grows with the number of parts
  measured in the field, for comparison (Burthe and others, 126 ecological records)
    variance: true positives 9 %, false positives 53 %
    autocorrelation: true positives 13 %, false positives 47 %
  signs that miss the 20 % mark: 4 of 8
    variance / noise that grows, no edge: 100 %
    power law / three ordinary timescales: 100 %
    power law / a cascade that dies out: 100 %
    still growing / parts that are not linked at all: 92 %
```

![how often each sign cries wolf](../figures/65_how_subtle_things_show/05_how_often_it_cries_wolf.png)

*Limits:* Null systems chosen by hand. A sign that survives these nulls can still fail on a null nobody thought of, and the field numbers for the same signs are far worse than the simulated ones.

</details>
