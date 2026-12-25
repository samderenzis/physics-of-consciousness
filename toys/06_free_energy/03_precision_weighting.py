"""Level 3 - precision weighting: how much a percept follows the senses.
Status: [Contested] (labels as in the README's label table).

Linear-Gaussian case: prior mu_p with precision pi_p, sensory sample u with
precision pi_u. Free-energy minimisation gives the percept
    mu = (pi_p mu_p + pi_u u) / (pi_p + pi_u),
so the sensory weight is pi_u / (pi_p + pi_u). The toy sweeps the ratio
pi_u / pi_p and also simulates the noisy-gradient version to show the same
result. In predictive-processing accounts, attention is the setting of pi_u,
and altered precision has been proposed for hallucination-like states
(strong priors, weak sensory precision).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def descend(mu_p, pi_p, u, pi_u, steps=2000, dt=0.01):
    mu = mu_p
    for _ in range(steps):
        mu += dt * (pi_p * (mu_p - mu) + pi_u * (u - mu))
    return mu


def main(quick=False):
    gen = rng(22)
    mu_p, u = 0.0, 1.0
    ratios = np.logspace(-2, 2, 9 if quick else 25)
    w_exact = ratios / (1 + ratios)
    w_sim = np.array([descend(mu_p, 1.0, u, r, steps=4000) for r in ratios])
    for r, a, b in zip(ratios[::2], w_exact[::2], w_sim[::2]):
        print(f"pi_u/pi_p = {r:8.3f}: sensory weight exact {a:.3f}, descent {b:.3f}")
    # perceived value of a noisy stimulus under weak vs strong sensory precision
    true = 1.0
    samples = true + gen.normal(0, 0.5, size=500 if quick else 5000)
    for r, label in [(0.1, "weak sensory precision (prior dominates)"), (10.0, "strong sensory precision")]:
        perc = (0 * 1.0 + r * samples) / (1.0 + r)
        print(f"{label:42s}: mean percept {perc.mean():.2f}, spread {perc.std():.2f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.semilogx(ratios, w_exact, label="exact")
    ax.semilogx(ratios, w_sim, "o", label="gradient descent on F")
    ax.set(xlabel="sensory / prior precision", ylabel="weight on the senses", title="Precision weighting")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
