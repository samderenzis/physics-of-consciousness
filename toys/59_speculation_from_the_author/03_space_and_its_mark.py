"""Level 3 - a space built from nothing but relations, and whether spacetime left a mark when it came out.
Status: [Proposed here].

The many-particle state, the sky map and the prediction tested are published. The likeness term
and the choice of test are this study's.

Block 1 starts from a quantum state of many parts with their labels shuffled. The only thing
given is how much each part has in common with each other part. Turning that into distance (Cao,
Carroll & Michalakis 2016) gives back the ring they came from. Block 2 adds a second kind of
closeness, how alike two parts are inside, with weight w. At w = 0 it is ordinary space.

Block 3 looks for a trace. One published idea (Hogan and colleagues) says parts of the sky
between 45 and 135 degrees apart should not go together at all. That paper fixed the zone, not
this toy. The test is run as measured, and with the best allowed hidden slope added back,
because our own motion hides one slope of the true pattern; and in other zones, because a
silence that is as good elsewhere says little about 45 degrees. Block 4 prices the other marks,
given that there is only one sky. The sky is the WMAP satellite's seven-year map of section 50.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ROOT, np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402
from scipy.spatial import cKDTree  # noqa: E402

DATA = os.path.join(ROOT, "data")
ZONE = (45, 135)                 # the published zone of silence
OTHER_ZONES = ((30, 150), (60, 120), (60, 180), (10, 45))
TILT_STRINGS = 0.03              # string gas after Planck: 0.03 give or take 0.01
R_LIMIT = 0.038                  # largest allowed strength of space ripples
SKY_LIMIT_TILT = 0.03            # best possible error on that tilt from one perfect sky
LEVER = 40.3                     # ln(1 Hz over the sky's own wave rate)


def entropy(corr):
    """Entropy in bits of a set of free-fermion sites from its correlation matrix."""
    p = np.clip(np.linalg.eigvalsh(corr), 1e-12, 1 - 1e-12)
    return float(-np.sum(p * np.log2(p) + (1 - p) * np.log2(1 - p)))


def ring_state(sites, filled, kinds):
    """Correlations of free fermions on a ring whose hidden order is site number.

    kinds gives each site one of a few energies, so sites far apart can be alike inside.
    """
    h = np.diag(kinds.astype(float))
    for i in range(sites):
        h[i, (i + 1) % sites] = h[(i + 1) % sites, i] = -1.0
    states = np.linalg.eigh(h)[1][:, :filled]
    return states @ states.T


def shared_information(corr, parts):
    """Mutual information in bits between every two parts, each part a list of sites."""
    single = [entropy(corr[np.ix_(p, p)]) for p in parts]
    out = np.zeros((len(parts), len(parts)))
    for a in range(len(parts)):
        for b in range(a + 1, len(parts)):
            both = parts[a] + parts[b]
            out[a, b] = out[b, a] = max(single[a] + single[b] - entropy(corr[np.ix_(both, both)]), 1e-9)
    return out


def geometry(info):
    """Distance -ln(I/Imax), then shortest paths, then a flat map by classical scaling."""
    n = len(info)
    d = -np.log(info / info.max() + np.eye(n)) + 0.3
    np.fill_diagonal(d, 0)
    for k in range(n):
        d = np.minimum(d, d[:, [k]] + d[[k], :])
    centre = np.eye(n) - 1 / n
    values, vectors = np.linalg.eigh(-0.5 * centre @ d**2 @ centre)
    return d, vectors[:, ::-1][:, :2] * np.sqrt(np.clip(values[::-1][:2], 0, None))


def rebuild_block(parts_count, generator):
    """Shuffle, rebuild the space from relations alone, and check the neighbours."""
    size = 4
    sites = parts_count * size
    pattern = np.array([0.0, 0.9, -0.9, 0.0])
    kinds = np.concatenate([pattern if k % 2 else -0.5 * pattern for k in range(parts_count)])
    corr = ring_state(sites, sites // 2 - 1, kinds)
    order = generator.permutation(parts_count)
    parts = [list(range(k * size, (k + 1) * size)) for k in order]
    info = shared_information(corr, parts)
    d, flat = geometry(info)
    right = 0
    for a in range(parts_count):
        near = set(order[np.argsort(d[a], kind="stable")[1:3]])
        right += near == {(order[a] - 1) % parts_count, (order[a] + 1) % parts_count}
    print(f"{parts_count} parts, labels shuffled. Given only how much each pair has in common,")
    print(f"  the rebuilt space puts the true two neighbours nearest for {right} of {parts_count} parts.\n")
    return corr, parts, order, d, flat


def likeness_block(corr, parts, order, d):
    """Mix ordinary distance with inner unlikeness: D = (1 - w) d + w u."""
    spectra = np.array([np.sort(np.linalg.eigvalsh(corr[np.ix_(p, p)])) for p in parts])
    unlike = np.sqrt(((spectra[:, None] - spectra[None]) ** 2).sum(-1))
    unlike *= d.max() / unlike.max()
    n = len(parts)
    start = int(np.where(order == 0)[0][0])
    far = int(np.where(order == n // 2)[0][0])
    beside = int(np.where(order == 1)[0][0])
    print("  Part 0 against its opposite number across the ring (alike inside) and against its")
    print("  next-door neighbour (different inside):\n")
    print("    w      to the far twin   to the near stranger   nearer")
    cross = None
    for w in (0.0, 0.05, 0.1, 0.2, 0.3, 0.5, 1.0):
        mix = (1 - w) * d + w * unlike
        nearer = "stranger" if mix[start, far] > mix[start, beside] else "twin"
        if nearer == "twin" and cross is None:
            cross = w
        print(f"    {w:<7.2f}{mix[start, far]:<18.2f}{mix[start, beside]:<23.2f}{nearer}")
    exact = (d[start, far] - d[start, beside]) / (
        d[start, far] - d[start, beside] + unlike[start, beside] - unlike[start, far])
    print(f"\n  They swap at w = {exact:.2f}. Ordinary physics is w = 0, and every test of locality says")
    print("  w is far too small to notice for lifeless things. Only parts alike inside gain.\n")
    return exact


def centres(nside):
    """Unit vectors of the HEALPix patches, RING order (Gorski et al. 2005)."""
    out = []
    for i in range(1, 4 * nside):
        if i < nside:
            z, n, shift = 1 - i * i / (3 * nside ** 2), 4 * i, 0.5
        elif i <= 3 * nside:
            z, n, shift = 4 / 3 - 2 * i / (3 * nside), 4 * nside, 0.5 if (i - nside) % 2 == 0 else 0.0
        else:
            k = 4 * nside - i
            z, n, shift = -(1 - k * k / (3 * nside ** 2)), 4 * k, 0.5
        phi = 2 * math.pi * (np.arange(n) + shift) / n
        s = math.sqrt(1 - z * z)
        out.append(np.c_[s * np.cos(phi), s * np.sin(phi), np.full(n, z)])
    return np.vstack(out)


def load_sky():
    """Two separate detectors' maps on 3.7 degree patches, average and slope removed."""
    raw = np.loadtxt(os.path.join(DATA, "section50_sky_map.tsv"))
    coarse = centres(16)
    owner = cKDTree(coarse).query(centres(32))[1]
    weight = np.bincount(owner, raw[:, 2], len(coarse))
    good = weight >= 2.5
    vec = coarse[good]
    maps = []
    for col in (0, 1):
        m = np.bincount(owner, 1000 * raw[:, col] * raw[:, 2], len(coarse))[good] / weight[good]
        maps.append(m)
    return level(np.array(maps), vec), vec


