"""Level 4 - perceptual reality monitoring: a discriminator for real versus imagined signals.
Status: [Contested] (labels as in the README's label table).

Lau's perceptual reality monitoring (PRM) view: sensory cortex is active both
when we perceive and when we imagine or remember, so the brain needs a
higher-order discriminator that tags a sensory signal as "real, present now".
A signal is conscious as perception when it is so tagged. Here each trial's
sensory signal carries a source feature f: external input gives f ~ N(1, 0.8),
self-generated imagery gives f ~ N(0, 0.8), and an empty trial gives
f ~ N(-1, 0.8). The monitor says "real" when f > c. Lowering c (a laxer
criterion, as PRM proposes for some psychoses) turns imagery into reported
perception: hallucination. Raising it makes real stimuli feel unreal.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402
from _sdt import norm_cdf  # noqa: E402

SD = 0.8
MEANS = {"external": 1.0, "imagined": 0.0, "empty": -1.0}


def p_real(source, c):
    return 1 - norm_cdf((c - MEANS[source]) / SD)


def main(quick=False):
    cs = np.linspace(-1.5, 2.0, 141)
    g = rng(2504)
    n = 5000 if quick else 50000
    f = g.normal(MEANS["imagined"], SD, n)
    print(f"Monte Carlo check at c = 0.5: imagery called real {np.mean(f > 0.5):.3f} "
          f"(analytic {float(p_real('imagined', 0.5)):.3f})")
    for c in [1.0, 0.5, 0.0, -0.5]:
        print(f"criterion c = {c:+.1f}: real stimuli tagged real {float(p_real('external', c)):.2f}, "
              f"imagery tagged real (hallucination) {float(p_real('imagined', c)):.2f}, "
              f"empty trials tagged real {float(p_real('empty', c)):.2f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    for s, st in [("external", "-"), ("imagined", "--"), ("empty", ":")]:
        ax.plot(cs, p_real(s, cs), st, label=f"P('real' | {s})")
    ax.axvline(0.5, color="gray", lw=0.8)
    ax.set(xlabel="reality criterion c (lower = laxer)", ylabel="probability tagged as real",
           title="Reality monitoring: a lax criterion turns imagery into perception")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
