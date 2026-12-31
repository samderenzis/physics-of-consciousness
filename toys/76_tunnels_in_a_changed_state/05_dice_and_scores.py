"""Level 5 - The yardstick and the score sheet: a thousand worlds by dice, and eleven toys against what people report.
Status: [Proposed here] The same hand built the toys and scored them, so the totals lean and are not evidence.

First, how often does a tunnel turn up by plain luck? Each world is a block of cells, 41 on a side, that switch
on or off by how many of their 26 neighbours are on. The rule is picked blind, and a traveller sits in the empty
cell nearest the middle while the world runs 24 steps, with light coming in through whatever gaps there are.
Same test as for all the toys. Second, section 17's nine traits by section 17's rule (2 by itself, 1 partly or
the wrong way round, 0 absent), then three more: peace, coming back, some have none. Last, who would miss it.
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from scipy import ndimage  # noqa: E402
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _view import judge, sky, strip, throat_film, verdict  # noqa: E402
from _weird import BLUE, ORANGE, faint_grid, finish  # noqa: E402

N = 41


def grow(born, stay, fill, seed, g, steps=24):
    """Run one world. seed: the first cells fill only a ball of this radius (or the whole block)."""
    x = g.random((N, N, N)) < fill
    if seed < N / 2:
        q = np.indices(x.shape) - N // 2
        x &= (q ** 2).sum(0) < seed ** 2
    out = []
    k = np.ones(3, np.int16)
    for _ in range(steps):
        c = x.astype(np.int16)
        for ax in range(3):
            c = ndimage.convolve1d(c, k, axis=ax, mode="constant")
        c -= x
        x = np.where(x, stay[c], born[c])
        out.append(x)
    return out


def films(frames, S, rays):
    """The view from the empty cell nearest the middle of the last frame, facing the brightest patch of the whole sky."""
    last = frames[-1]
    e = np.argwhere(~last[12:-12, 12:-12, 12:-12]) + 12
    if len(e) == 0:
        return None
    p = e[np.argmin(((e - N // 2) ** 2).sum(1))]
    t = np.arange(1.0, 36.0, 0.8)

    def sees(world, d):
        q = np.round(p + d[:, None, :] * t[None, :, None]).astype(int)
        inside = ((q >= 0) & (q < N)).all(-1)
        q = np.clip(q, 0, N - 1)
        return (~(world[q[..., 0], q[..., 1], q[..., 2]] & inside).any(1)).astype(float)
    whole = sees(last, rays)
    if whole.max() == 0:
        return np.zeros((len(frames),) + S["ok"].shape)
    lean = (np.exp(12 * (rays @ rays.T - 1)) * whole).sum(1)
    a = rays[np.argmax(lean)]
    b = np.cross(a, [0.3, 0.2, 1.0])
    b /= np.linalg.norm(b)
    d = S["dir"][S["ok"]] @ np.stack([a, b, np.cross(a, b)])
    F = np.zeros((len(frames),) + S["ok"].shape)
    for k, w in enumerate(frames):
        F[k][S["ok"]] = sees(w, d)
    return F


def worlds_by_dice(quick, axes):
    """Pick rules blind and count the tunnels."""
    S = sky(5.0)
    g = rng(606)
    i = np.arange(500)
    z = 1 - (2 * i + 1) / 500
    ph = np.pi * (1 + 5 ** 0.5) * i
    rays = np.stack([np.sqrt(1 - z * z) * np.cos(ph), np.sqrt(1 - z * z) * np.sin(ph), z], 1)
    m = 150 if quick else 1000
    tally = {"solid, no room": 0, "dark, no light": 0, "open sky": 0, "scattered lights": 0, "one frame looks like it": 0, "TUNNEL": 0}
    grows, best = 0, None
    for _ in range(m):
        born, stay = g.random(27) < g.uniform(0.05, 0.6), g.random(27) < g.uniform(0.05, 0.9)
        born[0] = False
        F = films(grow(born, stay, g.uniform(0.05, 0.6), g.choice([4, 10, 99]), g), S, rays)
        if F is None:
            tally["solid, no room"] += 1
            continue
        v = verdict(F, S)
        if v["tunnel"]:
            tally["TUNNEL"] += 1
            grows += v["grows"]
            if best is None or v["run"] > best[1]["run"]:
                best = (F, v)
        elif v["ok"].any():
            tally["one frame looks like it"] += 1
        elif F[-5:].max() == 0:
            tally["dark, no light"] += 1
        else:
            why = [judge(f, S)[2] for f in F[-5:]]
            tally["open sky" if why.count("too wide") >= 3 else "scattered lights"] += 1
    print(f"{m} worlds with rules picked blind")
    for k, c in tally.items():
        print(f"  {k:26s} {c:4d}  ({100 * c / m:.1f} %)")
    print(f"  of the tunnels, {grows} have a light that grows")
    ax = axes[0]
    names = list(tally)
    ax.barh(names[::-1], [tally[k] for k in names[::-1]], color=[ORANGE if k == "TUNNEL" else BLUE for k in names[::-1]])
    for y, k in enumerate(names[::-1]):
        ax.text(tally[k] + m * 0.01, y, str(tally[k]), va="center")
    ax.set(xlabel=f"worlds out of {m}", title="What the traveller sees")
    faint_grid(ax, "x")
    if best is not None:
        strip([axes[1]], best[0], S, [int(np.flatnonzero(best[1]["ok"])[-1])], ["the luckiest world"])
    else:
        axes[1].axis("off")


TRAITS = ["tunnel shape", "dark, light at end", "light grows", "speed or pull", "sounds", "time distortion", "life review",
          "border", "place beyond", "peace", "coming back", "some have none"]
#            shape dark grows pull sound time review border beyond | peace back none
SCORES = {
    "75.1 Coming apart":          [2, 1, 1, 0, 0, 0, 0, 2, 2, 1, 2, 1],
    "75.2 The budding world":     [2, 1, 0, 0, 0, 0, 0, 0, 2, 1, 2, 2],
    "75.3 The one doorway":       [1, 1, 0, 1, 0, 1, 1, 2, 2, 1, 0, 1],
    "75.4 The last road":         [1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 1],
    "75.5 Through the levels":    [1, 1, 2, 1, 0, 1, 0, 0, 1, 1, 1, 0],
    "75.5 The stretching room":   [1, 2, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0],
    "76.1 Cracks in the freeze":  [2, 1, 0, 0, 0, 0, 0, 0, 1, 1, 2, 2],
    "76.2 The squeezed link":     [2, 1, 2, 2, 0, 0, 0, 0, 2, 0, 1, 1],
    "76.3 The fish's window":     [1, 1, 2, 0, 0, 0, 1, 2, 2, 1, 2, 2],
    "76.4 The one-way world":     [1, 1, 1, 2, 0, 0, 0, 2, 0, 0, 1, 1],
    "76.4 The thin slice":        [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0]}


def score_sheet(quick, ax):
    """The eleven toys against twelve traits, and who would miss a tunnel."""
    names = list(SCORES)
    A = np.array([SCORES[n] for n in names])
    order = np.argsort(-A.sum(1), kind="stable")
    print("toy | section 17's nine, of 18 | all twelve, of 24")
    for i in order:
        print(f"  {names[i]:26s} {A[i, :9].sum():2d}   {A[i].sum():2d}")
    g, wins = rng(700), np.zeros(len(names))
    draws = 2000 if quick else 20000
    for _ in range(draws):
        t = np.clip(A + g.choice([-1, 0, 1], A.shape, p=[0.2, 0.6, 0.2]), 0, 2).sum(1)
        wins[t == t.max()] += 1 / np.sum(t == t.max())
    print("if every score may slip a point, first place goes to: "
          + ", ".join(f"{names[i]} {100 * wins[i] / draws:.0f} %" for i in np.argsort(-wins, kind="stable")[:4]))
    print("traits nothing here gives: " + ", ".join(t for t, c in zip(TRAITS, A.T) if c.max() == 0))

    print("who would miss it?")
    spec = importlib.util.spec_from_file_location("apart", os.path.join(os.path.dirname(HERE), "75_tunnels_made_of_links", "01_coming_apart.py"))
    apart = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(apart)
    S, whole = sky(2.0), apart.shared(1.0, lmax=120)
    for fade in (0.9, 0.7, 0.5, 0.4, 0.3, 0.1):
        ln, r, _ = apart.space(fade, whole, lmax=120)
        v = verdict(throat_film(ln, r, ln[4], ln[apart.BALL] + 1, S)[0], S)
        print(f"  coming apart, links down to {100 * fade:.0f} %: {'tunnel' if v['tunnel'] else 'no tunnel seen'} (neck {r[apart.BALL - 1]:.1f} of 10)")
    for a in (5, 10, 20, 45):
        print(f"  a light {a} degrees in radius covers {100 * (1 - np.cos(np.radians(a))) / 2:.1f} % of all the directions a person could be facing")
    ax.imshow(A[order], cmap="Oranges", vmin=0, vmax=3, aspect="auto")
    for r, i in enumerate(order):
        for c in range(12):
            ax.text(c, r, A[i, c], ha="center", va="center", color="#191919")
    ax.set_xticks(range(12), TRAITS, rotation=40, ha="right")
    ax.set_yticks(range(len(names)), [f"{names[i]}   {A[i].sum()}" for i in order])
    ax.axvline(8.5, color=BLUE, lw=2)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0)


def main(quick=False):
    print(toy_title(__file__))
    fig = plt.figure(figsize=(11.5, 14.6))
    gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.5], width_ratios=[1.6, 1])
    worlds_by_dice(quick, [fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1])])
    score_sheet(quick, fig.add_subplot(gs[1, :]))
    finish(fig, __file__, "What luck alone gives, and this study's own scores on toys it built. Read them as a sketch.", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
