"""Level 4 - Bohm's pilot wave: definite trajectories guided by the wavefunction.
Status: [Contested] (labels as in the README's label table).

In Bohmian mechanics (Bohm 1952) a particle always has a position, moved by
    dx/dt = (hbar / m) Im( d_x psi / psi ).
For two Gaussian slits the toy evolves psi exactly (free Gaussians add),
integrates trajectories from initial positions sampled from |psi|^2, and
checks that the arrival distribution matches |psi|^2 at the screen
("equivariance"). Trajectories never cross the symmetry line. Bohm later
linked the guiding wave to an "implicate order" he thought might include
mind; that extension is philosophy, the trajectories are standard physics
with predictions identical to quantum mechanics.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402

HB, M = 1.0, 1.0
D, S0 = 5.0, 0.5


def psi(x, t):
    st = S0 * (1 + 1j * HB * t / (2 * M * S0**2))
    def g(x0):
        return np.exp(-(x - x0)**2 / (4 * S0 * st)) / np.sqrt(st)
    return g(-D / 2) + g(D / 2)


def velocity(x, t, h=1e-5):
    p = psi(x, t)
    dp = (psi(x + h, t) - psi(x - h, t)) / (2 * h)
    return HB / M * np.imag(dp / p)


def main(quick=False):
    gen = rng(74)
    n = 300 if quick else 2000
    x0 = np.concatenate([gen.normal(-D / 2, S0, n // 2), gen.normal(D / 2, S0, n // 2)])
    T, dt = 12.0, 0.01 if quick else 0.004
    xs = [x0.copy()]
    x = x0.copy()
    t = 0.0
    while t < T:
        k1 = velocity(x, t)
        k2 = velocity(x + dt / 2 * k1, t + dt / 2)
        k3 = velocity(x + dt / 2 * k2, t + dt / 2)
        k4 = velocity(x + dt * k3, t + dt)
        x = x + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t += dt
        xs.append(x.copy())
    grid = np.linspace(-40, 40, 2000)
    rho = np.abs(psi(grid, T))**2
    rho /= np.trapezoid(rho, grid)
    hist, edges = np.histogram(x, bins=60, range=(-40, 40), density=True)
    centers = (edges[1:] + edges[:-1]) / 2
    rho_c = np.interp(centers, grid, rho)
    mismatch = 0.5 * np.sum(np.abs(hist - rho_c)) * (edges[1] - edges[0])
    crossed = np.mean(np.sign(x0) != np.sign(x))
    print(f"total-variation distance between trajectory endpoints and |psi|^2: {mismatch:.3f}")
    print(f"fraction of trajectories that cross the symmetry axis: {crossed:.3f}")
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    tt = np.arange(len(xs)) * dt
    X = np.array(xs)
    for i in range(0, n, max(1, n // 60)):
        ax[0].plot(X[:, i], tt, "k", lw=0.3)
    ax[0].set(xlabel="x", ylabel="time", title="Bohmian trajectories through two slits")
    ax[1].bar(centers, hist, width=edges[1] - edges[0], alpha=0.5, label="trajectory endpoints")
    ax[1].plot(grid, rho, "r", label="|psi|^2")
    ax[1].set(xlabel="x at screen", title="Same statistics as quantum mechanics")
    ax[1].legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
