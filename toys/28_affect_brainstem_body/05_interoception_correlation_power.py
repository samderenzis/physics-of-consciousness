"""Level 5 - sample size for linking interoceptive accuracy to felt emotion.
Status: [Proposed here] (labels as in the README's label table).

Affect theories predict that people who track their own body more accurately
feel emotions more intensely or label them more finely. Heartbeat-tracking
scores are noisy (Garfinkel et al. 2015 separate accuracy, sensibility and
awareness), and an unreliable measure shrinks any true correlation: the
observed r is the true r times sqrt(rel_x * rel_y). The toy gives the sample
size for 80 % power (two-sided alpha 0.05) using the Fisher z transform,
n = ((z_a + z_b) / atanh(r_obs))^2 + 3, and checks one cell by simulation.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402
from _sdt import norm_ppf  # noqa: E402

ZA, ZB = norm_ppf(0.975), norm_ppf(0.80)


def n_needed(r_true, rel_x, rel_y):
    r_obs = r_true * np.sqrt(rel_x * rel_y)
    return int(np.ceil(((ZA + ZB) / np.arctanh(r_obs)) ** 2 + 3))


def main(quick=False):
    for rel_x in [0.9, 0.7, 0.5]:
        cells = [n_needed(r, rel_x, 0.8) for r in (0.2, 0.3, 0.4)]
        print(f"heartbeat-measure reliability {rel_x}: participants needed for true r 0.2, 0.3, 0.4 "
              f"= {cells[0]}, {cells[1]}, {cells[2]} (emotion-measure reliability 0.8)")
    g = rng(2805)
    r, rx, ry = 0.3, 0.5, 0.8
    n = n_needed(r, rx, ry)
    sims = 300 if quick else 3000
    hit = 0
    for _ in range(sims):
        tx = g.normal(size=n)
        ty = r * tx + np.sqrt(1 - r**2) * g.normal(size=n)
        x = np.sqrt(rx) * tx + np.sqrt(1 - rx) * g.normal(size=n)
        y = np.sqrt(ry) * ty + np.sqrt(1 - ry) * g.normal(size=n)
        ro = np.corrcoef(x, y)[0, 1]
        hit += abs(np.arctanh(ro)) * np.sqrt(n - 3) > ZA
    print(f"check by simulation at true r 0.3, reliabilities 0.5 and 0.8, n = {n}: power {hit / sims:.2f}")
    rr = np.linspace(0.15, 0.5, 50)
    fig, ax = plt.subplots(figsize=(6.5, 4))
    for rel_x in [0.9, 0.7, 0.5]:
        ax.plot(rr, [n_needed(r_, rel_x, 0.8) for r_ in rr], label=f"reliability {rel_x}")
    ax.set_yscale("log")
    ax.set(xlabel="true correlation", ylabel="participants for 80 % power",
           title="Unreliable heartbeat measures need far larger samples")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
