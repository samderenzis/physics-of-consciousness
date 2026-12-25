"""Level 1 - the cosmic web and a neural tissue slice as graphs, with the right null.
Status: [Established] (labels as in the README's label table).

ESTABLISHED METHODS, applied to the comparison of Vazza & Feletti (2020,
Frontiers in Physics 8, 525731). They built graphs from density peaks in
slices of cerebellum and cortex and of a cosmological simulation, linked
peaks closer than a fixed length, and found similar mean degree
(cerebellum 1.9-3.7, cortex 4.6-5.4, cosmic web 3.8-4.1) and clustering
(peaks at C = 0.1-0.4), far above a non-spatial random (Erdos-Renyi) graph.

This toy repeats the construction on three 2D point sets:
  * a cosmic web from the Zel'dovich approximation, x = q - D grad(phi),
    with a Gaussian random potential (nodes = density peaks);
  * a "neural slice": cell bodies placed with a hard-core exclusion
    (somata cannot overlap) and gathered in loose columns;
  * a spatial null: Poisson points (a random geometric graph);
and compares each with the non-spatial Erdos-Renyi null of the same mean
degree. The point: most of the shared statistics come from building a
graph out of nearby points, which any spatial point set does; the right
null for "same mechanism" is the random geometric graph, not Erdos-Renyi.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, rng  # noqa: E402


def zeldovich(g, n=128, slope=-2.0, kcut=20.0, D=1.0):
    """2D Zel'dovich displacement of a particle grid; returns particle positions in [0,1)^2."""
    k = np.fft.fftfreq(n, d=1.0 / n)
    kx, ky = np.meshgrid(k, k, indexing="ij")
    k2 = kx ** 2 + ky ** 2
    k2[0, 0] = 1.0
    amp = np.sqrt(k2 ** (slope / 2) * np.exp(-k2 / kcut ** 2))
    amp[0, 0] = 0.0
    delta = np.fft.ifft2(amp * (g.normal(size=(n, n)) + 1j * g.normal(size=(n, n)))).real
    delta /= delta.std()
    dk = np.fft.fft2(delta)
    phik = -dk / (4 * np.pi ** 2 * k2)                  # laplacian(phi) = delta (box units)
    psx = np.fft.ifft2(-1j * 2 * np.pi * kx * phik).real
    psy = np.fft.ifft2(-1j * 2 * np.pi * ky * phik).real
    q = (np.indices((n, n)) + 0.5) / n
    scale = D / (np.std(np.hypot(psx, psy)) * n)        # rms displacement D grid cells
    x = (q[0] - scale * psx) % 1.0
    y = (q[1] - scale * psy) % 1.0
    return np.c_[x.ravel(), y.ravel()]


def density(pts, m=128, smooth=1.0):
    H, _, _ = np.histogram2d(pts[:, 0], pts[:, 1], bins=m, range=[[0, 1], [0, 1]])
    if smooth:
        k = np.fft.fftfreq(m)
        kx, ky = np.meshgrid(k, k, indexing="ij")
        H = np.fft.ifft2(np.fft.fft2(H) * np.exp(-0.5 * (kx ** 2 + ky ** 2) * (2 * np.pi * smooth) ** 2)).real
    return H


def peaks(H, thresh):
    m = H.shape[0]
    nb = [np.roll(np.roll(H, i, 0), j, 1) for i in (-1, 0, 1) for j in (-1, 0, 1) if (i, j) != (0, 0)]
    is_pk = (H > np.max(nb, axis=0)) & (H > thresh)
    ii, jj = np.nonzero(is_pk)
    return (np.c_[ii, jj] + 0.5) / m


