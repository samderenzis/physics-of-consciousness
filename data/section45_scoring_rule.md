# Scoring rule, fixed before any model was run

Written 2026-12-26, before the code in `toys/_people_stars.py` was run. Any later change is listed at the end with its reason.

## What is compared

Five kinds of simple model, each with 48 linked parts and the same noise level relative to its own activity:

- **Person-like, awake:** a recurrent network with a firing-rate limit, adaptation, and links that strengthen with use.
- **Person-like, deep sleep:** the same network with raised threshold and stronger adaptation.
- **Star-like:** a bounded body of coupled oscillators, lightly damped, with sound speed rising inward and noise driving it (as convection drives the Sun), plus a weak nonlinearity.
- **Controls:** a bell (a ring of identical oscillators), a rock (the same kind of body, heavily damped), and a storm (parts that charge up and discharge into their neighbours past a threshold).

None of these has, or could show, an experience. They test how a thing behaves from outside.

## The poke

Three neighbouring parts are pushed at once, five times harder than their own normal fluctuation. Same rule for every model.

## The eight measures, each from 0 to 1

Disturbance
1. **Reach:** the share of parts whose average response over 40 trials stands out from their own unpoked noise by more than 3 standard errors at any time in the window. This is what the study's author means by noticing as a whole.
2. **Lasting:** the share of the window during which at least one tenth of the parts are still responding.
3. **Complexity:** the study's own perturbational complexity formula (section 31) on the same on/off response table, capped at 1.
4. **More than the sum:** poke place A, poke place B, poke both. How far the response to both differs from A plus B, relative to its size, capped at 1.
5. **Keeps it:** after the first poke has died away, poke the same place again. How far the second response differs from the first, relative to the first, capped at 1. The random noise is replayed exactly, so any difference is a stored trace.

Damage (remove a quarter of the parts, one connected patch, then put blank parts of the same kind in their place)

6. **Recovers its level:** 1 minus the relative change in overall activity.
7. **Loses its history:** 1 minus the correlation between the map of who-responds-to-whom before and after.

Inside against outside

8. **Readable from outside:** how much of the hidden parts' state an observer watching only 8 surface parts can predict on fresh data (variance explained, using the last 12 steps, floor 0).

## The score

Alignment of model X with the awake person-like model = 1 minus the average absolute difference over the eight measures.

## The chance level and the decision

The three controls set the chance level. The star-like model **aligns beyond chance** only if its score beats the best control in at least 95 % of 200 random draws of every model's settings. Settings are drawn over a factor of two either side of the default.

## What I expect, written first

Star-like: reach and lasting near the person's or above, complexity surprisingly high, "more than the sum" and "keeps it" near 0, damage healed with no history lost, more readable from outside than the person. So I expect it to align on *notice* and not on *keep*, and I expect the bell to do nearly as well as the star.

## Change log (after a first trial of 6 draws)

The first trial showed faults in the measures and models, not only results, so these were changed before the 200-draw run. The decision rule was not touched.

1. **"More than the sum" and "keeps it" now use the average of two separate halves of the trials.** With replayed noise, any chaotic model drifts apart from its twin, and the first version counted that drift as memory. A storm scored a perfect memory.
2. **Complexity is reported but no longer scored.** On a 48-part table the published index put deep sleep above waking, so it failed its own check on people. Dropping its entropy division fixes the order for people, but a bell still scores far above the person-like model. The index can't be carried from brains to ringing bodies, which is a result in itself.
3. **The star's nonlinearity was set from the Sun.** Kumar, Goldreich and Kerswell (1994) find mode interactions shift a 3 mHz solar mode by about 0.5 microhertz, 1.7 parts in 10,000. The first setting was about 30 times too strong.
4. **The rock was made to ring down quickly**, and every body got the same mild anchoring, so slow drifts were not counted as a lasting response.
5. **The watcher's 8 parts are spread evenly round the surface**, not bunched.
6. **The person-like model was tuned to human facts only**: a wide, longer response awake, a small local one in deep sleep, and a lasting trace awake but not asleep. It was never tuned towards or away from the star.
