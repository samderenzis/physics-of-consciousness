"""Level 2 - Graziano's attention schema: awareness as a model of attention.
Status: [Contested] (labels as in the README's label table).

An agent chooses where to attend; attention multiplies signal gain at the
attended location. Separately it keeps an attention schema, a cheap,
delayed model of where its attention is, and reports "I am aware of X"
from the schema, not from attention itself. Three conditions:
  * visible cue: attention and schema both go to the target;
  * masked (subliminal) cue: attention is captured but the schema is not
    updated, so performance improves without reported awareness;
  * schema lesion: no reports, but attention still works.
A salient distractor captures attention on 35 % of trials. The schema's job
in the theory is control: when it registers the cue it notices the drift
and restores attention. So attention without awareness still helps, but is
worse controlled. Both effects are reported in the literature (Kentridge et
al. 2008; Webb, Kean & Graziano 2016), and the theory predicts them.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def run(condition, gen, n):
    target = gen.integers(0, 4, size=n)
    cue_valid = gen.random(n) < 0.8
    cue = np.where(cue_valid, target, (target + gen.integers(1, 4, size=n)) % 4)
    attn = cue.copy()                                # attention follows the cue in all conditions
    distractor = (target + gen.integers(1, 4, size=n)) % 4
    captured = gen.random(n) < 0.35                   # a salient distractor pulls attention away
    attn = np.where(captured, distractor, attn)
    if condition == "visible":
        schema = cue.copy()
        # the schema notices attention has drifted from the cue and pulls it back (control)
        fix = captured & (gen.random(n) < 0.9)
        attn = np.where(fix, cue, attn)
    elif condition == "masked":
        schema = np.full(n, -1)                       # schema never registers the cue
    else:
        schema = np.full(n, -2)                       # no schema at all
    gain = np.where(attn == target, 2.0, 1.0)
    correct = gen.random(n) < 0.5 + 0.45 * (1 - np.exp(-0.8 * gain))
    aware = schema == target
    return correct.mean(), aware.mean()


def main(quick=False):
    gen = rng(62)
    n = 5000 if quick else 50000
    base, _ = run("lesion", gen, n)
    res = {}
    for cond in ["visible", "masked", "lesion"]:
        res[cond] = run(cond, gen, n)
        print(f"{cond:8s}: discrimination accuracy {res[cond][0]:.3f}, reports awareness of target on "
              f"{res[cond][1]*100:4.1f}% of trials")
    gen2 = rng(63)
    no_attn = np.mean(gen2.random(n) < 0.5 + 0.45 * (1 - np.exp(-0.8)))
    print(f"no attention benefit at all would give accuracy {no_attn:.3f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    x = np.arange(3)
    ax.bar(x - 0.2, [res[c][0] for c in res], 0.4, label="accuracy")
    ax.bar(x + 0.2, [res[c][1] for c in res], 0.4, label="reported awareness")
    ax.set(xticks=x, xticklabels=list(res), ylim=(0, 1), title="Attention with and without awareness")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