def neural_slice(g, n_target):
    """Somata in loose columns with hard-core exclusion."""
    centres = g.random((max(4, n_target // 25), 2))
    pts = []
    rmin = 0.35 / np.sqrt(n_target)
    tries = 0
    while len(pts) < n_target and tries < 200 * n_target:
        tries += 1
        c = centres[g.integers(len(centres))] if g.random() < 0.7 else g.random(2)
        p = (c + g.normal(0, 0.06, 2)) % 1.0
        if pts:
            d = np.abs(np.array(pts) - p)
            d = np.minimum(d, 1 - d)
            if np.min(np.hypot(d[:, 0], d[:, 1])) < rmin:
                continue
        pts.append(p)
    return np.array(pts)


def adjacency(pts, ell):
    d = np.abs(pts[:, None, :] - pts[None, :, :])
    d = np.minimum(d, 1 - d)                             # periodic box
    r = np.hypot(d[..., 0], d[..., 1])
    A = (r < ell) & ~np.eye(len(pts), dtype=bool)
    return A.astype(float)


def stats(A):
    k = A.sum(1)
    tri = np.einsum("ij,jk,ki->i", A, A, A) / 2
    pairs = k * (k - 1) / 2
    C = np.mean(np.where(pairs > 0, tri / np.maximum(pairs, 1), 0.0))
    n = len(A)
    nbrs = [np.nonzero(A[i])[0] for i in range(n)]
    lens = []
    for s in range(0, n, max(1, n // 60)):
        dist = -np.ones(n, int)
        dist[s] = 0
        front = [s]
        while front:
            nxt = []
            for u in front:
                for v in nbrs[u]:
                    if dist[v] < 0:
                        dist[v] = dist[u] + 1
                        nxt.append(v)
            front = nxt
        lens.extend(dist[dist > 0])
    giant = len(lens) / (len(range(0, n, max(1, n // 60))) * (n - 1))
    return k.mean(), k.std(), C, (np.mean(lens) if lens else np.nan), giant


def spectrum_slope(pts, m=128):
    H = density(pts, m, smooth=0)
    H = H / H.mean() - 1
    P = np.abs(np.fft.fft2(H)) ** 2
    k = np.fft.fftfreq(m, d=1.0 / m)
    kk = np.hypot(*np.meshgrid(k, k, indexing="ij")).ravel()
    bins = np.logspace(0.3, 1.5, 9)
    idx = np.digitize(kk, bins)
    Pk = np.array([P.ravel()[idx == i].mean() for i in range(1, len(bins))])
    kc = np.sqrt(bins[1:] * bins[:-1])
    return np.polyfit(np.log(kc), np.log(Pk), 1)[0], kc, Pk


def build(quick=False, seed=19):
    g = rng(seed)
    web = zeldovich(g, n=96 if quick else 160, D=1.6)
    H = density(web, 128, smooth=1.0)
    nodes_web = peaks(H, np.percentile(H, 75))
    n = len(nodes_web)
    sets = {"cosmic web (Zel'dovich peaks)": nodes_web,
            "neural slice (somata, columns)": neural_slice(g, n),
            "spatial null (Poisson points)": g.random((n, 2))}
    return sets, web


def main(quick=False):
    sets, web = build(quick)
    n = len(next(iter(sets.values())))
    ell = 1.25 / np.sqrt(n)                              # linking length: 1.25 mean spacings
    print(f"{n} nodes per set; linking length {ell:.4f} box = 1.25 mean spacings")
    print(f"{'set':34s} {'<k>':>5s} {'sd(k)':>6s} {'C':>6s} {'path':>6s} {'reach':>6s} {'P(k) slope':>10s}")
    rows = {}
    for name, pts in sets.items():
        kbar, ksd, C, path, reach = stats(adjacency(pts, ell))
        sl = spectrum_slope(pts)[0]
        rows[name] = (kbar, C)
        print(f"{name:34s} {kbar:5.2f} {ksd:6.2f} {C:6.3f} {path:6.2f} {reach:6.1%} {sl:10.2f}")
    kmean = np.mean([r[0] for r in rows.values()])
    print(f"{'Erdos-Renyi, same n and <k>':34s} {kmean:5.2f} {np.sqrt(kmean):6.2f} {kmean / n:6.3f}   (C = <k>/n)")
    print("all three spatial sets sit far above Erdos-Renyi in clustering; the cosmic and neural sets")
    print("differ from the Poisson null mainly through how clumped their points are, which many processes produce")
    fig, ax = plt.subplots(1, 4, figsize=(15, 4))
    ax[0].plot(web[:, 0], web[:, 1], ",", alpha=0.4)
    ax[0].set(title="Zel'dovich cosmic web (particles)", xticks=[], yticks=[])
    for a, (name, pts) in zip(ax[1:], sets.items()):
        A = adjacency(pts, ell)
        i, j = np.nonzero(np.triu(A))
        for u, v in zip(i, j):
            if np.all(np.abs(pts[u] - pts[v]) < 0.5):
                a.plot(*np.c_[pts[u], pts[v]], "k-", lw=0.4)
        a.plot(pts[:, 0], pts[:, 1], ".", ms=3)
        a.set(title=name, xticks=[], yticks=[])
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
