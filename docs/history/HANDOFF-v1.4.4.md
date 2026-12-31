# Handoff note, v1.4.4

Working note for whoever picks this up next, human or AI. Not part of the study; not
built from `docs/source/`. The study's own account of what changed is in
`docs/source/98_running.md` under "Corrections", which is the authoritative list.

## v1.4.4, the right DOI

Zenodo mints two kinds, and 1.4.3 used the wrong one. Each release gets a **version DOI**; the
deposit as a whole gets a **concept DOI** that always resolves to the latest version. The number
Zenodo shows on its repository page is the latest version's, so copying it off that page, which
is what 1.4.3 did, would have frozen the badge on v1.4.2 while every later release moved past it.

The concept DOI is **10.5281/zenodo.25642965**, and it is in the badge, the cite block and
`CITATION.cff`. The badge image is now Zenodo's own dynamic one
(`https://zenodo.org/badge/github/1509565270.svg`), which shows the current version without
anything here being edited. The right place to get all of this is Zenodo's DOI Badge panel, not
the number on the repository list.

## v1.4.3, the DOI

Zenodo accepted the v1.4.2 release and minted **10.5281/zenodo.25642966**, on the third attempt.
The identifier now sits in the three places a reader meets it: the badge at the top of the
README, the block in `study/running.md` that anyone citing this will copy, and `CITATION.cff`,
which is what GitHub's "Cite this repository" button reads. `tools/check_zenodo.py` holds those
three to one DOI, because three copies of an identifier is three chances to publish a wrong one.

One wrinkle worth knowing if you add anything else to the top of the study: `00_header.md` is the
source of the badge, but `README.md` is assembled separately from the study pages, and the first
version of the badge landed a hundred lines down it, as markup rather than as a badge.
`build_readme.py` now lifts it to the top of the README explicitly.

## v1.4.2, what the source could not see

Two more faults of the same family as 1.4.1's, and together the three name the blind spot.

**Zenodo had refused both releases, silently.** v1.4.0 and v1.4.1 were never archived and never
got a DOI, and nothing here said so, because no gate looked. Zenodo accepts only a subset of the
Citation File Format and takes a single string where the format allows a list; this study needs a
list, since the prose and the programs carry different licences. `.zenodo.json` now holds the
metadata Zenodo reads and `CITATION.cff` stays valid for everything else. Zenodo ignores the CFF
entirely when both exist, so `tools/check_zenodo.py` (gate 20) holds title, version and authors
identical across both files and `docs/VERSION`, and refuses the licence forms that were refused.

**Section 19 was publishing an error box.** GitHub runs its markdown parser before its
mathematics renderer, and CommonMark strips a backslash before `#`, `&`, `{` or `}`. Correct
LaTeX therefore arrives broken. Section 19's clustering formula was replaced on the published
page by "You can't use 'macro parameter character #' in math mode". Sections 7, 23 and 30 carried
the same shape where it fails quietly, losing braces. `tools/check_math_rendering.py` (gate 21)
reads all 2,573 formulas and refuses those escapes, and a `<` before a letter, which a parser can
read as an opening tag. Use `\lbrace`, `\rbrace`, `\lt`, a word for an ampersand, and for a
count, say what is counted.

**The pattern.** The three faults of 1.4.1 and 1.4.2 were what a second machine computes, what an
archive accepts, and what a browser draws. A check that reads the source cannot see any of them.
If a twenty-second gate is wanted, that is where to look for it, not at the prose.

## v1.4.1, the first fault CI caught

v1.4.0 was pushed and its CI run failed, for the first useful reason in this repository's
history. With scipy declared, the build finally reached GitHub's machine: it passed every test,
all 195 toys and all nineteen gates, and then failed the drift check at eight minutes.

`toys/18_spacetime_and_located_views/02_page_wootters_reference.py` printed the residual of an
identity that holds exactly. That residual is floating-point roundoff and nothing else: 3.4e-15
on the machine this study is written on, 9.5e-16 on GitHub's. The generated page differed, so
the build failed, correctly. Toys 11.5 and 16.3 printed the same kind of number and were the
same fault waiting for a different machine. All three now assert the bound they are really
demonstrating and print that bound.