def level(skies, vec):
    """Take out the average and the one-sided slope from each row."""
    a = np.c_[np.ones(len(vec)), vec]
    return skies - (a @ np.linalg.lstsq(a, skies.T, rcond=None)[0]).T


def random_skies(vec, n, generator):
    """Ordinary skies with the standard ripple strengths on the same patches."""
    table = np.loadtxt(os.path.join(DATA, "section50_standard_ripples.tsv"))
    ell, dl = table[:, 0], table[:, 1]
    cl = np.where(ell > 1, 2 * np.pi * dl / np.maximum(ell * (ell + 1), 1), 0)
    cosg = np.clip(vec @ vec.T, -1, 1)
    cov = np.zeros_like(cosg)
    smooth = math.radians(3.66) / math.sqrt(12)
    before, now = np.ones_like(cosg), cosg.copy()
    for l in range(2, 131):
        before, now = now, ((2 * l - 1) * cosg * now - (l - 1) * before) / l
        cov += (2 * l + 1) / (4 * math.pi) * cl[l] * math.exp(-l * (l + 1) * smooth ** 2) * now
    w, u = np.linalg.eigh(cov)
    root = (u * np.sqrt(np.clip(w, 0, None))) @ u.T       # the one symmetric root, the same whichever way u's columns point
    return level(generator.normal(size=(n, len(vec))) @ root, vec)


