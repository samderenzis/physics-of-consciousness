"""Level 3 - Pribram's hologram, refined to the Gabor code that was measured.
Status: [Established] for the uncertainty bound and the measured receptive fields;
[Proposed here] for the frame test and the oversampling requirement.

Karl Pribram's holonomic brain theory said the cortex stores and recalls by
something like holography: the image is spread as a transform across the tissue,
so that any piece of it can reconstruct the whole, blurred. It was built on
Dennis Gabor's work, and Gabor invented holography, so the lineage is direct.
The theory was dismissed because the strong form is wrong, and that threw out
the part that turned out to be right.

The part that turned out right is the Gabor function itself. Gabor showed in
1946 that a signal cannot be sharp in position and in frequency at once, and
that one shape sits exactly at the floor of that trade-off: a Gaussian times a
sinusoid. Marcelja reported in 1980 that measured cortical simple cell receptive
fields "conform closely to the functional form of Gabor elementary signals", and
Daugman showed in 1985 that the two-dimensional version attains the theoretical
lower limit of joint uncertainty and describes real cortical fields.

So the cortex does use Gabor atoms. It does not use a hologram. This toy
separates the two, because they differ in exactly one respect that experiment
can see: whether an atom is localized.

    hologram       atoms are pure sinusoids, spread over the whole field, so
                   every cell carries something about every point
    Gabor code      atoms are patches, so a cell carries one place and one scale

The output measures the uncertainty product for six windows, shows that a
hard-edged field has no finite bandwidth at all, and runs the frame test that
makes a structural prediction the hologram does not: a localized code must
carry more channels than the critical count.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402

FLOOR = 0.5                # the Gabor limit for dx * dk, with k in radians
CARRIER = 4.0              # rad per unit length, the atom's spatial frequency
V1_NEURONS = 4.16e8        # macaque V1, design-based stereology (Giannaris 2012)
NERVE_AXONS = 1.2e6        # human optic nerve axons, a review's figure (Sadun 2011)


def widths(f, x):
    """Second-moment width in space and in angular frequency."""
    p = np.abs(f) ** 2
    p = p / p.sum()
    xbar = (x * p).sum()
    dx = np.sqrt(((x - xbar) ** 2 * p).sum())
    k = 2 * np.pi * np.fft.fftfreq(len(x), d=x[1] - x[0])
    q = np.abs(np.fft.fft(f)) ** 2
    q = q / q.sum()
    kbar = (k * q).sum()
    dk = np.sqrt(((k - kbar) ** 2 * q).sum())
    return dx, dk


def windows(x):
    return {
        "gaussian (Gabor)": np.exp(-x ** 2 / 2.0),
        "raised cosine": np.where(np.abs(x) <= 2.0, 0.5 * (1 + np.cos(np.pi * x / 2.0)), 0.0),
        "triangular": np.clip(1 - np.abs(x) / 2.0, 0, None),
        "lorentzian": 1.0 / (1 + (x / 0.8) ** 2),
        "exponential": np.exp(-np.abs(x) / 0.8),
        "boxcar": (np.abs(x) <= 1.2).astype(float),
    }


def uncertainty_block(n=8192, span=80.0):
    x = np.linspace(-span / 2, span / 2, n, endpoint=False)
    carrier = np.exp(1j * CARRIER * x)
    print("the joint uncertainty product, measured from each window's own moments")
    print(f"{'window':>18s} {'dx':>8s} {'dk (rad)':>10s} {'product':>9s} {'over the floor':>16s}")
    out = {}
    for name, w in windows(x).items():
        dx, dk = widths(w * carrier, x)
        out[name] = dx * dk
        print(f"{name:>18s} {dx:8.4f} {dk:10.4f} {dx * dk:9.4f} {dx * dk / FLOOR:15.2f}x")
    gab = out["gaussian (Gabor)"]
    print(f"  the floor is {FLOOR}, and the Gaussian sits on it"
          f"{', to rounding' if abs(gab - FLOOR) < 1e-9 else f' to within {abs(gab - FLOOR):.1e}'}")
    print("  no other shape reaches it, so a cortex that wanted the best joint code at all")
    print("  would have to use this one, which is what was measured thirty years later")
    assert abs(gab - FLOOR) < 1e-4, "the Gaussian window should sit on the floor"
    assert min(v for k, v in out.items() if k != "gaussian (Gabor)") > FLOOR
    return out


def boxcar_block():
    print("\na hard-edged receptive field has no finite bandwidth at all")
    print(f"{'grid points':>12s} {'dk (rad)':>10s}")
    vals = []
    for n in (2048, 4096, 8192, 16384, 32768):
        x = np.linspace(-40.0, 40.0, n, endpoint=False)
        f = (np.abs(x) <= 1.2).astype(float) * np.exp(1j * CARRIER * x)
        dk = widths(f, x)[1]
        vals.append(dk)
        print(f"{n:12d} {dk:10.3f}")
    print("  the width does not settle: it grows as the square root of the resolution, which")
    print("  is what a divergent second moment looks like on a finite grid")
    print("  so a cell with a sharp border is not a slightly worse Gabor atom, it is off the")
    print("  scale, and the measured fields have smooth borders")
    assert vals[-1] > 3 * vals[0], "the boxcar bandwidth should keep growing"
    return vals


def frame_block(size=64, sigma=2.5):
    """How well a lattice of Gabor atoms can represent an arbitrary signal."""
    n = np.arange(size)
    wrapped = np.minimum((n - size // 2) % size, (size // 2 - n) % size)
    g = np.exp(-wrapped ** 2 / (2 * sigma ** 2))
    print("\nhow many atoms a localized code needs, on a grid of 64 points")
    print(f"{'spacing':>18s} {'atoms per point':>16s} {'conditioning':>14s}")
    rows = []
    for a, b in [(8, 8), (8, 4), (4, 4), (4, 2), (2, 2)]:
        atoms = []
        for s in range(0, size, a):
            gs = np.roll(g, s - size // 2)
            for m in range(0, size, b):
                atoms.append(gs * np.exp(2j * np.pi * m * n / size))
        sv = np.linalg.svd(np.array(atoms).T, compute_uv=False)
        ratio = (sv.max() / max(sv.min(), 1e-300)) ** 2
        red = len(atoms) / size
        rows.append((red, ratio))
        shown = "singular (> 1e10)" if ratio > 1e10 else f"{ratio:.3g}"
        print(f"{f'{a} by {b}':>18s} {red:16.0f} {shown:>14s}")
    crit = rows[0][1]
    print("  at one atom per point the system is singular, which means")
    print("  that no stable reconstruction exists: a well-localized atom cannot tile space and")
    print("  frequency at the critical rate, and the computation shows it without being told")
    print("  The singular row deliberately prints no value, and this is a correction of")
    print("  25 December 2026. A singular matrix has no finite conditioning, so any number")
    print("  printed there reports the smallest singular value the machine's arithmetic")
    print("  happened to produce: the run that built version 1.0.0 printed 2.4e+34 and the")
    print("  next rebuild printed 4.7e+33 from identical input, a factor of 5 apart. The")
    print("  study quoted the first of those to two significant figures. Printing a")
    print("  threshold instead keeps this toy's output the same on every machine, which")
    print("  the build's own drift check needs and did not have.")
    print(f"  two atoms per point brings it to {rows[1][1]:.2f} and four to {rows[2][1]:.3f}")
    print("  so a Gabor code has to carry several times more channels than the bare count")
    assert crit > 1e10, "the critical lattice should come out singular"
    assert rows[2][1] < 1.2, "four-fold redundancy should be well conditioned"
    return rows


def consequences(rows):
    need = rows[2][0]
    print("\nwhat each version predicts, and which one the anatomy and the clinic match")
    print(f"  the hologram needs no expansion at all, because a delocalized atom tiles at the")
    print("  critical rate without trouble: that is the one case where the frame stays stable")
    print(f"  the Gabor code needs about {need:.0f} atoms per input sample, from the test above")
    expansion = V1_NEURONS / NERVE_AXONS
    print(f"  the cortex has room: {V1_NEURONS:.2e} V1 neurons against"
          f" {NERVE_AXONS:.1e} optic nerve axons")
    print(f"  is a factor of {expansion:.0f}, which clears the requirement"
          f" {expansion / need:.0f} times over")
    print("  these two counts come from different species, so read the factor as an order of")
    print("  magnitude and not as a measurement; the requirement is cleared either way")
    print("  the decisive difference is damage, and it has already been run. A hologram puts")
    print("  something about every point in every cell, so losing cells blurs the whole field")
    print("  and takes no part of it away. A Gabor code puts one place in each cell, so losing")
    print("  a patch of cells takes that place away entirely. Cortical damage gives a scotoma,")
    print("  a hole at a definite position, which is the local code's signature and not the")
    print("  hologram's, and that is why the strong form is gone and the atom remains")
    print("  the refined claim is therefore narrow and already supported: the cortex uses the")
    print("  minimum-uncertainty atom, locally, with redundancy. The part of Pribram worth")
    print("  keeping is the transform, and the part to drop is the word whole")
    assert expansion > need, "the measured expansion should clear the derived requirement"
    return expansion


def main(quick=False):
    print(toy_title(__file__))
    products = uncertainty_block(n=2048 if quick else 8192)
    boxcar_block()
    rows = frame_block()
    consequences(rows)

    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.0, 4.2))
    names = list(products)
    vals = [products[k] / FLOOR for k in names]
    colours = ["seagreen"] + ["steelblue"] * (len(names) - 2) + ["indianred"]
    ax.barh(range(len(names)), vals, color=colours)
    ax.axvline(1.0, color="black", lw=0.9, ls="--", label="the Gabor floor")
    ax.set(yticks=range(len(names)), xlabel="joint uncertainty, in units of the floor",
           title="Only one window shape sits on the floor")
    ax.set_yticklabels(names, fontsize=8)
    ax.legend(fontsize=8)

    reds = [r[0] for r in rows]
    rats = [max(r[1], 1.0) for r in rows]
    bx.plot(reds, rats, "o-", color="steelblue")
    bx.set(xscale="log", yscale="log", xlabel="atoms per input sample",
           ylabel="conditioning (1 is perfect)",
           title="A localized code cannot tile at the critical rate")
    bx.axhline(1.0, color="grey", lw=0.8, ls=":")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
