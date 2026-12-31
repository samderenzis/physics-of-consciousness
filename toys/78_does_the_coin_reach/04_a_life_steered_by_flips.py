"""Level 4 - A life steered by a coin against a life steered by choice.
Status: [Proposed here] The life is a cartoon: one number for how good things are, and an offer every month.

Each month something new is offered. You can see only roughly how good it is. A chooser moves when it looks
better than now by more than their caution. Left alone, life slowly goes stale. Four ways to live:
  choice             follow your own view, with your own caution
  coin always        ignore your view and flip
  coin when torn     follow your view when it is clear, flip when the offer looks better but not by enough
  never move         stay for ever

Control: a world where all offers are equally good and nothing goes stale.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import AQUA, BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402


def live(way, caution, people, months, stale, spread, generator, blur=1.0):
    """Average quality of life over `months`, in units of the spread between offers."""
    now = np.zeros(people)
    total = np.zeros(people)
    for _ in range(months):
        offer = spread * generator.standard_normal(people)
        looks = offer - now + blur * generator.standard_normal(people)
        heads = generator.random(people) < 0.5
        if way == "choice":
            move = looks > caution
        elif way == "coin always":
            move = heads
        elif way == "coin when torn":
            move = (looks > caution) | ((looks > 0) & heads)
        else:
            move = np.zeros(people, bool)
        now = np.where(move, offer, now - stale)
        total += now
    return (total / months).mean()


def main(quick=False):
    g = rng(9704)
    people, months = (400, 240) if quick else (3000, 240)
    cautions = np.arange(0, 5.01, 0.5)
    print(f"{months} months, life goes stale by 0.05 a month, you see offers through a blur as wide as their spread\n")
    print("  caution   choice   coin when torn")
    choice, torn = [], []
    for c in cautions:
        choice.append(live("choice", c, people, months, 0.05, 1.0, g))
        torn.append(live("coin when torn", c, people, months, 0.05, 1.0, g))
        print(f"  {c:7.1f} {choice[-1]:8.2f} {torn[-1]:12.2f}")
    always = live("coin always", 0, people, months, 0.05, 1.0, g)
    never = live("never move", 0, people, months, 0.05, 1.0, g)
    print(f"  coin always: {always:.2f}     never move: {never:.2f}")
    choice, torn = np.array(choice), np.array(torn)
    beats_always = cautions[np.argmax(choice < always)] if (choice < always).any() else np.inf
    beats_torn = cautions[np.argmax(torn > choice + 0.02)]
    print(f"\n  ignoring your own view and flipping wins once caution reaches {beats_always:.1f}")
    print(f"  flipping only when torn wins once caution reaches {beats_torn:.1f}")
    print(f"  the best caution for choice alone: {cautions[choice.argmax()]:.1f}")
    print(f"\n  control, all offers equal and nothing stale: choice "
          f"{live('choice', 1.0, people, months, 0.0, 0.0, g):.2f}, coin {live('coin always', 0, people, months, 0.0, 0.0, g):.2f}")

    fig, a = plt.subplots(figsize=(7, 7.6))
    faint_grid(a)
    a.plot(cautions, choice, "o-", color=BLUE, ms=8, label="your own choice")
    a.plot(cautions, torn, "o-", color=ORANGE, ms=8, label="flip only when torn")
    a.axhline(always, color=AQUA, lw=2.5, ls="--")
    a.text(0, always - 0.05, "flip for everything", color=INK_GREEN, va="top")
    a.axhline(0, color=SOFT, lw=0.8)
    a.legend(loc="upper right")
    a.set_xlabel("How much better a change must look before you make it")
    a.set_title("How good life is, on average over 20 years")
    finish(fig, __file__, "A coin beats a mind that waits too long to be sure, and loses to one that does not")


INK_GREEN = "#00785f"

if __name__ == "__main__":
    main(quick=quick_flag())