def matching_curves(vec, skies, first, second, edges):
    """How much patches go together in each band of separation, for many skies at once."""
    ang = np.degrees(np.arccos(np.clip(vec @ vec.T, -1, 1)))
    band = np.digitize(ang, edges) - 1
    real, fake = [], []
    for k in range(len(edges) - 1):
        chosen = (band == k).astype(np.float32)
        total = chosen.sum()
        real.append(float(first @ chosen @ second) / total)
        fake.append(np.einsum("ij,ij->i", skies @ chosen, skies) / total)
    return np.array(real), np.array(fake).T


def loudness(curves, mid, width, zone, hidden_slope):
    """Size of the matching in a zone, after the best allowed hidden slope if asked for."""
    inside = (mid > zone[0]) & (mid < zone[1])
    x, w = np.cos(np.radians(mid[inside])), width[inside]
    c = np.atleast_2d(curves)[:, inside]
    if hidden_slope:
        slope = np.clip(-(c * w * x).sum(1) / (w * x * x).sum(), 0, None)
        c = c + slope[:, None] * x
    return np.sqrt((c * c * w).sum(1) / w.sum())


def silence_block(real, fake, mid, width):
    """Is the real sky unusually silent where the prediction says, and only there?"""
    print(f"Zone of silence, against {len(fake):,} ordinary random skies:\n")
    print("  zone (degrees)   real sky   typical random sky   random skies as silent   with a hidden slope allowed")
    shares = {}
    for zone in (ZONE,) + OTHER_ZONES:
        row = []
        for hidden in (False, True):
            r = loudness(real, mid, width, zone, hidden)[0]
            f = loudness(fake, mid, width, zone, hidden)
            row.append((r, float(np.median(f)), 100 * float(np.mean(f <= r))))
        shares[zone] = (row[0][2], row[1][2])
        mark = "  <- predicted" if zone == ZONE else ""
        print(f"  {zone[0]:>3} to {zone[1]:<3}{row[0][0]:>15.0f}{row[0][1]:>18.0f}{row[0][2]:>20.1f} %{row[1][2]:>25.1f} %{mark}")
    print("\n  Size is in millionths of a degree, squared. A small share means an unusually silent sky.\n")
    return shares


