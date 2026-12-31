"""Level 4 - separating level (awareness) from content in one simulated network.
Status: [Contested] (labels as in the README's label table).

A sensory layer feeds a recurrent "global" layer of 20 units,
    x_{t+1} = tanh(g J x_t + beta * s_t + sigma * noise),
with g the global gain (arousal), beta the sensory drive into the global
layer and sigma internal noise. Two numbers are measured:
  * level   = mean absolute correlation among global units (how integrated
              and active the global state is);
  * content = accuracy decoding which of two stimuli was shown from the
              global layer (and, separately, from the sensory layer).
States are set by (g, beta, sigma) to mimic wakefulness, dreaming, deep
sleep, anaesthesia, "minimal phenomenal experience" (high level, almost no
content; Metzinger 2020) and blindsight (stimulus decodable from the
sensory layer, not the global one). The mapping of states to parameters is
illustrative; the point is that level and content are separable axes.
"Content" here means information about the external stimulus, so a dream's
rich internal content is invisible to this measure.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402

STATES = {
    "awake":        (1.2, 0.8, 0.3, 1.0),
    "dreaming":     (1.2, 0.05, 0.6, 1.0),
    "deep sleep":   (0.3, 0.05, 0.3, 1.0),
    "anaesthesia":  (0.05, 0.02, 0.3, 1.0),
    "MPE":          (1.6, 0.0, 0.05, 1.0),
    "blindsight":   (1.2, 0.0, 0.3, 1.0),
}


def simulate(g, beta, sigma, sens_gain, gen, trials, N=20, T=60):
    J = gen.normal(size=(N, N)) / np.sqrt(N)
    J = (J + J.T) / 2
    patterns = gen.choice([-1.0, 1.0], size=(2, N))
    labels = gen.integers(0, 2, size=trials)
    x = gen.normal(0, 0.1, size=(trials, N))
    acc_x = []
    for t in range(T):
        s = sens_gain * patterns[labels] + 0.8 * gen.normal(size=(trials, N))
        x = np.tanh(g * x @ J.T + beta * s + sigma * gen.normal(size=(trials, N)))
        if t > T // 2:
            acc_x.append(x.copy())
    X = acc_x[-1]                     # one snapshot of the global state
    C = np.corrcoef(np.concatenate(acc_x).T)
    level = np.mean(np.abs(C[np.triu_indices(N, 1)]))
    def decode(Z):
        half = trials // 2
        m0 = Z[:half][labels[:half] == 0].mean(0)
        m1 = Z[:half][labels[:half] == 1].mean(0)
        pred = (np.linalg.norm(Z[half:] - m1, axis=1) < np.linalg.norm(Z[half:] - m0, axis=1)).astype(int)
        return np.mean(pred == labels[half:])
    S = sens_gain * patterns[labels] + 0.8 * gen.normal(size=(trials, N))
    return level, decode(X), decode(S)



# What showing a component invariant costs, stated in standard deviations
# rather than in units of any one measure. The study's verified figure for a
# measure that does separate the states is the complexity cutoff PCI* = 0.31,
# which separated a 150-person benchmark with an area under the ROC curve of
# 100 per cent (Casarotto et al. 2016, section 31). That fixes the separation
# but not the within-group spread, and the spread is what an equivalence
# margin has to be measured against, so the pricing below is parametric: it
# says what each margin costs in subjects, whatever the spread turns out to be.
MARGINS_IN_SD = (1.70, 0.85, 0.43, 0.28)
# Showing agreement takes two one-sided tests at 5 per cent, each with half of the 20 per
# cent miss rate, so 80 per cent power uses 1.645 and 1.2816. Until v1.10.1 this used the
# 1.96 and 0.84 of a test for a difference, which priced the wrong question about a tenth low.
Z_ALPHA, Z_POWER = 1.6449, 1.2816


def subjects_for_margin_sd(margin_sd):
    """Subjects an arm needed to show two states agree within this many SD."""
    return max(2, int(-(-2 * ((Z_ALPHA + Z_POWER) / margin_sd) ** 2 // 1)))


# Verified in the issues pass against the full text of Casarotto et al. 2016 (PMC5132045),
# Table 1: the individual maximum perturbational complexity index by condition, as median
# and range, with the number of subjects. Round 90 priced this test from figures taken
# from a search result and round 97 had to strip them out; these are read from the paper.
MEASURED = {
    'waking':    (0.53, 0.39, 0.70, 102),
    'dreaming':  (0.48, 0.36, 0.56, 8),
    'ketamine':  (0.43, 0.36, 0.52, 6),
    'midazolam': (0.30, 0.23, 0.31, 6),
    'propofol':  (0.26, 0.23, 0.31, 6),
    'NREM':      (0.25, 0.15, 0.31, 18),
    'xenon':     (0.23, 0.11, 0.31, 6),
}
CUTOFF = 0.31  # the paper's empirical PCI*, 100 per cent sensitivity and specificity


def spread_from_range(low, high, n):
    """Standard deviation estimated from a range, by the usual range-to-sigma divisor."""
    divisor = 2.534 if n <= 10 else (3.336 if n <= 20 else 5.015)
    return (high - low) / divisor


def measured_invariance_block():
    """Price the author's invariance claim against the measured distributions.

    The claim is that one component never varies and cannot be diminished, whatever the
    state. The index is the closest measured proxy for that component rather than for
    responsiveness, because it separates two states that are both behaviourally
    unresponsive: dreaming, where experience is reported on waking, and non-REM sleep,
    where none is. Returns the subjects an arm needed to show the component flat within a
    tenth of the waking-to-non-REM movement.
    """
    print('the complexity index by condition, from the paper\'s own Table 1:')
    for name, (med, low, high, n) in MEASURED.items():
        sd = spread_from_range(low, high, n)
        side = 'conscious' if med > CUTOFF else 'unconscious'
        print(f'  {name:10s} median {med:.2f}, range {low:.2f} to {high:.2f}, '
              f'n = {n:3d}, spread about {sd:.3f}  [{side} side of {CUTOFF}]')

    waking = MEASURED['waking'][0]
    nrem = MEASURED['NREM'][0]
    movement = waking - nrem
    dreaming = MEASURED['dreaming'][0]
    both_unresponsive = dreaming - nrem

    print()
    print(f'waking to non-REM sleep moves the index by {movement:.2f}')
    print(f'dreaming to non-REM sleep, both behaviourally unresponsive, moves it by '
          f'{both_unresponsive:.2f},')
    print('so the measure follows reported experience rather than responsiveness')

    sd = (spread_from_range(*MEASURED['waking'][1:]) + spread_from_range(*MEASURED['NREM'][1:])) / 2
    print(f'pooled spread of the two arms is about {sd:.3f} index units')
    for frac, words in ((0.5, 'half'), (0.25, 'a quarter'), (0.1, 'a tenth')):
        margin = movement * frac
        n = max(2, int(-(-2 * ((Z_ALPHA + Z_POWER) / (margin / sd)) ** 2 // 1)))
        print(f'  agreeing within {words} of that movement ({margin:.3f}) costs '
              f'{n} subjects an arm')
    tenth = movement * 0.1
    return max(2, int(-(-2 * ((Z_ALPHA + Z_POWER) / (tenth / sd)) ** 2 // 1)))


def invariance_block(pts):
    """Price the author's claim that one component never varies at all."""
    print()
    print("the author's claim that one component never changes, priced as a test")
    levels = [lev for lev, _ in pts.values()]
    contents = [c for _, c in pts.values()]
    print(f"    across the six simulated states the level axis spans "
          f"{min(levels):.2f} to {max(levels):.2f} and the content axis "
          f"{min(contents):.2f} to {max(contents):.2f},")
    print("    so in this model both axes move and neither is the invariant one")
    print("    showing a second component flat needs an equivalence margin, since failing")
    print("    to find a difference shows nothing; in standard deviations of that measure:")
    for sd in MARGINS_IN_SD:
        print(f"        agreeing within {sd:.2f} SD: {subjects_for_margin_sd(sd)} subjects an arm")
    print("    the margin must be smaller than the separation the measure already achieves,")
    print("    and the published within-group spread was not verified at source here, so the")
    print("    cost is given per standard deviation rather than in the measure's own units")
    return subjects_for_margin_sd(0.85)

def main(quick=False):
    trials = 200 if quick else 1000
    pts = {}
    for name, (g, beta, sigma, sg) in STATES.items():
        lev, cg, cs = simulate(g, beta, sigma, sg, rng(64), trials)
        pts[name] = (lev, cg)
        print(f"{name:12s}: level {lev:.2f}, content in global layer {cg:.2f}, in sensory layer {cs:.2f}")
    fig, ax = plt.subplots(figsize=(6.5, 4.5))
    for name, (lev, cg) in pts.items():
        ax.plot(lev, cg, "o")
        ax.annotate(name, (lev, cg), textcoords="offset points", xytext=(5, 3))
    ax.set(xlabel="level (integration of global activity)", ylabel="content (decoding accuracy, global layer)",
           ylim=(0.4, 1.05), title="Awareness level versus content")
    cost = invariance_block(pts)
    print()
    measured_cost = measured_invariance_block()
    print()
    print(f'so the test needs {measured_cost} subjects an arm priced from '
          f'the measured distributions, against {cost} priced per '
          'standard deviation')
    print(f"    so the usable margin, within 0.85 SD, costs {cost} subjects an arm")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
