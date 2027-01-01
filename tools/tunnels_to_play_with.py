"""Make the page docs/tunnels-to-play-with.html: pick a tunnel, slide along it, and see it from inside and from its side.
Status: [Proposed here].

  python tools/tunnels_to_play_with.py          # makes the page, about a minute and a half on four cores
  python tools/tunnels_to_play_with.py --size   # the same, and says what takes the room

The page holds no formula of its own. Every tunnel is worked out here, at STEPS places along the way, by the same
functions that draw the still pictures (tunnel_views.py and tunnel_sides.py), and the page fades from one place to
the next. Inside views are kept as small grey pictures and coloured by the page. Side views are kept as lines and
shapes, so they stay sharp at any size. The page is one file, loads nothing from anywhere, and keeps nothing.

The words and the working parts are in docs/source/tunnels_to_play_with.html; this fills in the data.
tests/test_play_pages.py takes the finished page apart again and compares it with the programs.
"""
import base64
import glob
import io
import json
import os
import re
import sys
from concurrent.futures import ProcessPoolExecutor

import every_tunnel as et
from build_readme import tunnel_apart
from tunnel_facts import F
import tunnel_sides as sides
import tunnel_views as views
from tunnel_views import ROOT, np

from _common import plt, toy_title  # noqa: E402
from matplotlib.collections import PathCollection, PolyCollection  # noqa: E402
from matplotlib.colors import to_hex, to_rgba  # noqa: E402
from matplotlib.image import AxesImage  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Polygon  # noqa: E402
from matplotlib.text import Annotation, Text  # noqa: E402
from PIL import Image  # noqa: E402

STEPS, ACROSS, DOTS = 25, 5, 288                 # places along the way; how they are tiled; dots across one round view
WIDE, HIGH = 1600, 1000                          # the side view's own units
PT = WIDE / 680 * 100 / 72                       # one printer's point of the still pictures, in those units
SOURCE = os.path.join(ROOT, "docs", "source", "tunnels_to_play_with.html")
PAGE = os.path.join(ROOT, "docs", "tunnels-to-play-with.html")
STUDY = "https://github.com/samderenzis/physics-of-consciousness/blob/main/study/"


def places():
    return np.linspace(0, 1, STEPS)


def webp(grey, quality):
    buf = io.BytesIO()
    Image.fromarray(grey).save(buf, "WEBP", quality=quality, method=6)
    return base64.b64encode(buf.getvalue()).decode()


def grey_view(key, u, n=DOTS):
    """One inside view as grey levels, worked out at twice the size and averaged, which smooths its edges."""
    if key == "lost_bearings":                   # the average of 90 swimming views: smooth already, and slow
        return (np.clip(views.lost_bearings(float(u), views.Window(n)), 0, 1) * 255 + 0.5).astype(np.uint8)
    W = views.Window(2 * n)
    z = np.clip(getattr(views, key)(float(u), W), 0, 1)
    return (z.reshape(n, 2, n, 2).mean((1, 3)) * 255 + 0.5).astype(np.uint8)


# --- the side view, as a list of lines and shapes ---------------------------------------------------------
def units(xy):
    """Dots of the drawing to the page's units, counted from the top left."""
    xy = np.asarray(xy, float)
    return np.c_[xy[:, 0] * WIDE / 680, HIGH - xy[:, 1] * HIGH / 425]


def trail(path, to_dots):
    """A path as the short text a browser draws, with the points that change nothing left out."""
    lines = []
    for run in path.cleaned(transform=to_dots, remove_nans=True, simplify=True, curves=False).to_polygons(closed_only=False):
        p = np.clip(np.round(units(run)), -400, 2000).astype(int)
        p = p[np.r_[True, np.any(np.diff(p, axis=0) != 0, axis=1)]]
        d = np.diff(p, axis=0)
        lines.append(f"M{p[0, 0]} {p[0, 1]}l" + " ".join(f"{a} {b}" for a, b in d) if len(d) else f"M{p[0, 0]} {p[0, 1]}h0")
    return "".join(lines)


