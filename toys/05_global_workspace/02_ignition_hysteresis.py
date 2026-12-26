"""Level 2 - ignition and hysteresis, and whether the loop is long enough to carry them.
Status: [Contested] (labels as in the README's label table).

Integrates tau dx/dt = -x + S(w x + I(t) - theta) while the input ramps up and
then back down. Activity jumps up abruptly at one input level and falls at a
lower one. GNW predicts this non-linear, history-dependent "ignition" in
fronto-parietal recordings when a stimulus crosses into awareness.

RECOMPUTED HERE (second block). The time constant tau = 20 ms above is a
chosen parameter, and so is the roughly 300 ms that GNW puts on ignition.
The second block asks whether anatomy gives those numbers. One recurrent
loop costs two conduction times plus two synaptic delays:
    t_loop = 2 L / v + 2 d_syn
Measured axonal conduction velocities in awake cortex (Swadlow 1990, four
classes of efferent neuron in rabbit S-1) are 1.31, 2.15, 2.53 and
12.92 m/s. Cortical path lengths run from a 2 cm local hop to a 15 cm
interhemispheric route. The toy prints t_loop for each pair and how many
loops fit in 300 ms. Seven of the sixteen pairs land between 15 and
50 ms, so tens of milliseconds is not a special number: it is what most
combinations of a measured velocity and a cortical path length give. A
theory that arrives at 25 ms has therefore matched the brain's wiring
rather than predicted anything, which is the deflationary reading the
synthesis takes. The one combination the arithmetic does rule out is the
interhemispheric route at the slow measured velocities, which costs
141 ms a loop, seven times the tau used above.
Ringo et al. (1994) make the same point from fibre diameters: the
average myelinated fibre between the human temporal lobes carries a
one-way delay of over 25 ms, which is why they argue time-critical work
stays inside one hemisphere.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def S(z, T=0.08):
    return 1 / (1 + np.exp(-z / T))


V_MEASURED = {                 # m/s, Swadlow 1990, awake rabbit S-1
    "ipsilateral cortico-cortical": 1.31,
    "callosal": 2.15,
    "layer-6 corticofugal": 2.53,
    "layer-5 corticofugal": 12.92,
}
PATHS = {"local hop": 0.02, "within a lobe": 0.05,
         "across a hemisphere": 0.10, "between hemispheres": 0.15}
D_SYN = 1.0e-3                 # s per synapse, assumed; textbook range 0.5 to 2 ms
IGNITION = 0.300               # s, GNW's ignition latency (section 5)
TAU_USED = 0.020               # s, the time constant used in the block above


def loop_time(length_m, v_m_s, d_syn=D_SYN):
    """Round trip over one path plus a synapse at each end."""
    return 2.0 * length_m / v_m_s + 2.0 * d_syn


def anatomy_block():
    print()
    print("what anatomy gives for one recurrent loop (RECOMPUTED HERE):")
    head = f"{'axon class':30s}" + "".join(f"{k:>22s}" for k in PATHS)
    print(head)
    hits = []
    for name, v in V_MEASURED.items():
        row = f"{name:30s}"
        for pname, L in PATHS.items():
            tl = loop_time(L, v)
            row += f"{tl * 1e3:12.1f} ms{IGNITION / tl:7.1f}x"
            if 0.015 <= tl <= 0.050:
                hits.append((name, pname, tl, IGNITION / tl))
        print(row)
    print("each cell: loop time, then how many loops fit in GNW's 300 ms ignition")
    print(f"the block above used tau = {TAU_USED * 1e3:.0f} ms; "
          f"{len(hits)} of {len(V_MEASURED) * len(PATHS)} pairs land in 15 to 50 ms:")
    for name, pname, tl, k in hits:
        print(f"  {name}, {pname}: {tl * 1e3:.1f} ms, {k:.1f} loops in 300 ms")
    far = loop_time(PATHS["between hemispheres"], V_MEASURED["callosal"])
    print(f"the interhemispheric route costs {far * 1e3:.0f} ms a loop, "
          f"{far / TAU_USED:.1f} times the tau used above, so it cannot be the loop that ignites")
    assert abs(loop_time(0.02, 2.0) - (0.02 + 0.002)) < 1e-12
    return hits


def main(quick=False):
    dt, tau = 1e-3, 0.02
    n = 2000 if quick else 6000
    I = np.r_[np.linspace(-0.4, 0.4, n), np.linspace(0.4, -0.4, n)]
    x, xs = 0.0, []
    for i in I:
        x += dt / tau * (-x + S(x + i - 0.5))
        xs.append(x)
    xs = np.array(xs)
    up = I[:n][np.argmax(xs[:n] > 0.5)]
    down = I[n:][np.argmax(xs[n:] < 0.5)]
    print(f"ignites at I = {up:+.3f} on the way up, extinguishes at I = {down:+.3f} on the way down")
    anatomy_block()
    fig, ax = plt.subplots(1, 2, figsize=(12, 4))
    ax[0].plot(I[:n], xs[:n], label="input rising")
    ax[0].plot(I[n:], xs[n:], label="input falling")
    ax[0].set(xlabel="input I", ylabel="workspace activity x", title="Ignition with hysteresis")
    ax[0].legend()
    lengths = np.linspace(0.01, 0.16, 120)
    for name, v in V_MEASURED.items():
        ax[1].plot(lengths * 100, loop_time(lengths, v) * 1e3, label=f"{name} ({v} m/s)")
    ax[1].axhspan(15, 50, color="0.85", zorder=0)
    ax[1].axhline(TAU_USED * 1e3, color="k", ls=":", lw=1)
    ax[1].annotate("tau used above, 20 ms", (1.5, 22), fontsize=7)
    ax[1].set(xlabel="path length (cm)", ylabel="loop time (ms)", yscale="log",
              title="One recurrent loop from measured\nconduction velocities")
    ax[1].legend(fontsize=7)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