def price_block():
    """What one sky can ever show, and whether the tilt of space ripples can decide."""
    print("Smallest change in ripple strength that one perfect sky could show (three errors clear):\n")
    print("  patches wider than   separate ripples   smallest change")
    floors = []
    for top in (5, 10, 30, 100, 1000):
        modes = (top + 1) ** 2 - 4
        floor = 300 * math.sqrt(2 / modes)
        floors.append((180 / top, modes, floor))
        print(f"  {180 / top:>6.1f} degrees{modes:>18,}{floor:>17.1f} %")
    ordinary = -R_LIMIT / 8
    gap = TILT_STRINGS - ordinary
    apart = gap / SKY_LIMIT_TILT
    ratio = math.exp(gap * LEVER)
    print(f"\nTilt of the ripples in space itself: strings {TILT_STRINGS:+.3f}, ordinary inflation {ordinary:+.4f} or closer to 0")
    print(f"  one perfect sky tells them apart by {apart:.1f} errors, which is not enough")
    print(f"  a detector in space at one wave a second would see {ratio:.1f} times the strength under strings\n")
    return floors, apart, ratio


def main(quick=False):
    print(toy_title(__file__))
    print()
    corr, parts, order, d, flat = rebuild_block(12 if quick else 24, rng(3))
    swap = likeness_block(corr, parts, order, d)
    print(f"In one line: space comes back from relations alone, and likeness would win from w = {swap:.2f}.\n")
    (first, second), vec = load_sky()
    skies = random_skies(vec, 300 if quick else 5000, rng(108)).astype(np.float32)
    edges = np.append(np.arange(0.0, 180.0, 5.0), 180.1)
    edges[0] = 0.5
    real, fake = matching_curves(vec, skies, first.astype(np.float32), second.astype(np.float32), edges)
    mid, width = 0.5 * (edges[1:] + edges[:-1]), np.abs(np.diff(np.cos(np.radians(edges))))
    shares = silence_block(real, fake, mid, width)
    _, apart, ratio = price_block()
    print(f"In one line: {shares[ZONE][0]:.1f} % of ordinary skies are as silent at 45 to 135 degrees; tilt {apart:.1f} errors from the sky, {ratio:.1f} times from space.\n")
    if quick:
        return
    fig, axes = plt.subplots(2, 2, figsize=(12, 9))
    axes = axes.ravel()
    n = len(parts)
    shuffled = rng(4).random((n, 2))
    for ax, xy, title in ((axes[0], shuffled, "Given: parts in no order at all"),
                          (axes[1], flat, "Rebuilt from shared information alone")):
        where = np.argsort(order, kind="stable")
        loop = np.append(where, where[0])
        ax.plot(xy[loop, 0], xy[loop, 1], color="grey", lw=0.6, alpha=0.6)
        ax.scatter(xy[:, 0], xy[:, 1], c=order, cmap="twilight", s=70, edgecolor="k", lw=0.4)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_title(title, fontsize=10)
    axes[1].set_aspect("equal")
    ax = axes[2]
    ax.axvspan(*ZONE, color="#e8f1ea", zorder=0)
    ax.fill_between(mid, *np.percentile(fake, [2.5, 97.5], axis=0), color="#c9c9c9", alpha=0.6, lw=0,
                    label="95 of 100 ordinary skies")
    ax.plot(mid, real, "o-", color="#2a6f97", ms=4, label="the real sky")
    ax.axhline(0, color="#444", lw=0.8)
    ax.set_ylim(-700, 1200)
    ax.set_xlim(0, 180)
    ax.set_xlabel("how far apart two patches are (degrees)")
    ax.set_ylabel("how much they go together")
    ax.set_title("The predicted zone of silence (green)", fontsize=10)
    ax.legend(fontsize=8)
    names = [f"{a}-{b}" for a, b in shares]
    vals = [v[0] for v in shares.values()]
    axes[3].barh(names[::-1], vals[::-1], color=["#8fa9b8"] * (len(vals) - 1) + ["#3f8f5f"])
    for i, v in enumerate(vals[::-1]):
        axes[3].text(v + 0.5, i, f"{v:.1f} %", va="center", fontsize=9)
    axes[3].set_xlim(0, max(vals) * 1.25)
    axes[3].set_xlabel("% of ordinary skies at least as silent")
    axes[3].set_title("The same test in other zones (degrees)", fontsize=10)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
