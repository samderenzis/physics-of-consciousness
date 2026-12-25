"""Level 5 - all candidates side by side, and the looming test that splits them.
Status: [Proposed here] (labels as in the README's label table).

ANALYSIS OF THIS STUDY, built on toys 01 to 04. One frame from each
candidate is set next to the others, then the toy measures the single
trait that best separates them: does the bright region GROW as the
observer "goes in", as reports describe (section 14), or shrink?
  * wormhole approach:   alpha = asin(1 / sqrt(rho^2 + 1))        grows, rate capped
  * cortical front:      radius = exp(w_front)                      grows exponentially
  * hovering descent:    sin(theta) = b_c sqrt(1 - 1/r) / r          shrinks
  * speeding up:         half-brightness cone of D^4                 shrinks
  * tunnel vision:       visible field                               shrinks
Progress runs from 0 (start) to 1 (deepest point) for each. The toy checks
that the sign it finds agrees with the "light grows on approach" column of
toy 01's table, and prints the growth exponent of each curve.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig  # noqa: E402
import importlib.util  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name):
    spec = importlib.util.spec_from_file_location(name[:3], os.path.join(HERE, name))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def curves(p):
    BC = 1.5 * np.sqrt(3)
    rho = 6 * (1 - p)
    r = 1.5 - (1.5 - 1.001) * p
    beta = 0.995 * p
    half = np.where(beta > 0, np.degrees(np.arccos(np.clip((1 - 2 ** 0.25 * (1 - beta)) / np.maximum(beta, 1e-9), -1, 1))), 180)
    return {
        "traversable wormhole": np.degrees(np.arcsin(1 / np.sqrt(rho**2 + 1))),
        "cortical log-polar map": 90 * np.exp(-3 + 3 * p),
        "BH, hovering": np.degrees(np.arcsin(np.clip(BC * np.sqrt(1 - 1 / r) / r, 0, 1))),
        "aberration at high speed": half,
        "peripheral failure (G-LOC)": 90 * (1 - 0.95 * p),
    }


def main(quick=False):
    t01, t02, t03, t04 = (load(f) for f in ("01_trait_matrix.py", "02_render_speed_and_hovering.py",
                                            "03_render_wormhole.py", "04_render_rings_cortex_glock.py"))
    p = np.linspace(0, 1, 201)
    C = curves(p)
    col = t01.TRAITS.index("light grows on approach")
    agree = 0
    for name, c in C.items():
        grows = c[-1] > c[0]
        table = t01.STRUCT[name][col]
        ok = (grows and table == 2) or (not grows and table == 0)
        agree += ok
        rate = np.log(c[-1] / c[0])
        print(f"{name:28s} bright region {c[0]:6.1f} -> {c[-1]:6.1f} deg ({'grows' if grows else 'shrinks'}, "
              f"ln ratio {rate:+.2f}); table score {table}: {'consistent' if ok else 'CHECK'}")
    print(f"{agree} of {len(C)} curves agree with the table")
    print("only a throat approached from outside and a spreading cortical front make the light grow;")
    print("every gravitational or kinematic tunnel (hovering, speed) narrows as it strengthens.")

    n = 141 if quick else 241
    frames = [("speed, beta = 0.99", np.log10(t02.aberration_view(0.99, n) + 1e-3)),
              ("hovering, r = 1.01 r_s", np.log10(t02.hover_view(1.01, n) + 1e-3)),
              ("wormhole, 0.5 b from throat", np.log10(t03.wormhole_view(0.5, n)[0] + 1e-2)),
              ("photon ring, far view", np.log10(t04.photon_ring_image(n)[0])),
              ("cortical tunnel", t04.cortical_frame(n, -0.6)),
              ("tunnel vision, 30 deg", t04.tunnel_vision_frame(n, 30))]
    fig = plt.figure(figsize=(13, 6.5))
    for i, (title, im) in enumerate(frames):
        a = fig.add_subplot(2, 4, i + 1 + (i >= 3))
        a.imshow(im, cmap="inferno")
        a.set_title(title, fontsize=9)
        a.axis("off")
    a = fig.add_subplot(2, 4, 4)
    for name, c in C.items():
        a.semilogy(p, c, label=name)
    a.set(xlabel="progress inward (0 to 1)", ylabel="bright region radius (deg)", title="Does the light grow?")
    a.legend(fontsize=6)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
