"""Level 2 - perception as gradient descent on free energy (Bogacz 2017 example).
Status: [Established] (labels as in the README's label table).

An animal infers the size v of a food item from light intensity u.
Generative model: prior v ~ N(v_p, S_p), likelihood u ~ N(g(v), S_u), g(v) = v^2.
With v_p = 3, S_p = 1, u = 2, S_u = 1 (Bogacz's numbers), the toy:
  * computes the exact posterior on a grid (its mode),
  * runs the neural update dphi/dt = (v_p - phi)/S_p + (u - g(phi)) g'(phi)/S_u,
    whose fixed point is that mode, and
  * runs the prediction-error network version with eps_p and eps_u nodes.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

VP, SP, U, SU = 3.0, 1.0, 2.0, 1.0


def g(v):
    return v**2


def dg(v):
    return 2 * v


# measured reductions in mismatch negativity under ketamine (Umbricht et al. 2000)
MMN_DROPS = {"MMN to pitch": 0.27, "MMN to duration": 0.21}


def settle(su_factor, steps=4000, dt=0.01):
    """Steady state of the error network with the sensory variance scaled."""
    su = SU * su_factor
    phi, ep, eu = VP, 0.0, 0.0
    for _ in range(steps):
        phi += dt * (-ep + eu * dg(phi))
        ep += dt * (phi - VP - SP * ep)
        eu += dt * (U - g(phi) - su * eu)
    return phi, eu


def factor_for_drop(drop, lo=1.0, hi=1e4):
    """Sensory-variance factor that cuts the sensory error unit by `drop`."""
    base = abs(settle(1.0)[1])
    target = base * (1.0 - drop)
    for _ in range(80):
        mid = np.sqrt(lo * hi)
        if abs(settle(mid)[1]) > target:
            lo = mid
        else:
            hi = mid
    return np.sqrt(lo * hi)


def precision_block():
    base_phi, base_eu = settle(1.0)
    print()
    print("what a measured drop in prediction error costs the model's precision")
    print("  baseline: estimate %.3f, sensory error unit %.4f" % (base_phi, abs(base_eu)))
    for name, drop in MMN_DROPS.items():
        k = factor_for_drop(drop)
        phi, eu = settle(k)
        print("  %-16s measured drop %4.0f %% -> sensory variance x%.2f, "
              "estimate moves %.3f -> %.3f"
              % (name, drop * 100, k, base_phi, phi))
        assert abs(abs(eu) / abs(base_eu) - (1.0 - drop)) < 0.02, \
            "the solved factor must reproduce the measured drop"
    k27 = factor_for_drop(0.27)
    k21 = factor_for_drop(0.21)
    assert k27 > k21 > 1.0, "a larger drop needs a larger variance"
    print("  so in this model the larger drop is equivalent to a sensory precision")
    print("  %.0f %% lower than baseline, and the estimate slides toward the prior."
          % ((1.0 - 1.0 / k27) * 100))


def main(quick=False):
    v = np.linspace(0.01, 5, 5000)
    logpost = -(v - VP)**2 / (2 * SP) - (U - g(v))**2 / (2 * SU)
    post = np.exp(logpost - logpost.max())
    post /= np.trapezoid(post, v)
    mode = v[np.argmax(post)]
    dt, T = 0.01, 10.0
    phi, path = VP, []
    for _ in range(int(T / dt)):
        phi += dt * ((VP - phi) / SP + (U - g(phi)) * dg(phi) / SU)
        path.append(phi)
    # prediction-error network (Bogacz section 2.3)
    phi2, ep, eu, path2 = VP, 0.0, 0.0, []
    for _ in range(int(T / dt)):
        phi2 += dt * (-ep + eu * dg(phi2))
        ep += dt * (phi2 - VP - SP * ep)
        eu += dt * (U - g(phi2) - SU * eu)
        path2.append(phi2)
    print(f"posterior mode (grid)              = {mode:.3f}")
    print(f"gradient-descent estimate          = {path[-1]:.3f}")
    print(f"prediction-error network estimate  = {path2[-1]:.3f}")
    precision_block()
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    ax[0].plot(v, post)
    ax[0].axvline(mode, color="k", ls=":")
    ax[0].set(xlabel="food size v", ylabel="p(v | u)", title="Exact posterior")
    t = np.arange(len(path)) * dt
    ax[1].plot(t, path, label="gradient on F")
    ax[1].plot(t, path2, "--", label="prediction-error nodes")
    ax[1].axhline(mode, color="k", ls=":")
    ax[1].set(xlabel="time", ylabel="estimate phi", title="Neural inference converges to the mode")
    ax[1].legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
