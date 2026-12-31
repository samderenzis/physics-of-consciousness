"""Level 1 - A steer that never pushes: what energy, momentum, a resting system and a driven one each see.
Status: [Proposed here] The mechanics is textbook; reading it as a way a mind could act is ours, after Lodge and others in 1891.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from _common import np, plt, savefig, quick_flag, rng, toy_title  # noqa: E402

BLUE, ORANGE, GREY = "#2a6f97", "#d1662b", "#8a8a8a"
N = 6


def pattern(r):
    """1 when all N dots sit on a unit ring about their common centre, near 0 if even one strays."""
    d = np.linalg.norm(r - r.mean(0), axis=1)
    return np.exp(-((d - 1.0) ** 2).sum() / (2 * 0.35 ** 2))


def vector_potential(x, g):
    """A(x), so that the added term is A.v = g Q sum over pairs of (r_ij cross v_ij)/2."""
    r = x.reshape(N, 2)
    c = r - r.mean(0)                         # sum over pairs of r_ij x v_ij = N sum c_i x v_i
    return g * pattern(r) * 0.5 * N * np.stack([-c[:, 1], c[:, 0]], 1).ravel()


def forces(x, v, g, push):
    r = x.reshape(N, 2)
    f = -0.6 * N * (r - r.mean(0)).ravel()    # springs between every pair
    d = r[:, None] - r[None]
    dist = np.linalg.norm(d, axis=2) + np.eye(N)
    f = f + (1.2 * d / dist[:, :, None] ** 3).sum(1).ravel()
    if g:
        h = 1e-5
        J = np.stack([(vector_potential(x + h * e, g) - vector_potential(x - h * e, g)) / (2 * h) for e in np.eye(2 * N)])
        f = f + (J - J.T) @ v                 # sideways: v.(J - J^T)v = 0
    if push:
        f = f.copy()
        f[0] += push * pattern(r)             # an outside shove on one dot whenever the pattern forms
    return f


def energy(x, v):
    r = x.reshape(N, 2)
    d = np.linalg.norm(r[:, None] - r[None], axis=2)[np.triu_indices(N, 1)]
    return 0.5 * (v ** 2).sum() + 0.5 * 0.6 * (d ** 2).sum() + (1.2 / d).sum()


def fly(x, v, g, push, steps, dt):
    out = [(x, energy(x, v), v.reshape(N, 2).sum(0))]
    for _ in range(steps):
        k1x, k1v = v, forces(x, v, g, push)
        k2x, k2v = v + dt / 2 * k1v, forces(x + dt / 2 * k1x, v + dt / 2 * k1v, g, push)
        k3x, k3v = v + dt / 2 * k2v, forces(x + dt / 2 * k2x, v + dt / 2 * k2v, g, push)
        k4x, k4v = v + dt * k3v, forces(x + dt * k3x, v + dt * k3v, g, push)
        x = x + dt / 6 * (k1x + 2 * k2x + 2 * k3x + k4x)
        v = v + dt / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
        out.append((x, energy(x, v), v.reshape(N, 2).sum(0)))
    return np.array([o[0] for o in out]), np.array([o[1] for o in out]), np.array([o[2] for o in out])


def tiny(x):
    """Rounding error is not a result, and it differs between computers."""
    return "below 1e-7" if x < 1e-7 else f"{x:.1e}"


def main(quick=False):
    print(toy_title(__file__))
    r = rng(1)
    a = np.arange(N) * 2 * np.pi / N
    x0 = np.stack([np.cos(a), np.sin(a)], 1).ravel() + 0.05 * r.standard_normal(2 * N)
    v0 = 0.35 * r.standard_normal((N, 2))
    v0 = (v0 - v0.mean(0)).ravel()
    steps, dt = (400, 0.02) if quick else (1500, 0.01)
    t = np.arange(steps + 1) * dt
    plain, steer, shove = (fly(x0, v0, g, p, steps, dt) for g, p in ((0, 0), (0.25, 0), (0, 0.5)))
    for name, run in (("left alone", plain), ("steered", steer), ("pushed", shove)):
        gap = np.linalg.norm((run[0] - plain[0]).reshape(-1, N, 2), axis=2).mean(1)
        print(f"  {name}: largest energy change {tiny(np.abs(run[1] / run[1][0] - 1).max())} of the total, "
              f"largest momentum change {tiny(np.linalg.norm(run[2] - run[2][0], axis=1).max())}, dots end {gap[-1]:.2f} from where they would be")
    moved = x0.copy()
    moved[:2] += 1.2
    print(f"  the whole pattern scores {pattern(x0.reshape(N, 2)):.2f}; move one dot of six and it scores {pattern(moved.reshape(N, 2)):.4f}")

    # a small electrical network: ten places, each leaks, steer = lossless one-way pairs (gyrators)
    n = 10
    K = np.triu(r.choice([-1.0, 1.0], (n, n)), 1)
    K = K - K.T
    from scipy.linalg import solve_continuous_lyapunov, expm
    ks = np.linspace(0, 0.3, 13)
    rest, driven, oneway, heat = [], [], [], []
    drive = np.zeros(n)
    drive[0] = 1.0
    base = drive.copy()
    for k in ks:
        A = np.eye(n) + k * K
        C = solve_continuous_lyapunov(A, 2 * np.eye(n))
        rest.append(np.abs(C - np.eye(n)).max())
        V = np.linalg.solve(A, drive)
        driven.append(np.linalg.norm(V - base) / np.linalg.norm(base))
        L = expm(-0.5 * A) @ C
        oneway.append(np.abs(L - L.T).max())
        heat.append(((k * K) ** 2).sum())
        assert abs(drive @ V - V @ V) < 1e-9      # power in = power leaked, nothing left for the steer
    i1 = np.argmin(np.abs(ks - 0.1))
    print(f"  network at rest: largest change in any spread or link {tiny(max(rest))} at every steer strength")
    print(f"  network driven: response moves by {100 * driven[i1]:.0f} % at steer strength {ks[i1]:.2f} of the leak; energy used by the steer 0")
    print(f"  one-way-ness at rest: {oneway[i1]:.3f}; ordinary one-way links would pay {heat[i1]:.2f} kT per leak time for it")
    kT, qe, mK, DK, B = 1.380649e-23 * 310, 1.602e-19, 6.49e-26, 1.96e-9, 7.0
    bend = qe * B / mK * mK * DK / kT
    print(f"  a 7 T scanner steers a potassium ion sideways by {bend:.1e} of its drift; a 1 % steer would need {0.01 / bend * B:.1e} T")
    W = 2 * 0.01 ** 2 / 0.01 * kT * 1.5e14
    print(f"  heat ordinary one-way links would owe for a 1 % steer on 1.5e14 synapses: {W * 1e9:.0f} nW, {1 / W:.1e} times under a 1 W reading error")

    fig, ax = plt.subplots(1, 3, figsize=(13, 4.3))
    for run, c, lab in ((shove, ORANGE, "pushed"), (steer, BLUE, "steered")):
        ax[0].plot(t, 100 * (run[1] / run[1][0] - 1), color=c, lw=2, label=lab)
    ax[0].set(title="Energy: a push shows up, a steer doesn't", xlabel="time", ylabel="change in total energy (%)")
    ax[0].legend(frameon=False)
    for i in range(N):
        ax[1].plot(plain[0][:, 2 * i], plain[0][:, 2 * i + 1], color=GREY, lw=1, label="left alone" if i == 0 else None)
        ax[1].plot(steer[0][:, 2 * i], steer[0][:, 2 * i + 1], color=BLUE, lw=1.4, label="steered" if i == 0 else None)
        ax[1].plot(x0[2 * i], x0[2 * i + 1], "ko", ms=4)
    ax[1].set(title="Yet the paths are quite different", aspect="equal", xticks=[], yticks=[])
    ax[1].legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, 0.0), ncol=2)
    ax[2].plot(ks * 100, 100 * np.array(driven), color=BLUE, lw=2, label="when driven")
    ax[2].plot(ks * 100, 100 * np.array(rest), color=GREY, lw=2, label="at rest")
    ax[2].set(title="It shows only in something kept running", xlabel="steer strength (% of the leak)", ylabel="change in what you'd measure (%)")
    ax[2].legend(frameon=False)
    for q in ax:
        q.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