This fault was undetectable on a single machine by construction, and the first run on a second
machine found it in eight minutes. That is the argument for CI in one sentence.

Residual risk worth knowing: rebuilding here with AVX disabled leaves all text identical but
shifts three figure PNGs by a few bytes (29.3 and 34.3 among them). GitHub's own run showed no
figure drift, so this has not bitten, but a machine different enough could drift a figure and
fail the same check.

## v1.4.0, the accessibility release

v1.4.0 corrects no science. It adds four ways into the study that was already here:
`docs/source/06_start_here.md`, `07_reading_paths.md`, `08_three_levels.md`, and twelve terms
added to the glossary in `01_notation.md`. 2,357 words against a 3,000 budget. Not a line of the
39 sections was rewritten.

The design that makes an accessible layer safe here: the educational pages state no claim of
their own. Where one is needed they carry `<!-- CANON NN -->`, and `build_readme.py` replaces it
with section NN's own status line and its own predictions and falsifiers. A reader who stops at
the plain-language end meets exactly the label and falsifier a reader who works the formula
meets, and because the block is generated there is no second copy to drift. `tools/check_education.py`
is the nineteenth gate: it checks markers, link resolution, hand-written statuses and figures,
glossary structure and the word budget. It does not generate or verify the panel itself, which is
`build_readme.py`'s work; `tests/test_education.py` covers that seam, asserting for every concept
that the panel carries its section's own status and falsifiers word for word and that it follows
the section when the section changes. Twenty-two tests, most breaking the pages one fault at a
time, because every machinery fault found so far was in a gate that had been passing while wrong.
Two of them change a section's status and its falsifier in turn and require the panel to follow.

Two things the build found during this work, both worth knowing:

- Sections 37, 38 and 39 write `Status:` unbolded where the other 36 write `**Status:`. The
  transclusion handles both now, but the inconsistency is still there in the sources.
- `split_build` zipped a hardcoded tuple of five page names against the front-page list. Adding
  three pages made `zip` truncate silently: every split page after the first was renamed and
  three were dropped. There is now an assertion that the two lists are the same length. Anyone
  adding a front page must add its name there too.

What the new gate cannot do is judge whether a plain-language sentence is accurate, whether a
glossary definition is correct, or whether a reading path is sensible. Those need a human and
have not had one.

## What v1.3.0 was

v1.3.0 corrects nine faults found in a third audit round on 24 December 2026, plus one
fault in the repository itself. The round did two things no earlier round had done: it
reviewed the twenty-one sections nobody had examined, and it checked every displayed
equation against the figure quoted beside it rather than against the program.

Six of the nine are the same shape: the equation printed on the page and the program
behind it answer different questions, and the figure matches the program. Four of those
six are statistical — a formula sized to detect an effect used to show one absent, or a
two-sample formula used on a one-sample design.

| Section | Was | Is |
| --- | --- | --- |
| 37 | delta = 0.01 gives 8.56 uW | delta = 0.005 gives 8.56 uW; 0.01 gives 17.1 uW |
| 9 | E = PDA | E = DAP; PDA is a world-to-world kernel |
| 20 | 1,060 and 4,672 sessions an arm | 1,350 and 5,952 (TOST, not detection) |
| 30 | 2,033 / 508 / 226; 6,099 total | 2,590 / 648 / 288; 7,771 total |
| 39 | 113 experiencers, 1.8 years | 29, half a year (exact one-sample binomial) |
| 4 | field via 1/4 pi eps0 | 1/4 pi sigma; the sources are current dipoles |
| 1 | replication needs 46 or 441 per group | neither; the design was within-subject |
| 36 | R = 2.41 mm | 0.47 mm; section 23 defines the reduced Planck mass |
| 11 | 78 to 272 subjects | 135 to 372; (z/d)^2 is 50 per cent power |

## The repository fault, which matters more than any single number

`requirements.txt` declared numpy and matplotlib but not scipy. Three toys import scipy
at the top of the file:

