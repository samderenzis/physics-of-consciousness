"""Level 1 - the proposed "throat" geometry and its link to the log-polar map.
Status: [Proposed here] (labels as in the README's label table).

PROPOSED FRAMEWORK (section 15): the experiential space near the tunnel is a
2D surface with metric
    ds^2 = d rho^2 + R(rho)^2 d theta^2,   R(rho) = sqrt(rho^2 + b^2),
the spatial slice of an Ellis-Morris-Thorne throat of radius b. Embedded in
3D it is the catenoid-like surface z = b asinh(rho / b). Far from the
throat it is flat; at rho = 0 the circumference is minimal, 2 pi b. A
uniform cylinder (R = b) is conformally the punctured plane via
w = rho / b + i theta -> z = exp(w): exactly the complex-log map that
turns cortical stripes into tunnels (toy 14/01). The toy prints
circumference and embedding height and checks the conformal identity.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def R(rho, b):
    return np.sqrt(rho**2 + b**2)


def main(quick=False):
    b = 1.0
    rho = np.linspace(-5, 5, 401)
    z = b * np.arcsinh(rho / b)
    for r in [0, 0.5, 1, 2, 5]:
        print(f"rho = {r:3.1f}: circumference {2*np.pi*R(r, b):6.2f} (flat plane at same radius would be {2*np.pi*abs(r):6.2f}),"
              f" embedding height {b*np.arcsinh(r/b):.3f}")
    # conformal check: cylinder metric d rho^2 + b^2 d theta^2 equals |dz|^2 / |z|^2 * b^2 for z = exp(rho/b + i theta)
    w = 0.7 + 0.3j
    dw = 1e-6 * (1 + 2j)
    zz = np.exp(w)
    ratio = abs(np.exp(w + dw) - zz)**2 / abs(zz)**2 / abs(dw)**2
    print(f"conformal factor check |dz|^2 / (|z|^2 |dw|^2) = {ratio:.6f} (exactly 1 for the log map)")
    fig = plt.figure(figsize=(11, 4.5))
    ax = fig.add_subplot(1, 2, 1, projection="3d")
    th = np.linspace(0, 2 * np.pi, 60)
    RR, TT = np.meshgrid(rho, th)
    ax.plot_surface(R(RR, b) * np.cos(TT), R(RR, b) * np.sin(TT), b * np.arcsinh(RR / b), alpha=0.6, cmap="viridis")
    ax.set(title="Proposed throat (embedding)", xticks=[], yticks=[], zticks=[])
    ax2 = fig.add_subplot(1, 2, 2)
    ax2.plot(rho, 2 * np.pi * R(rho, b), label="throat circumference")
    ax2.plot(rho, 2 * np.pi * np.abs(rho), "--", label="flat plane")
    ax2.set(xlabel="rho", ylabel="circumference", title="Minimal circle at the throat")
    ax2.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
