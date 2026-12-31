"""Level 5 - the oldest light against a living brain, both real, same questions.
Status: [Proposed here] for the comparison, a likeness test and not evidence; the data are published.

Sky: the WMAP satellite's 7-year map of the microwave background, 12,288 patches of 1.8
degrees, with our own galaxy masked out. Brain: 28 regions of one person's brain
followed by fMRI over 250 scans. Both small files ship inside public Python packages
(healpy 1.20.1 and nitime 0.12.1) and are copied into data/.

Question 1: do parts that sit far apart go together? Question 2: is anything left once
the strengths of the ripples are known, or is a scrambled twin just as good? Sky twins
are random skies with the standard model's ripple strengths. Brain twins keep every
region's own rhythm and scramble the timing. A ringing bell is the control: its far
sides go together perfectly, and nobody thinks a bell is a mind.
"""
import csv
import math
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from _common import np, plt, quick_flag, rng, savefig  # noqa: E402
from scipy.spatial import cKDTree  # noqa: E402

DATA = os.path.join(os.path.dirname(os.path.dirname(HERE)), "data")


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


def coarsen(v, mask, nside=16):
    fine, coarse = centres(32), centres(nside)
    owner = cKDTree(coarse).query(fine)[1]
    w = np.bincount(owner, mask, len(coarse))
    s = np.bincount(owner, v * mask, len(coarse))
    good = w >= 2.5
    return np.where(good, s / np.maximum(w, 1), 0), good, coarse


def no_drift(m, vec):
    """Take out the average and the one-sided slope, as our own motion would add one."""
    A = np.c_[np.ones(len(vec)), vec]
    return m - A @ np.linalg.lstsq(A, m.T, rcond=None)[0] if m.ndim == 1 else (m.T - A @ np.linalg.lstsq(A, m.T, rcond=None)[0]).T


def twins(vec, cl, n, r):
    """Random skies sharing the standard ripple strengths, on the same patches."""
    cosg = np.clip(vec @ vec.T, -1, 1)
    cov = np.zeros_like(cosg)
    smooth = math.radians(3.66) / math.sqrt(12)      # blur of averaging over one square patch
    before, now = np.ones_like(cosg), cosg.copy()
    for l in range(2, 131):
        before, now = now, ((2 * l - 1) * cosg * now - (l - 1) * before) / l     # Legendre recurrence
        cov += (2 * l + 1) / (4 * math.pi) * cl[l] * math.exp(-l * (l + 1) * smooth ** 2) * now
    w, u = np.linalg.eigh(cov)
    root = (u * np.sqrt(np.clip(w, 0, None))) @ u.T       # the one symmetric root, the same whichever way u's columns point
    return r.normal(size=(n, len(vec))) @ root


def ties(a, b, bins, k):
    """Average product of patch pairs in each band of separation."""
    prod = a[:, None] * b[None, :]
    return np.bincount(bins.ravel(), prod.ravel(), k) / np.bincount(bins.ravel(), minlength=k)


def kurt(x):
    x = x - x.mean(-1, keepdims=True)
    return (x ** 4).mean(-1) / (x ** 2).mean(-1) ** 2 - 3


def scramble(x, r, together=False):
    """Same strength at every rhythm, timing scrambled; together=True uses one scramble for all."""
    F = np.fft.rfft(x, axis=-1)
    ph = r.uniform(0, 2 * np.pi, F.shape[-1:] if together else F.shape)
    ph[..., 0] = 0
    if x.shape[-1] % 2 == 0:
        ph[..., -1] = 0
    return np.fft.irfft(np.abs(F) * np.exp(1j * (np.angle(F) + ph if together else ph)), x.shape[-1], axis=-1)


