# Handoff note, v1.6.1

Working note for whoever picks this up next, human or AI. Not part of the study; not
built from `docs/source/`. The study's own account is in `docs/source/98_running.md`.

## What this release does

v1.6.0 published a prediction: a tunnel produced by a constant-speed disinhibition front
crossing V1 must expand in a shape that carries no free parameter, because the cortical
speed cancels when the expansion is plotted against fraction of elapsed time. This
release tests that prediction against the evidence and against itself, and leaves it
standing in a narrower form.

## It does not depend on one magnification fit

Toy 14.2 now runs the calculation under three published fits:

| fit | first 10 degrees | half radius at |
|---|---|---|
| Horton & Hoyt 1991, 17.3/(E+0.75) | 50.2 % | 84.0 % |
| Schira 2007, 19.2/(E+0.77) | 50.1 % | 84.0 % |
| Duncan & Boynton 2003, 9.81 E^-0.83 | 46.8 % | 81.0 % |
| Ellis throat, constant closing speed | — | 99.1 % |

The third is a power law rather than a log form. The figures move; the separation from
the geometric candidate does not.

## The expansion is attested, thinly

Drab (1981), *Anabiosis* 1(2):126-152, is the one corpus that coded for it. Of 71 tunnel
reports, 30 described a light at the centre or end, and 22 of those 30 saw it grow
larger while moving toward it.

Against that: only 5 of the 71 carry any coded change of diameter, and 3 of those 5 ran
the other way, wide then narrowing. **No rate of growth is recorded anywhere in it.** The
pool was reports of unusual experiences, not near-death accounts alone.

## Two apparent problems that shrank on inspection

**The G-force brightness difference.** Holden and Loseu (2015) is a case study of one
man. Its authors name the sample of one as a limitation. Whinnery's own work on nearly a
thousand episodes characterises no brightness change in either direction, and the claim
that "Smith and Whinnery agree the tunnel dims" rests on an interpretation of a Whinnery
line about dreamlets that is not about brightness.

What Whinnery *does* establish is the sequence: peripheral loss, contraction to tunnel
vision, blackout. That is the field closing in from the edge, the opposite motion to the
expanding centre this section describes. Section 14 now says so where it cites him,
rather than leaving the two to be read as one phenomenon.

**The no-peripheral-loss claim.** Greyson and Pehlivanova, responding to Martial et al.
in *Psychology of Consciousness*, argue that experiencers see objects outside the tunnel
with no loss of peripheral vision. If true that is a real difficulty for any cortical
account. But the passage carries no case count and no citation, and the piece is posted
Online First with peer-review status unconfirmed. Recorded as an argument. The section is
unchanged on its account, and this is worth revisiting if cases appear.

## Open check 53, which is the point of the release

Nobody has coded a body of accounts for how a tunnel changes over its course. Feature
*order* has been coded, with the tunnel as a single item (Martial et al. 2017 on 154
narratives; a text-mining study on 158). Drab coded whether the light grew. The course of
one tunnel — how it began, whether it widened evenly or in a rush, whether it ever
slowed — has not been coded by anyone, on archives holding thousands of narratives.

So the prediction is well posed and untested. Saying which of those two it is matters
more than either, and that is what check 53 records.

## State at handoff

- 334 tests, 22 gates, 0 failing.
- Build clean, drift verified twice on consecutive rebuilds.
- Graded claims 263 -> 264, graded evidence 152 -> 153. Both moved twice during this
  release and `check_self_counts.py` caught every one; nobody noticed by eye.
- `docs/VERSION`, `CITATION.cff`, `.zenodo.json` all read 1.6.1.

## What to verify first

1. **Horton and Hoyt (1991) has still not been read here.** Its human constants are
   macaque values scaled by an area ratio, from imaging of three patients with field
   defects. The robustness check above makes the result less dependent on it, but the
   headline figures are still quoted from it.
2. **Drab (1981) was read through extracted passages, not the whole paper.** The 22 of 30
   is the single most load-bearing number added in this release.
3. The 3 wide-then-narrowing accounts in Drab are the only coded counterexamples that
   exist. Their wording has not been retrieved. Worth having.

## Still open from before

- Section 17's scoring matrix needs two human raters.
- Section 4's noise floor rests on a source that specifies neither variance nor
  amplitude; both readings stand and the conclusion survives either way.
- CI has still never been observed green.
- No human specialist has reviewed any of the physics.

## Pushing

```powershell
cd C:\Users\waita\poc-push\repo
# copy the extracted v1.6.1 files over the working tree first, then:
git add -A
git status --short
git commit -m "v1.6.1: test the tunnel shape prediction against the evidence and against itself"
git push origin main
git tag v1.6.1
git push origin v1.6.1
```

Then publish the release on GitHub so Zenodo mints the DOI. The badge carries the concept
DOI `10.5281/zenodo.25642965` and needs no edit.
