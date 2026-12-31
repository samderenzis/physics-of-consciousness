"""Level 5 - seeing only one face: when hidden properties can be recovered, and when never.
Status: [Established] (labels as in the README's label table).

Suppose a self-report reads out only one coordinate of something with more
degrees of freedom. Two cases are opposite.

Coupled hidden properties leave traces. The toy runs the Lorenz system
(three coupled variables) and records only x, as a report would. By the
method of delays (Takens 1981) the history of x alone holds the hidden
variables: the false-nearest-neighbour test (Kennel, Brown and Abarbanel
1992) finds that x needs 3 delay coordinates, revealing two hidden degrees
of freedom it never measured directly. A control signal that really is one
variable (a noisy 1-D map observed fully) needs only 1.

Idle hidden properties leave none. The toy then attaches an "intrinsic
label" to every node of a network whose dynamics depend only on the links
(the Russellian picture: physics records structure and relations). It runs
the same dynamics under two different labellings and checks that every
observable agrees to machine precision. Any property that changes an
observable is by that fact part of the structure; one that changes none
cannot be detected, and cannot be shown absent.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402


def lorenz(n, dt=0.01, s=10.0, r=28.0, b=8 / 3, skip=1000):
    def f(v):
        x, y, z = v
        return np.array([s * (y - x), x * (r - z) - y, x * y - b * z])
    v = np.array([1.0, 1.0, 1.0])
    out = np.empty((n, 3))
    for i in range(n + skip):
        k1 = f(v)
        k2 = f(v + dt / 2 * k1)
        k3 = f(v + dt / 2 * k2)
        k4 = f(v + dt * k3)
        v = v + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if i >= skip:
            out[i - skip] = v
    return out


def embed(x, m, tau):
    n = len(x) - (m - 1) * tau
    return np.stack([x[i * tau:i * tau + n] for i in range(m)], axis=1)


def fnn_fraction(x, m, tau, rtol=15.0, step=3):
    """Fraction of nearest neighbours in m dimensions that fly apart in m+1."""
    E1 = embed(x, m + 1, tau)
    E = E1[:, :m]
    idx = np.arange(0, len(E), step)
    P = E[idx]
    d2 = ((P[:, None, :] - P[None, :, :]) ** 2).sum(-1)
    np.fill_diagonal(d2, np.inf)
    # exclude temporal neighbours
    t = idx
    d2[np.abs(t[:, None] - t[None, :]) < 10] = np.inf
    nn = d2.argmin(1)
    dm = np.sqrt(d2[np.arange(len(P)), nn])
    extra = np.abs(E1[idx, m] - E1[idx[nn], m])
    return np.mean(extra / np.maximum(dm, 1e-12) > rtol)


def network_observables(adj, labels, steps=200, seed=7):
    """Linear-threshold dynamics that use only the links; labels are carried along unused."""
    g = np.random.default_rng(seed)
    state = g.random(adj.shape[0])
    for _ in range(steps):
        state = np.tanh(adj @ state)
    _ = labels  # the intrinsic property: attached to each node, read by nothing
    return np.array([state.mean(), state.var(), np.abs(np.fft.rfft(state))[1:6].sum()])



# Ten things already in physics that have been proposed, here or elsewhere, as
# what consciousness might turn out to be. Each is scored on one question: does
# identifying consciousness with it add a prediction, or only a name? A
# reinterpretation that changes no expectation is not wrong, it is idle, and
# telling the two apart is the only discipline available here.
INVENTORY = (
    ("the measurement step", True,
     "an added coupling to Phi is bounded by the collapse measurements, so it predicts"),
    ("Born-rule randomness", True,
     "any extra interference term is bounded at a hundredth of the two-path one, so a claim here is testable"),
    ("the arrow of time", False,
     "entropy production is already what it is; naming it experience changes no expectation"),
    ("the moving now", False,
     "causal-set growth gives a becoming, but nothing differs from a block description"),
    ("entanglement and contextuality", False,
     "no-signalling means a reinterpretation adds nothing an experiment could see"),
    ("vacuum fluctuations", True,
     "Keppler's zero-point-field proposal states a condition that could fail, though no"
     " laboratory bound pins it"),
    ("symmetry breaking", False,
     "it explains structure appearing in stages and says nothing about experience"),
    ("the dark sector", False,
     "its couplings are gravitational, so it cannot distinguish a brain from its atoms"),
    ("information and negentropy", True,
     "the Landauer cost makes any information-moving claim pay an energy bill, which binds"),
    ("criticality", True,
     "avalanche exponents differ between states, so a claim tied to them can fail"),
)


def already_in_the_inventory_block():
    """Score ten things already in physics by whether the identification predicts."""
    print()
    print("consciousness as something already in physics, scored by whether it predicts")
    predicts = [row for row in INVENTORY if row[1]]
    idle = [row for row in INVENTORY if not row[1]]
    print(f"    {len(predicts)} of {len(INVENTORY)} add a prediction:")
    for name, _, why in predicts:
        print(f"        {name}: {why}")
    print(f"    {len(idle)} of {len(INVENTORY)} add a name only:")
    for name, _, why in idle:
        print(f"        {name}: {why}")
    print("    four of the five that predict do so for the same reason: each already carries a")
    print("    measured bound, so an identification inherits the bound and can be wrong")
    print("    the five that do not are not refuted, they are idle, which is a different fault")
    return len(predicts)


def main(quick=False):
    n = 2500 if quick else 4000
    traj = lorenz(n)
    x = traj[:, 0]
    tau = 10
    print("Report sees only x of the 3-variable Lorenz system; false-nearest-neighbour fractions:")
    fr = [fnn_fraction(x, m, tau) for m in (1, 2, 3, 4)]
    for m, f in zip((1, 2, 3, 4), fr):
        print(f"  {m} delay coordinate(s): {100 * f:5.1f} % false neighbours")
    m_needed = next(m for m, f in zip((1, 2, 3, 4), fr) if f < 0.01)
    print(f"  -> x needs {m_needed} coordinates: {m_needed - 1} hidden degrees of freedom are recoverable")
    g = rng(2405)
    u = np.empty(n)
    u[0] = 0.3
    for i in range(1, n):
        u[i] = 3.9 * u[i - 1] * (1 - u[i - 1])
    fr1 = [fnn_fraction(u, m, 1) for m in (1, 2)]
    print(f"Control, a 1-variable map seen in full: {100 * fr1[0]:.1f} % false neighbours with 1 coordinate")

    N = 40
    adj = (g.random((N, N)) < 0.1) * g.normal(0, 0.6, (N, N))
    labels_a = g.integers(0, 1000, N)
    labels_b = g.permutation(1000)[:N]
    oa = network_observables(adj, labels_a)
    ob = network_observables(adj, labels_b)
    print(f"Same network, two different intrinsic labellings: largest difference in any observable "
          f"{np.abs(oa - ob).max():.1e}")

    fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
    ax[0].plot([1, 2, 3, 4], 100 * np.array(fr), "o-", label="Lorenz, x only")
    ax[0].plot([1, 2], 100 * np.array(fr1), "s-", label="1-variable map")
    ax[0].set(xlabel="delay coordinates", ylabel="% false neighbours", title="Hidden but coupled: recoverable")
    ax[0].legend(fontsize=7)
    E = embed(x, 3, tau)
    ax[1].plot(E[:, 0], E[:, 1], lw=0.3)
    ax[1].set(xlabel="x(t)", ylabel="x(t + tau)", title="The hidden attractor rebuilt from x alone")
    predicts = already_in_the_inventory_block()
    print(f"    so {predicts} of ten identifications can be wrong, which is the test")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