- `toys/30_animals_and_machines/01_indicator_matrix.py`
- `toys/36_subtle_or_sampled/04_reduced_detail.py`
- `toys/32_witnessing_past_and_present/04_what_knowing_would_cost.py`

So a clean checkout installed from `requirements.txt` could not import them, and the
GitHub Actions run failed at the test step before reaching a single gate. It passed on
the author's machine the whole time, because that machine already had scipy. This is
fixed in 1.3.0 by adding `scipy>=1.10`.

If CI still fails after this, get the failing step's log rather than guessing: the
remaining candidates are a numpy or matplotlib version difference on Python 3.13, not a
missing package.

`pyphi` is imported lazily inside a function in `tools/pyphi_crosscheck.py`, which no CI
step runs, so it is deliberately not a declared dependency.

## Verified before release

19 gates pass, 306 tests pass, 195/195 toys pass, and the drift check (`build_readme.py` then
`git diff --exit-code`) passed twice in a row. CI has still never been observed green: the scipy
fix in 1.3.0 should be what was breaking it, but only a GitHub Actions run settles that, and
neither 1.3.0 nor 1.4.0 has been pushed.

## The fourth round, 25 December 2026

The nine corrections above were themselves audited, and seven more faults came out of it, three
of them left behind or introduced by the first nine: two claims rows that had not followed their
corrected sections (1 and 20), section 30 rounded down where a sample size must round up
(2,591 an arm, 7,773 across three arms), section 4's conclusion that the endogenous field sits at
the noise floor when its own next bullet says the real floor is higher, section 94's xenon design
costed at 120 animals two sentences after calling that sizing underpowered (1,110), open check
49's heading contradicting its own next clause, and section 8's Arrhenius conversion taking a
forward 10 K step from an interval's midpoint rather than using its endpoints.

Two faults in the machinery came with them. `check_claim_figures.py` holds a claims row to the toy
it cites, so a row citing none is checked by nothing, which is how the two stale rows survived.
And `check_shared.py` matched a retired figure anywhere in a page, so "591 an arm" matched inside
"2,591 an arm"; it now requires a figure boundary.

## What is still open

1. **No gate checks a displayed equation against its stated inputs.** This is the hole
   that produced six of this round's nine faults. Every gate here holds a figure to the
   program that computes it, and in all six cases the figure and the program agreed.
   A gate that substitutes a prose equation's stated inputs and compares the result with
   the figure beside it would have caught 37, 9, 20, 30 and 39 automatically.
2. **Unit definitions.** An outside review flagged unit-bearing variables whose units are
   never stated in sections 1, 3, 4, 6, 8, 16, 19, 23, 24, 33 and 38. The list of which
   variables arrived unreadable and needs re-requesting. Section 3's rate term and
   section 4's dipole moment were called out as the two that matter; 4 is now fixed.
3. **Section 4's noise floor.** The page says channel noise sits three orders of
   magnitude above Johnson noise, but never says whether that is a power ratio or an
   amplitude ratio. Those differ by a square root, so the claim that endogenous fields sit
   at the neuronal noise floor is not yet established by the arithmetic. Unresolved.
4. **Section 30's kappa.** Chance agreement is taken as exactly 1/3 because there are
   three categories. That holds only when both raters have uniform marginals, which the
   section does not establish. The power figures are conditional on it. Noted, not fixed.
5. **Section 8's Arrhenius conversion** uses a midpoint temperature with a further 10 K
   offset rather than the stated interval's endpoints. Flagged as needing an
   interpretation check, not yet resolved.
6. **Section 39's framing.** A minimum detectable alternative rate is not an upper
   confidence bound. The numbers are now right; the wording around them should be
   checked for that distinction.
7. **Section 17's scoring matrix** is self-consistent but is not independent validation.
   The blind rescoring still needs two actual human raters.

## Standing warning

No human specialist has reviewed any of this. Every correction so far was found by
recomputation or by AI review, and three rounds have each found faults the previous round
missed. The status labels on each claim, not the version number, are what say how far
anything is to be trusted.
