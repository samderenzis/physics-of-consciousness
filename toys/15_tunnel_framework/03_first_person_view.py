"""Level 3 - what the traveller sees: the exit's angular size and looming.
Status: [Proposed here] (labels as in the README's label table).

PROPOSED FRAMEWORK, postulates P4-P5: light from the far region reaches the
viewpoint along geodesics. A ray leaving the viewpoint at angle alpha to
the throat axis has Clairaut constant L = R(rho0) sin(alpha), and it reaches
the far side only if L < b. So the far region ("the light") fills a disc of
angular radius
    alpha(rho0) = arcsin( b / sqrt(rho0^2 + b^2) ),
surrounded by a ring of directions that wrap around the throat (the "tunnel
walls"). Approaching at constant speed, alpha grows slowly and then
quickly: the light rushes toward and around the traveller, the looming
profile reported in NDE tunnel accounts. The toy computes alpha(t), the
looming rate, and compares the shape with the cortical-wave account
(toy 14/02), where apparent ring speed grows exponentially.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def alpha(rho, b=1.0):
    return np.arcsin(b / np.sqrt(rho**2 + b**2))


def main(quick=False):
    v = 1.0                                       # throat radii per second (free parameter)
    t = np.linspace(0, 9.99, 400 if quick else 2000)
    rho = -10 + v * t                             # approach from rho = -10
    a = np.degrees(alpha(rho))
    da = np.gradient(a, t)
    for tt in [0, 5, 8, 9, 9.9]:
        i = np.argmin(abs(t - tt))
        print(f"t = {tt:4.1f} s (rho = {rho[i]:6.2f}): exit radius {a[i]:5.1f} deg, growing {da[i]:6.1f} deg/s")
    print(f"at the throat the 'light' fills a hemisphere (alpha = {np.degrees(alpha(0.0)):.0f} deg)")
    print(f"looming rate is capped at v / b = {np.degrees(v / 1.0):.1f} deg/s at the throat; the cortical-wave account "
          "has no cap (exponential growth), a difference reports of speed could test")
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    ax[0].plot(t, a)
    ax[0].set(xlabel="time (s)", ylabel="angular radius of the exit (deg)", title="Looming exit (proposed throat)")
    ax[1].plot(rho, da)
    ax[1].set(xlabel="rho", ylabel="d alpha / dt (deg/s)", title="Looming rate peaks at the throat")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
