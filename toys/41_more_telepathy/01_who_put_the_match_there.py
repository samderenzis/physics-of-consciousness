"""Level 1 - six ways two minds can match, and the arm that switches each one off.
Status: [Proposed here] (labels as in the README's label table).

A hit is a match between a target and a response. Reichenbach's rule says a
match that is not luck has a cause, and there are only a few places to put it:

  shared source     the same thing shaped both people (nothing is sent)
  mind to mind      the sender's knowing reaches the receiver
  own future        the receiver matches what they are shown afterwards
  target bending    the live random draw moves toward the response
  chosen moment     nobody is influenced; the person starts at a lucky moment
  world reading     the receiver gets the target itself, with no sender

Part A: how far a shared source goes with no channel at all, using the coin
result reported for Mehta, Starmer & Sugden (1994): 87 % of people asked to
match a stranger say heads.
Part B: two uncoupled oscillators driven by the same noise fall into step
(Teramae & Tanaka 2004). This is "tuning to one frequency" with nothing
passing between the two.
Part C: one design, six arms, each arm removing one thing. Every explanation
fails in a different arm. A simulation counts how often the pattern names
the right one. The effect size is the published 32 % against 25 %.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

H0, H1 = 0.25, 0.32
PUBLISHED_BITS = 0.0178                # section 13, ganzfeld bits per trial
HEADS = 0.87                           # Mehta et al. 1994, as reported by later papers
ARMS = ["full", "listed target", "no feedback", "timed start", "no sender", "free choice"]
# 1 = the explanation still works in that arm, 0 = the arm switches it off.
# "listed target": targets fixed on a sealed list before anyone volunteers.
# "free choice" is the only arm where the sender picks the target by preference.
MODELS = {
    "luck only":      [0, 0, 0, 0, 0, 0],
    "shared source":  [0, 0, 0, 0, 0, 1],
    "mind to mind":   [1, 1, 1, 1, 0, 1],
    "own future":     [1, 1, 0, 1, 1, 1],
    "target bending": [1, 0, 1, 1, 1, 0],
    "chosen moment":  [1, 1, 1, 0, 1, 1],
    "world reading":  [1, 1, 1, 1, 1, 1],
}


def bits_two_choice(p):
    """Bits per trial of a symmetric two-way match rate p."""
    q = 1.0 - p
    return 1.0 + p * np.log2(p) + q * np.log2(q)


def shared_source():
    print("A. a match with nothing sent: 'name heads or tails, and match a stranger'")
    match = HEADS ** 2 + (1 - HEADS) ** 2
    b = bits_two_choice(match)
    print(f"  {HEADS:.0%} say heads, so two strangers match {match:.1%} of the time against 50 % by luck")
    print(f"  that is {b:.3f} bits a trial, {b / PUBLISHED_BITS:.1f} times the published telepathy effect")
    pbar = (match + 0.5) / 2
    n = ((2.807 * np.sqrt(2 * pbar * (1 - pbar)) + 0.842 * np.sqrt(match * (1 - match) + 0.25)) / (match - 0.5)) ** 2
    print("  a random target removes all of it: the match rate returns to exactly 50 %")
    print(f"  {np.ceil(n):.0f} trials with a free choice and {np.ceil(n):.0f} with a random one show the difference")
    return match, b


def common_noise(sigma_common, sigma_own, steps, dt, seed):
    """Mean phase agreement of two uncoupled oscillators sharing one noise."""
    gen = rng(seed)
    m = 200                                       # independent pairs
    phi = gen.random((m, 2)) * 2 * np.pi
    total, count = 0.0, 0
    for k in range(steps):
        shared = gen.standard_normal((m, 1)) * sigma_common * np.sqrt(dt)
        own = gen.standard_normal((m, 2)) * sigma_own * np.sqrt(dt)
        drive = shared + own
        # Heun step for d phi = omega dt + sin(phi) o dW (Stratonovich)
        mid = phi + np.sin(phi) * drive
        phi = phi + 2 * np.pi * 10.0 * dt + 0.5 * (np.sin(phi) + np.sin(mid)) * drive
        if k > steps // 2:
            total += np.cos(phi[:, 0] - phi[:, 1]).mean()
            count += 1
    return total / count


def simulate(name, n, gen):
    """Hits in each arm for a true explanation, n trials an arm."""
    p = [H1 if on else H0 for on in MODELS[name]]
    return gen.binomial(n, p)


def classify(hits, n):
    """The explanation whose pattern makes these hits most likely."""
    best, best_ll = None, -np.inf
    for name, on in MODELS.items():
        p = np.where(np.array(on) == 1, H1, H0)
        ll = np.sum(hits * np.log(p) + (n - hits) * np.log(1 - p))
        if ll > best_ll:
            best, best_ll = name, ll
    return best


def main(quick=False):
    match, _ = shared_source()
    print("\nB. two oscillators at 10 Hz with no link, driven by the same noise")
    steps, dt = (4000 if quick else 20000), 1e-3
    fractions = [0.0, 0.25, 0.5, 0.75, 0.9, 0.98]
    agree = []
    for i, f in enumerate(fractions):
        total = 3.0
        a = common_noise(total * np.sqrt(f), total * np.sqrt(1 - f), steps, dt, 100 + i)
        agree.append(a)
        print(f"  share of the noise in common {f:4.0%}: phase agreement {a:+.2f}  (1 = locked, 0 = unrelated)")
    assert agree[-1] > 0.6 > 0.15 > abs(agree[0]), "common noise should synchronise, private noise should not"

    print("\nC. which arm switches each explanation off (1 = still works)")
    print(f"  {'explanation':16s}" + "".join(f"{a:>15s}" for a in ARMS))
    for name, on in MODELS.items():
        print(f"  {name:16s}" + "".join(f"{v:15d}" for v in on))
    patterns = [tuple(v) for v in MODELS.values()]
    assert len(set(patterns)) == len(patterns), "every explanation needs its own fingerprint"

    gen = rng(7)
    reps = 400 if quick else 3000
    sizes = [150, 300, 600, 1106, 1600]
    correct = []
    print("\n  how often the six-arm pattern names the true explanation")
    for n in sizes:
        rates = [np.mean([classify(simulate(name, n, gen), n) == name for _ in range(reps)]) for name in MODELS]
        correct.append(rates)
        print(f"  {n:5d} trials an arm ({6 * n:6,d} in all): average {np.mean(rates):.1%}, worst {np.min(rates):.1%}")

    run = 25                                      # trials started by one press of the button
    sd = np.sqrt(H0 * (1 - H0))
    z_link, z_moment = (H1 - H0) * np.sqrt(run) / sd, (H1 - H0) / sd
    runs = int(np.ceil(((2.807 + 0.842) / (z_link - z_moment)) ** 2))
    print(f"\n  a cheaper check of the chosen moment: one press starts {run} trials instead of one. A link scores in every")
    print(f"  trial (z = {z_link:.2f} a run), a lucky press counts once (z = {z_moment:.2f}): {runs} runs, {runs * run} trials, separate them")

    fig, ax = plt.subplots(1, 3, figsize=(14, 4.4), gridspec_kw={"width_ratios": [1.25, 0.9, 0.9]})
    grid = np.array([[H1 if v else H0 for v in on] for on in MODELS.values()])
    ax[0].imshow(grid, cmap="Blues", vmin=0.22, vmax=0.36, aspect="auto")
    ax[0].set_xticks(range(len(ARMS)), [a.replace(" ", "\n") for a in ARMS], fontsize=8)
    ax[0].set_yticks(range(len(MODELS)), list(MODELS), fontsize=9)
    for i in range(grid.shape[0]):
        for j in range(grid.shape[1]):
            ax[0].text(j, i, f"{grid[i, j]:.0%}", ha="center", va="center", fontsize=8)
    ax[0].set_title("Predicted hit rate in each arm", fontsize=10)
    ax[1].plot([100 * f for f in fractions], agree, "o-", color="#1f5fa8")
    ax[1].axhline(0, color="0.6", lw=0.8)
    ax[1].set(xlabel="noise the two have in common (%)", ylabel="phase agreement")
    ax[1].set_title("Two unlinked oscillators, one shared drive", fontsize=10)
    ax[2].plot(sizes, [100 * np.mean(r) for r in correct], "o-", color="#1f5fa8", label="average")
    ax[2].plot(sizes, [100 * np.min(r) for r in correct], "s--", color="#c2571a", label="worst case")
    ax[2].axvline(1106, color="0.6", lw=0.8)
    ax[2].set(xlabel="trials in each arm", ylabel="right explanation named (%)", ylim=(0, 102))
    ax[2].legend(fontsize=8, loc="lower right")
    ax[2].set_title("How well the six arms tell them apart", fontsize=10)
    savefig(fig, __file__)
    return match


if __name__ == "__main__":
    main(quick=quick_flag())