def seen_through(colour, alpha):
    r = to_rgba(colour, alpha)
    return to_hex(r[:3]), round(float(r[3]), 3)


def shapes(key, u):
    """Draw one side view and read back everything on it, from the lowest layer up."""
    fig = plt.figure(figsize=(6.8, 4.25), dpi=100)
    ax = fig.add_axes((0, 0, 1, 1))
    sides.frame(ax)
    getattr(sides, key)(ax, float(u))
    sides.frame(ax)
    fig.canvas.draw()
    out = []
    skip = {ax.patch, ax.title, ax._left_title, ax._right_title, *ax.spines.values(), ax.xaxis, ax.yaxis}
    for art in sorted((a for a in ax.get_children() if a not in skip), key=lambda a: a.get_zorder()):
        if isinstance(art, Annotation):
            a, b = units(ax.transData.transform([art.xyann, art.xy])).round().astype(int).tolist()
            arrow = art.arrowprops
            out.append(["a", to_hex(arrow["color"]), round(arrow.get("lw", 1.5) * PT, 1), *a, *b, arrow.get("arrowstyle", "-|>")])
        elif isinstance(art, Text):
            x, y = units(ax.transData.transform([art.get_position()]))[0].round().astype(int).tolist()
            out.append(["t", to_hex(art.get_color()), round(art.get_fontsize() * PT), x, y, art.get_ha(), art.get_text(), int(art.get_bbox_patch() is not None)])
        elif isinstance(art, Line2D):
            colour, alpha = seen_through(art.get_color(), art.get_alpha())
            if art.get_marker() not in ("None", None, "", " "):
                p = units(ax.transData.transform(art.get_xydata())).round().astype(int)
                out.append(["o", colour, alpha, round(art.get_markersize() / 2 * PT, 1), to_hex(art.get_markeredgecolor()),
                            round(art.get_markeredgewidth() * PT, 1), p.ravel().tolist()])
            if art.get_linestyle() != "None":
                dash = 0 if art.get_linestyle() == "-" else [round(3.7 * art.get_linewidth() * PT), round(1.6 * art.get_linewidth() * PT)]
                out.append(["l", colour, alpha, round(art.get_linewidth() * PT, 1), dash, trail(art.get_path(), ax.transData)])
        elif isinstance(art, PathCollection):
            p = units(art.get_offset_transform().transform(art.get_offsets())).round().astype(int)
            inside = (p[:, 0] > -20) & (p[:, 0] < WIDE + 20) & (p[:, 1] > -20) & (p[:, 1] < HIGH + 20)
            r = np.broadcast_to(np.sqrt(art.get_sizes()) / 2 * PT, len(p)).round(1)
            faces = np.broadcast_to(art.get_facecolors(), (len(p), 4))
            for size, face in sorted({(float(a), tuple(f)) for a, f in zip(r, faces.round(3).tolist())}):
                who = inside & (r == size) & np.all(faces.round(3) == face, axis=1)
                if who.any():
                    out.append(["o", to_hex(face[:3]), round(face[3], 3), size, "", 0, p[who].ravel().tolist()])
        elif isinstance(art, (PolyCollection, Polygon)):
            face = art.get_facecolor() if isinstance(art, Polygon) else art.get_facecolors()[0]
            for path in [art.get_path()] if isinstance(art, Polygon) else art.get_paths():
                if len(path.vertices) and face[3] > 0:
                    out.append(["f", to_hex(face[:3]), round(float(face[3]), 3), trail(path, ax.transData)])
        elif isinstance(art, AxesImage):
            x0, x1, y0, y1 = art.get_extent()
            (a, d), (b, c) = units(ax.transData.transform([[x0, y0], [x1, y1]])).round().astype(int).tolist()
            z = np.asarray(art.get_array())
            if z.ndim == 3:                          # a glow: one colour, brighter toward one side
                stops = [round(float(v), 3) for v in np.interp(np.linspace(0, 1, 9), np.linspace(0, 1, z.shape[1]), z[0, :, 3])]
                out.append(["g", to_hex(z[0, 0, :3]), a, c, b, d, stops])
            else:
                z = np.clip(np.asarray(art.norm(z), float), 0, 1)
                z = z[::-1] if art.origin == "lower" else z
                small = Image.fromarray((z * 255).astype(np.uint8)).resize((min(z.shape[1], 440), max(1, min(z.shape[0], 400))), Image.Resampling.BILINEAR)
                out.append(["i", a, c, b, d, webp(np.asarray(small), 60)])
        else:
            raise TypeError(f"{key}: no way to keep a {type(art).__name__}")
    plt.close(fig)
    return out


