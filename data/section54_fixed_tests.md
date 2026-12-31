# The tests, fixed before any model was run

Written 2026-12-26, before the code in `toys/54_pretend_mind/` was run. Any later change is listed at the end with its reason.

Nothing here can show that a star, or any of these models, feels anything. The models can only *act* as if they know themselves. Every test below is about what they do.

## The body, the same for every star

The star-like body of section 45 (`toys/_people_stars.py`): 48 linked parts that ring like a lightly damped bell, faster toward the middle, shaken all the time by random noise as convection shakes the Sun. On top of that:

- **Own flares:** now and then the star releases a push of its own at a random place (three neighbouring parts).
- **Outside hits:** the same size and shape of push, coming from outside. From the push alone the two are identical.
- **Message delay:** anything the star senses about itself arrives late, by the time a sound wave takes to go from edge to centre of the model. Nothing inside a real star that we know of carries news faster than that over the whole body.

## The ladder: each star adds one ability to the one before

| Star | Added ability | What it may use |
| --- | --- | --- |
| 0 | none, it only reacts | nothing |
| 1 | senses itself | late, slightly noisy readings, and a reflex that pushes back on what it reads |
| 2 | memory | a slowly fading field that records where it has been busy, and what "normal" looks like there |
| 3 | a picture of itself | a model of its own body, learned by watching itself, that predicts what it should read next. It is not used for acting, so the body behaves exactly like star 2 |
| 4 | uses the picture | chooses its pushes from the picture instead of the reflex |
| 5 | a picture of the picture | keeps track of how wrong its own picture is, place by place, trusts it less where it fails, and relearns it |

All stars have the same goal (stay steady at little effort) and each one's free settings are tuned to that same goal on separate runs, so that no star loses for want of tuning.

## Comparison stars that should fail

- **Busy star:** acts through a chaotic tangle fed by the same readings, with as much effort as star 4. Complicated, but no picture.
- **Borrowed picture:** star 4, but its picture was learned by a different star.
- **Timer trick:** star 2 with a rule "ignore what I feel just after I flare". No picture.
- **Dull star:** star 0 with extra friction, set so it looks as calm as star 4.
- **Cut picture:** star 4 with a growing share of its picture's links erased.

## The tests

1. **Sensitivity.** The faintest outside hit it notices 9 times in 10, at 1 false alarm in 20. In units of the body's normal jitter. Its own flares go on as usual.
2. **Mine or not mine.** 1 = always tells an outside hit from its own flare, 0.5 = guessing. A third of the outside hits land at the same moment as an own flare.
3. **Uses it.** Ringing left after an outside hit divided by ringing left after an identical flare of its own. 1 = treats both alike.
4. **Steadiness.** How much less it shakes than star 0 over a normal life of noise, flares and hits.
5. **Notices it has changed.** A quarter of the body goes soft (links at 60 % strength). 1 = its own alarm always tells after from before, 0.5 = guessing. Also steadiness afterwards.
6. **Broken mirror.** The body is fine but a quarter of the readings turn to believable nonsense. Steadiness afterwards, and whether its own stated doubt goes with its real error (rank correlation, 0 = no relation).
7. **The watcher.** Someone outside sees only 8 surface parts. How well can they tell this star from star 0, and from the dull star? 0.5 = cannot.

For tests 1, 2 and 5 each star uses the best alarm it has: star 1 the size of its reading, star 2 the reading against its remembered normal, stars 3 and up the surprise (reading minus prediction). Star 0 has no alarm and scores a guess.

## When a star "acts self-aware"

Fixed in advance. All three:

- **A.** Mine or not mine at 0.90 or better.
- **B.** Outside to own ringing ratio at 1.25 or more, so the difference shows in what it does.
- **C.** Notices it has changed at 0.90 or better.

A star "acts as if it knows it has a picture of itself" if it also passes:

- **D.** Stated doubt against real error at 0.50 or better, and after the broken mirror it still shakes less than star 0.

A verdict stands only if it holds in at least 90 % of 100 random draws of the settings (each setting moved by up to a factor of two either way), and only if the comparison stars fail it.

## What follows from the way they are built, and is not a finding

- Star 3 behaves exactly like star 2 seen from outside, because its picture is not connected to anything it does.
- Star 0 scores a guess on every alarm test, because it has no alarm.

## What I expect, written first

- The picture (star 3) brings the big jump on tests 1, 2 and 5. Memory helps a little.
- B is passed first at star 4.
- With messages at the speed of sound the reflex helps little and can make things worse.
- A borrowed picture is worse than none.
- The timer trick does well on plain flares and fails when a hit lands on top of a flare.
- Star 5 is no better than star 4 in a normal life and much better after damage.
- The watcher tells star 4 from star 0 easily, but not from the dull star.

---

# Changes made after the first run, each with its reason

1. **Ringing is now measured as energy** (energy of motion plus energy stored in the links). The first measure added up position and speed separately. That sum is not conserved, so a single push seemed to grow for hours in the first picture. It was the measure and not the star. "Shakes less" now means less energy of motion.
2. **Star 5 was redesigned.** The first design relearned whatever it could, and when its readings turned false it learned the nonsense and shook itself far worse than a star with no mind. It is kept in the tables as "5 first try". The new design asks whether a part it relearned is still attached to the rest of itself, accepts a new picture only if it is clearly better than the old one, and holds back its pushes where its picture is failing. The tests and pass marks did not change. The verdict uses fresh random settings.
3. **False readings** now come from a different body for each part. In the first version they all came from one stranger's body, so they agreed with each other. That harder case is kept as an extra: "a stranger's patch".
4. **Added a comparison star, the practised habit:** after each of its own flares it plays back a memorised string of pushes. It has no picture. It is there because it could pass test 3 by a trick.
5. **Added test 8, richness,** after this study's author said that consciousness and self-awareness may not be the same thing. It uses the study's own section 31 measure on the answer to one hit, and the share of the body that answers. It is not part of the pass marks. The busy star serves as the star that answers richly with no picture of itself.
6. **The reflex search** was redone on a finer grid, because the first grid was too coarse and picked "do nothing".
7. **The links' stiffening now levels off** when they are stretched very far. Before that, some badly behaved stars grew without limit in the computer, which is a fault of the arithmetic and not of the star. Nothing at normal sizes changed.
8. **Ringing after one push (test 3) is now followed with the body's constant shaking switched off.** The links stiffen slightly, so a push also changes how the background motion runs on, and that difference slowly grows and was being counted as ringing left by the push. With the shaking off, energy only falls, as it must.
