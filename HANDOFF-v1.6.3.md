# Handoff note, v1.6.3

Working note for whoever picks this up next, human or AI. Not part of the study; not
built from `docs/source/`. The study's own account is in `docs/source/98_running.md`.

## What 1.6.2 and 1.6.3 are together

A review of the study's own citations and equations, in phases. Two are finished.

**Phase 1, every identifier.** 175 DOIs and 83 arXiv numbers, all resolved at their
registries. None fabricated, none unresolvable, none retracted — which for a reference
list this size, assembled with AI, is the result that matters most, since fabricated
citations are the characteristic failure of the method. Five defects, all fixed in
1.6.2: a right DOI under a wrong title (Umbricht), three papers carrying published
corrections the study had not noticed, and 41 preprints that have since appeared in
journals and now carry their published DOIs.

**Phase 2, the equations.** Eighteen core formulas checked dimensionally across the
physics-heavy sections; all hold. The finding was in the constants, not the equations:
`shared.tsv` declared body temperature as 310 K "for every thermal figure" while two
toys ran at 310.15. Gate 23, `check_shared_constants.py`, now holds toy constants to the
registry. Five tests.

**And then section 16 by hand**, which is what 1.6.3 is.

## The fault class that Phase 1 cannot see

Phase 1 asks whether a citation resolves. Section 16 was asked the harder question:
whether the paper says what the section says it says. Three did not.

- **Walleghem (2025, arXiv:2507.05369)** was cited for "if unitarity holds, operations
  outside cannot alter the records of observers inside". The paper sharpens the cloning
  paradox and derives a no-signalling violation from the firewall argument. It states
  nothing of the kind. Now marked as this study's own reading, open.
- **Price (1972)** was cited for a decay exponent of `t^-(2l+3)` as though that were one
  number. It depends on whether the multipole is in the exterior initial data or grows
  during collapse, and on whether it is read at fixed radius, at null infinity or at the
  horizon. Was **[E]**, now **[C]**.
- **The 46 g figure** is the peak of Stapp's single 1954 run over about 1.4 s, not a
  sustained tolerance, and does not match the 0.15 to 0.42 s durations beside it. Was
  **[E]**, now **[C]**.

Open check 54 records all three together. They share one shape: the citation is right,
the attribution was never checked, and no gate here can tell the difference.

## What survived

- **The 290 ms mass-independence holds.** Near the singularity the tidal scale is
  `2/(9*tau^2)` in remaining proper time, with no mass in it, so a fixed strain threshold
  is crossed a fixed time before the end whatever the hole weighs. Confirmed by an
  independent derivation, not just recomputed here.
- **LeMaitre and Perche (2026, arXiv:2611.03596) exists** and is cited for what it
  shows. An outside web search reported it NOT FOUND; this study's own identifier check
  had already resolved it. Worth remembering which check was right.
- **The echoes citation was already well handled** — section 16 carries the GWTC-4.0
  null result alongside the original 2.9 sigma claim.

## The injury chain, now qualified

Bain and Meaney's strains were **inferred from a separate calibration** of displacement
against stretch, not measured in the injured animals, and come from one tissue in one
species (guinea pig optic nerve) under dynamic stretch, where a tidal load is slow.
Budday's 0.4 to 1.4 kPa is a **fitted hyperelastic parameter**, not the relaxed modulus
a slow load on viscoelastic tissue wants. Both are still the best numbers available. Both
now say so where they are used.

## State at handoff

- 339 tests, 23 gates, 0 failing.
- Build clean, drift verified on consecutive rebuilds.
- `docs/VERSION`, `CITATION.cff`, `.zenodo.json` all read 1.6.3.

## What to do next

**Phase 3** is the toys against their docstrings: 195 toys in 39 section-sized chunks.
Four of the v1.2.0 faults were the prose claiming what the equation does not produce, so
that is where that shape hides.

**Phase 5** just got more urgent. It was scheduled last, as the expensive one, on the
assumption that identifier checks would catch most citation faults. Section 16 shows
they catch a different class entirely. Three unread papers in one section, found by
asking of one section the question Phase 5 asks of all of them. There are 38 other
sections.

## Still open from before

- Section 17's scoring matrix needs two human raters.
- Section 4's noise floor rests on a source that specifies neither variance nor
  amplitude; both readings stand and the conclusion survives either way.
- Nobody has coded a corpus for the tunnel's temporal structure (open check 53).
- CI has still never been observed green.
- No human specialist has reviewed any of the physics.

## Pushing

```powershell
cd C:\Users\waita\poc-push\repo
# copy the extracted v1.6.3 files over the working tree first, then:
git add -A
git status --short
git commit -m "v1.6.3: citation and equation audit, and three unread papers in section 16"
git push origin main
git tag v1.6.3
git push origin v1.6.3
```

Then publish the release on GitHub so Zenodo mints the DOI. The badge carries the concept
DOI `10.5281/zenodo.25642965` and needs no edit.