def plain(words):
    """The list's words without their links; the page gives its own."""
    return re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", words)


def section_pages():
    names = [os.path.basename(p)[:-3] for p in glob.glob(os.path.join(ROOT, "study", "[0-9][0-9]-*.md"))]
    return {str(int(n[:2])): STUDY + n + ".md" for n in names}


def pack(row):
    """Everything the page needs to know about one tunnel."""
    key = row["key"]
    grid = np.zeros((ACROSS * DOTS, STEPS // ACROSS * DOTS), np.uint8)
    for k, u in enumerate(places()):
        i, j = (k // ACROSS) * DOTS, (k % ACROSS) * DOTS
        grid[i:i + DOTS, j:j + DOTS] = grey_view(key, u)
    kept, ids, frames = [], {}, []
    for u in places():
        frame = []
        for item in shapes(key, u):
            name = json.dumps(item)
            if name not in ids:
                ids[name] = len(kept)
                kept.append(item)
            frame.append(ids[name])
        frames.append(frame)
    light = [round(min(float(et.WIDTH[key](u)), 180.0), 1) for u in places()] if key in et.WIDTH else None
    return {"key": key, "kind": row["kind"], "name": row["name"], "state": row["state"], "note": plain(row["note"]), "inside": plain(row["inside"]),
            "side": plain(row["side"]), "verdict": plain(row["verdict"]), "sections": row["sections"].split(), "from": et.MOMENT[key],
            "apart": [F[key]["alike"], *tunnel_apart(key)[:3]], "glow": tunnel_apart(key)[3],
            "title": et.OWN_TITLE.get(key, et.SIDE_TITLE[row["kind"]]), "light": light, "kept": kept, "frames": frames, "view": webp(grid, 55)}


def small_ones(rows, n=72):
    """A strip of all of them, small, to pick from."""
    return webp(np.hstack([grey_view(r["key"], et.MOMENT[r["key"]], n) for r in rows]), 70)


def ramp():
    return "".join(to_hex(c)[1:] for c in plt.get_cmap("inferno")(np.linspace(0, 1, 64)))


def main():
    rows = et.tunnels()
    print(toy_title(__file__))
    with ProcessPoolExecutor(max_workers=min(4, os.cpu_count() or 1)) as crew:
        packed = list(crew.map(pack, rows))
    data = {"steps": STEPS, "across": ACROSS, "dots": DOTS, "ramp": ramp(), "pages": section_pages(), "small": small_ones(rows), "tunnels": packed}
    with open(SOURCE, encoding="utf-8") as fh:
        page = fh.read()
    assert page.count("/*DATA*/") == 1
    text = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    with open(PAGE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page.replace("/*DATA*/", text))
    if "--size" in sys.argv:
        for p in packed:
            print(f"  {p['name']:24s} inside {len(p['view']) // 1024:4d} KB   side {len(json.dumps([p['kept'], p['frames']])) // 1024:4d} KB   {len(p['kept'])} shapes")
    print(f"  {len(packed)} tunnels at {STEPS} places each -> {os.path.relpath(PAGE, ROOT)}, {os.path.getsize(PAGE) / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
