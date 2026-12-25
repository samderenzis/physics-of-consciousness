"""Level 3 - figure-ground: boundaries are signalled first, the figure's interior later.
Status: [Established] (labels as in the README's label table).

A 1D row of 80 V1 units sees a texture whose middle 30 units (the figure)
differ in orientation from the rest. The feedforward response is the same
everywhere (same contrast). A higher area computes local orientation
contrast, which is large only at the two figure edges, and feeds it back.
Recurrent spreading (lateral and feedback, here a travelling front of
self-reinforcing "figure" labelling, confined to the region of matching
texture) then fills the interior. The model predicts
that the enhancement appears first at the edges and reaches the centre later,
with a delay that grows linearly with the figure's size: two signatures of
recurrent processing. Edge-before-interior timing is the standard
interpretation of the V1 recordings (Lamme 1995; Lamme & Roelfsema 2000);
the numbers here are from the model, not from data.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

DT = 0.5


def simulate(width=30, n=80, t_end=300.0, onset=40.0, tau=10.0, d_fb=20.0, D=0.3, r=0.05):
    lo = (n - width) // 2
    fig_mask = np.zeros(n)
    fig_mask[lo:lo + width] = 1
    ori = fig_mask.copy()                      # orientation label: 1 figure, 0 ground
    edge = np.abs(np.diff(ori, prepend=ori[0])) + np.abs(np.diff(ori, append=ori[-1]))
    edge = np.clip(edge, 0, 1)
    steps = int(t_end / DT)
    v = np.zeros(n)
    lab = np.zeros(n)                          # recurrent "figure label"
    hist = np.zeros((steps, n))
    for i in range(steps):
        t = i * DT
        inp = 1.0 if t >= onset else 0.0
        if t >= onset + d_fb:
            seed = edge * fig_mask             # feedback seeds the figure side of each edge
            lap = np.roll(lab, 1) + np.roll(lab, -1) - 2 * lab
            same = fig_mask                    # spreading only through matching texture
            lab += DT / tau * seed * (1 - lab) + (r * lab * (1 - lab) + D * lap) * same - DT / tau * lab * (1 - fig_mask)
            lab = np.clip(lab, 0, 1)
        v += DT / tau * (-v + inp * (1 + 0.5 * lab))
        hist[i] = v
    return np.arange(steps) * DT, hist, lo, width


def onset(t, y, base, thr=0.05):
    m = y - base
    return t[np.argmax(m > thr)] if np.any(m > thr) else np.nan


def main(quick=False):
    t, h, lo, w = simulate()
    ground = h[:, 5]
    edge_t = onset(t, h[:, lo], ground)
    centre_t = onset(t, h[:, lo + w // 2], ground)
    print(f"figure width 30: enhancement onset at the edge {edge_t:.1f} ms, at the centre {centre_t:.1f} ms "
          f"({centre_t - edge_t:.1f} ms later)")
    for width in [10, 20, 30, 40]:
        tt, hh, l2, w2 = simulate(width=width)
        e = onset(tt, hh[:, l2], hh[:, 5])
        c = onset(tt, hh[:, l2 + w2 // 2], hh[:, 5])
        print(f"width {width:2d} units: centre lags edge by {c - e:5.1f} ms")
    fig, ax = plt.subplots(figsize=(7, 4))
    im = ax.imshow((h - ground[:, None]).T, aspect="auto", origin="lower",
                   extent=[t[0], t[-1], 0, h.shape[1]], cmap="magma")
    ax.axhline(lo, color="w", lw=0.6)
    ax.axhline(lo + w, color="w", lw=0.6)
    ax.set(xlabel="time (ms)", ylabel="position (unit)", title="Enhancement spreads from the edges inward")
    fig.colorbar(im, ax=ax, label="response minus background")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
