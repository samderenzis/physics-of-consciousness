# Handoff note, v1.6.0

Working note for whoever picks this up next, human or AI. Not part of the study; not
built from `docs/source/`. The study's own account is in `docs/source/98_running.md`.

## What this release adds

A prediction, not a correction. Section 14 gains a falsifier that witness testimony can
be set against **without a duration**, which matters because no account times its own
tunnel and every other test of that section needs one.

Written against the magnification factor of Horton and Hoyt (1991),
`M(E) = 17.3/(E + 0.75)` mm per degree, a disinhibition front crossing V1 outward at
constant cortical speed puts the bright region's angular radius at

    E(t) = (E0 + 0.75) * exp(v*t/17.3) - 0.75

Plotted against **fraction of elapsed time** rather than against seconds, `v` cancels
exactly. The shape is a property of the magnification law alone:

| | share of the episode |
|---|---|
| reaching the first 10 degrees | 50.2 % |
| the last 10 degrees | 2.7 % |

Toy 14.2 keeps its original left panel and gains a right panel showing this with the
speed divided out, against an Ellis throat approached at constant speed over the same
angular span.

## Two errors on the way to it, both caught by outside review

**First.** The expansion was initially posed with the front running *inward* from the
periphery. That makes eccentricity fall, so the model predicted a shrinking boundary
where every account describes a growing one. Toy 14.2 itself was never wrong: it has
always started at 0.5 degrees and run outward. The error was in the restatement.

**Second.** It was then claimed that *acceleration* distinguishes the cortical front
from a traversable throat. It does not. For an Ellis throat at constant closing speed,
`d(alpha)/dt = b0*u/((l0-ut)^2 + b0^2)` and its derivative are both positive the whole
way in. Acceleration separates nothing.

What does separate them is how late the rush comes: the cortical front reaches half its
final angular radius 84 per cent of the way through the episode, the throat at 99. So an
account of watching a tunnel widen through much of the experience tells against the
throat, and one of a sudden opening at the end tells against the front.

## What the result rests on

In `limits.tsv` for 14/02, and worth repeating: that magnification law, a constant
cortical speed, the stated start and end eccentricities. The Ellis curve is a geometric
boundary with no ray tracing and no illumination model behind it. And disinhibition is
taken to read as brightness, which is an assumption about perception, not a result.

Horton and Hoyt (1991) is cited from its record and from secondary reproductions of its
fit. **The paper itself has not been read.** The whole quantitative result depends on
that fit being 17.3/(E + 0.75), so this is the first thing to verify.

## State at handoff

- 334 tests, 22 gates, 0 failing.
- Build clean, drift verified twice on consecutive rebuilds.
- Graded claims 262 -> 263. Both pages that state the count were caught by
  `check_self_counts.py`, not by anyone noticing.
- `docs/VERSION`, `CITATION.cff`, `.zenodo.json` all read 1.6.0.

## Open, and material

Witness data gathered after this release was cut bears on the new falsifier in three
ways, and it is mixed:

- **For it.** At least one case report describes a dark tunnel traversed "slowly at
  first then great acceleration", which is the predicted shape.
- **Against the mechanism.** Holden and Loseu (2015) report that the light-centre,
  dark-periphery pattern is shared across G-LOC, near-death and after-death accounts,
  but that the tunnel *dimmed* in G-LOC while staying bright in the other two. Section
  14 cites G-LOC as replicated evidence; if the brightness behaviour differs, that
  support is weaker than the section implies.
- **Against it more seriously.** A 2025 commentary reports experiencers seeing objects
  *outside* the tunnel with no peripheral loss. The cortical account needs peripheral
  suppression. If that observation holds up, the mechanism has a real problem.

Separately, a Chinese sample reports tunnel rates of 26.1 and 12.0 per cent. Kellehear's
census marked China as questionable. A figure in the Western range materially weakens
the culture-bound argument that sections 14 and the cross-cultural work were heading
toward. **Do not build that argument further until this is checked.**

## Still open from before

- Section 17's scoring matrix needs two human raters.
- Section 4's noise floor rests on a source that does not specify variance or amplitude;
  both readings are stated and the conclusion survives either way.
- CI has still never been observed green.
- No human specialist has reviewed any of the physics.

## Pushing

```powershell
cd C:\Users\waita\poc-push\repo
# copy the extracted v1.6.0 files over the working tree first, then:
git add -A
git status --short
git commit -m "v1.6.0: a speed-free shape prediction for the NDE tunnel, section 14"
git push origin main
git tag v1.6.0
git push origin v1.6.0
```

Then publish the release on GitHub so Zenodo mints the DOI. The badge carries the
concept DOI `10.5281/zenodo.25642965` and needs no edit.
