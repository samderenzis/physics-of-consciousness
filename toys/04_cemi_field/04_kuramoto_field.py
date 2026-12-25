"""Level 4 - a population locked by its own mean field: the Kuramoto transition.
Status: [Established] (labels as in the README's label table).

N oscillators with natural frequencies omega_i ~ Normal(0, sigma) feel only
the population's mean field r e^{i psi} (a stand-in for the summed EM field):
    d theta_i / dt = omega_i + K r sin(psi - theta_i)
Above a critical coupling K_c = 2 / (pi g(0)) = 2 sigma sqrt(2 pi) / pi the
field self-organises and r rises continuously from zero (r ~ sqrt(K - K_c)).
In CEMI terms, a coherent field (and so conscious content) grows once field
coupling crosses a threshold: a continuous switch, not a jump.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def order_param(K, omega, gen, steps=3000, dt=0.02):
    theta = gen.uniform(0, 2 * np.pi, omega.size)
    rs = []
    for k in range(steps):
        z = np.exp(1j * theta).mean()
        theta += dt * (omega + K * abs(z) * np.sin(np.angle(z) - theta))
        if k > steps // 2:
            rs.append(abs(z))
    return float(np.mean(rs))


def main(quick=False):
    gen = rng(11)
    sigma = 1.0
    omega = gen.normal(0, sigma, 400 if quick else 2000)
    kc = 2 * sigma * np.sqrt(2 * np.pi) / np.pi
    Ks = np.linspace(0, 3 * kc, 12 if quick else 25)
    rs = [order_param(K, omega, gen, steps=1500 if quick else 3000) for K in Ks]
    print(f"theory K_c = {kc:.3f}")
    for K, r in list(zip(Ks, rs))[::3]:
        print(f"K = {K:5.2f}: coherence r = {r:.3f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(Ks, rs, "o-")
    ax.axvline(kc, ls="--", color="gray", label="K_c")
    ax.set(xlabel="field coupling K", ylabel="field coherence r", title="Mean-field synchrony transition")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