def main(quick=False):
    r = rng(47)
    n_twin = 100 if quick else 400
    raw = np.loadtxt(os.path.join(DATA, "section50_sky_map.tsv"))
    cls = np.loadtxt(os.path.join(DATA, "section50_standard_ripples.tsv"))
    ell, dl = cls[:, 0], cls[:, 1]
    cl = np.where(ell > 1, 2 * np.pi * dl / np.maximum(ell * (ell + 1), 1), 0)

    v, good, vec = coarsen(1000 * raw[:, 0], raw[:, 2])
    w, _, _ = coarsen(1000 * raw[:, 1], raw[:, 2])
    vec = vec[good]
    v, w = no_drift(v[good], vec), no_drift(w[good], vec)
    print(f"SKY: {good.sum()} patches used of {len(good)}; ripple {np.sqrt(np.mean(v * w)):.1f} millionths of a degree,")
    print(f"  or 1 part in {2.72548e6 / np.sqrt(np.mean(v * w)):,.0f} of 2.725 K; two separate detectors agree at r = {np.corrcoef(v, w)[0, 1]:.3f}")
    ang = np.degrees(np.arccos(np.clip(vec @ vec.T, -1, 1)))
    edges = np.array([0, 0.5, 6, 10, 15, 20, 30, 40, 60, 80, 100, 120, 140, 180.1])
    b = np.digitize(ang, edges) - 1
    k = len(edges) - 1
    sky = ties(v, w, b, k)
    sky /= sky[0]
    sims = no_drift(twins(vec, cl, n_twin, r), vec)
    tw = np.array([ties(s, s, b, k) for s in sims])
    abs_far = lambda c: np.sqrt(np.mean(c[..., 8:] ** 2, axis=-1))
    raw_far = abs_far(ties(v, w, b, k))
    sim_far = abs_far(tw)
    size = np.sqrt(tw[:, 0])
    print(f"  random skies ripple by {np.median(size):.1f} (95 %: {np.percentile(size, 2.5):.1f} to {np.percentile(size, 97.5):.1f}), so the real sky is on the quiet side")
    tw = tw / tw[:, :1]
    mid = 0.5 * (edges[1:] + edges[:-1])
    print("  separation (deg)   how much two patches go together   95 % of scrambled twins")
    for i in range(1, k):
        lo, hi = np.percentile(tw[:, i], [2.5, 97.5])
        print(f"  {edges[i]:5.0f} to {edges[i + 1]:4.0f}   {sky[i]:20.2f}   {lo:20.2f} to {hi:.2f}")
    print(f"  far ties (over 60 deg) weaker than in {100 * np.mean(sim_far > raw_far):.1f} % of twins (the known 'lack of correlation')")
    ks, kt = kurt(v), kurt(sims)
    print(f"  shape of the spread (kurtosis): sky {ks:+.3f}, twins {np.percentile(kt, 2.5):+.3f} to {np.percentile(kt, 97.5):+.3f}")

    rows = list(csv.reader(open(os.path.join(DATA, "section50_brain_regions.csv"))))
    names, X = rows[0], np.array(rows[1:], float).T
    t = np.linspace(-1, 1, X.shape[1])
    nuis = np.c_[np.ones_like(t), t, t * t, t ** 3, X[:3].T]
    X = X[3:]
    X = X - (nuis @ np.linalg.lstsq(nuis, X.T, rcond=None)[0]).T
    names = names[3:]
    pair = [(names.index("L" + s[1:]), i) for i, s in enumerate(names) if s[0] == "R" and "L" + s[1:] in names]
    R = np.corrcoef(X)
    iu = np.triu_indices(len(X), 1)
    is_pair = np.zeros_like(R, bool)
    for a, c in pair:
        is_pair[a, c] = is_pair[c, a] = True
    mirror, other = R[iu][is_pair[iu]], R[iu][~is_pair[iu]]
    twin_r = np.array([np.corrcoef(scramble(X, r))[iu] for _ in range(n_twin)])
    lim = np.percentile(np.abs(twin_r), 97.5)
    print(f"\nBRAIN: {len(X)} regions, {X.shape[1]} scans, slow drift and whole-brain signal removed")
    print(f"  mirror regions, left and right half ({len(mirror)} pairs): typical tie {np.median(mirror):.2f}, {np.sum(mirror > lim)} of {len(mirror)} beyond the twins")
    print(f"  all other pairs ({len(other)}): typical size {np.median(np.abs(other)):.2f}, {100 * np.mean(np.abs(other) > lim):.0f} % beyond the twins (chance 2.5 %)")
    together = np.array([np.corrcoef(scramble(X, r, True))[iu] for _ in range(20)])
    print(f"  twins that scramble time but keep regions in step keep the ties too (r = {np.corrcoef(together.mean(0), R[iu])[0, 1]:.3f}):")
    print("  so this slow measurement sees who goes with whom, not what is being thought")
    kx = kurt(X)
    kk = np.array([kurt(scramble(X, r)) for _ in range(n_twin)])
    out = np.mean((kx > np.percentile(kk, 97.5, axis=0)) | (kx < np.percentile(kk, 2.5, axis=0)))
    print(f"  shape of the spread: {100 * out:.0f} % of regions differ from their twins (chance 5 %)")
    print("\nCONTROL, a ringing bell: opposite sides go together at 1.00")

    # what the whole sky map holds, against one brain
    noise = (33 * math.pi / 10800) ** 2 * np.exp(ell * (ell + 1) * (math.radians(7.3 / 60) / 2.355) ** 2)
    keep = (ell >= 2) & (ell <= 2000)
    bits = np.sum(0.57 * (2 * ell[keep] + 1) / 2 * np.log2(1 + cl[keep] / noise[keep]))
    modes = np.sum(0.57 * (2 * ell[keep] + 1) * (cl[keep] / (cl[keep] + noise[keep])) ** 2)
    print(f"\nHow much the best full-sky temperature map can say: {modes:,.0f} separate ripples, {bits:.2e} bits")
    print(f"  one brain's wiring is put at 4.70e14 bits (section 35), {4.7e14 / bits:.1e} times more")

    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.8), sharey=True, gridspec_kw={"width_ratios": [1.5, 1]})
    ax.fill_between(mid[1:], *np.percentile(tw[:, 1:], [2.5, 97.5], axis=0), color="#bbb", alpha=0.45, lw=0, label="random skies")
    ax.plot(mid[1:], sky[1:], "o-", color="#2a78d6", lw=2, label="the real sky")
    ax.axhline(0, color="#444", lw=0.8)
    ax.set_xlabel("how far apart the two patches of sky are (degrees)")
    ax.set_ylabel("how much the two parts go together")
    ax.set_title("Oldest light: only neighbours match", fontsize=11, loc="left")
    ax.legend(frameon=False, fontsize=9)
    jit = r.uniform(-0.18, 0.18, len(other))
    bx.axhspan(-lim, lim, color="#bbb", alpha=0.45, lw=0)
    bx.text(0.2, -lim - 0.03, "grey: what chance gives", fontsize=9, color="#777", ha="center", va="top")
    bx.plot(1 + jit, other, ".", color="#8a8a86", ms=4)
    bx.plot(r.uniform(-0.1, 0.1, len(mirror)), mirror, "o", color="#e0662f", ms=8)
    bx.set_xticks([0, 1], ["same region,\nleft and right side", "all other\npairs"])
    bx.set_xlim(-0.5, 1.5)
    bx.axhline(0, color="#444", lw=0.8)
    bx.set_title("Living brain: far parts match", fontsize=11, loc="left")
    for a in (ax, bx):
        a.grid(axis="y", color="#e6e6e2", lw=0.8)
        a.set_ylim(-0.75, 1.02)
        for s in ("top", "right"):
            a.spines[s].set_visible(False)
    fig.suptitle("[Proposed here] The oldest light has ripples but no long-distance ties", fontsize=12, x=0.01, ha="left")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
