"""Draw every tunnel in the study, from inside and from the side.
Status: [Proposed here].

  python tools/every_tunnel.py            # every picture, about a minute
  python tools/every_tunnel.py --numbers  # only the numbers, no pictures
  python tools/every_tunnel.py wormhole   # one tunnel

docs/source/tunnels.tsv lists the tunnels, one to a line, with the words about each. tunnel_views.py works out
the inside views and tunnel_sides.py the sides. This joins the three and writes, for each tunnel, a small card
for the front page and a pair of pictures for the page study/every-tunnel.md. It also draws all of them in one
picture, and two that move: going_in.gif for the front page and moving_in.gif for the page of every tunnel.

To add a tunnel: a line in tunnels.tsv, a function of the same name in tunnel_views.py and in tunnel_sides.py,
its facts in tunnel_facts.py, and its moment in MOMENT below.
"""
import csv
import io
import os
import sys
import textwrap

import tunnel_sides as sides
import tunnel_views as views
from tunnel_views import ROOT, Window, np

from _common import FIG_DIR, plt, toy_title  # noqa: E402  (tunnel_views has put toys/ on the path)
from matplotlib.patches import FancyBboxPatch  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

OUT = os.path.join(FIG_DIR, "tunnels")
GROUND, INK, SOFT = sides.GROUND, sides.INK, sides.SOFT
STATE = {"open": ("#58d68d", "still standing"), "partly": ("#ffcf5c", "works, with a catch"), "no": ("#ff7a6b", "didn't hold up")}
SIDE_TITLE = {"head": "no outside: what the brain does", "way": "from the side", "light": "the path of the light", "edge": "from the side"}
OWN_TITLE = {"two_points": "your sense of direction", "shrinking_sight": "the eye, from the side", "sight_returning": "the eye, from the side",
             "own_wake": "the model, from above", "thin_slice": "a flat version, from above",
             "quiet_side": "the noise, and what it hides",
             "own_motion": "the brain's motion cells"}

# The moment each still picture shows: how far through the experience, 0 to 1.
MOMENT = {
    "brain_wave": 0.80, "funnel": 0.5, "spiral": 0.5, "rising_noise": 0.25, "many_maps": 0.86, "lost_station": 0.62,
    "shrinking_sight": 0.78, "sight_returning": 0.72, "own_wake": 0.5, "lost_bearings": 0.55, "two_points": 0.6,
    "wormhole": 0.84, "throat": 0.72, "pinched_bridge": 0.55, "wind": 0.93, "drops": 0.02, "coming_apart": 0.57,
    "budding": 0.55, "doorway": 0.30, "last_road": 0.35, "crack": 0.55, "squeezed_link": 0.80, "open_both_ways": 0.86,
    "hovering": 0.88, "free_fall": 0.22, "inner_horizon": 0.45, "high_speed": 0.80, "photon_ring": 0.72, "climbing_out": 0.32,
    "through_levels": 0.66, "stretching_room": 0.15, "fish_window": 0.74, "fog": 0.93, "bubble": 0.5, "one_way": 0.5, "thin_slice": 0.42,
    "quiet_side": 0.6, "quiet_between": 0.36, "two_halves": 0.45,
    "own_motion": 0.9, "shiny_pipe": 0.30, "whirlpool": 0.50}

# How wide the light is, in degrees from its middle to its rim, for the tunnels that have one round light.
WIDTH = {
    "brain_wave": views.wave_edge, "rising_noise": views.noise_edge, "many_maps": lambda u: views.size40("N1", u),
    "lost_station": lambda u: views.size40("N2", u), "shrinking_sight": lambda u: 90 * (1 - 0.95 * u),
    "sight_returning": lambda u: views.size40("N5", u),
    "wormhole": lambda u: np.degrees(np.arcsin(1 / np.hypot(views.wormhole_at(u), 1))),
    "throat": lambda u: np.degrees(np.arctan2(views.opening_throat(u)[0], -views.opening_throat(u)[1])),
    "wind": lambda u: views.size40("N3", u), "drops": lambda u: views.size40("N7", u),
    "coming_apart": lambda u: views.light_through(*views.along(views.fading_links(), u)),
    "budding": lambda u: views.light_through(*views.along(views.bud(), u)),
    "doorway": lambda u: views.light_through(*views.along(views.gate(), u)),
    "squeezed_link": views.squeezed_edge, "open_both_ways": lambda u: np.degrees(np.arctan(1 / (14 * (1 - u) + 0.35))),
    "hovering": views.hover_edge, "high_speed": views.speed_edge, "climbing_out": lambda u: views.size40("N4", u),
    "through_levels": views.levels_edge, "fish_window": views.window_edge, "fog": lambda u: views.size40("N6", u),
    "bubble": views.bubble_edge, "quiet_side": views.quiet_side_edge, "quiet_between": views.quiet_between_edge, "two_halves": views.two_halves_edge, "shiny_pipe": views.shiny_edge, "whirlpool": views.pool_edge}


def tunnels():
    """The list, one dictionary to a tunnel, in the order of the file."""
    with open(os.path.join(ROOT, "docs", "source", "tunnels.tsv"), encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE))


def small_file(picture, path, colours):
    """Save with few colours: these are read on phones, and the repository has a budget for pictures."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    clear = np.asarray(picture)[..., 3] < 128
    ground = Image.new("RGBA", picture.size, GROUND)
    ground.alpha_composite(picture)
    few = ground.convert("RGB").quantize(colours, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    dots = np.asarray(few).copy()
    dots[clear] = 255                                           # the one colour that is see-through: outside the round corners
    out = Image.fromarray(dots, "P")
    out.putpalette((few.getpalette() + [0] * 768)[:768])
    out.save(path, optimize=True, transparency=255)


def colours_of(view, W, n):
    """Paint one inside view and shrink it, which smooths its edges. Outside the window is see-through."""
    rgba = plt.get_cmap("inferno")(np.clip(view, 0, 1))
    rgba[..., 3] = W.ok
    big = Image.fromarray((rgba * 255).astype(np.uint8), "RGBA")
    round_ = Image.new("L", (4 * n, 4 * n), 0)
    ImageDraw.Draw(round_).ellipse((6, 6, 4 * n - 7, 4 * n - 7), fill=255)
    big = big.resize((n, n), Image.Resampling.LANCZOS)
    big.putalpha(round_.resize((n, n), Image.Resampling.LANCZOS))
    return big


def inside(key, u, n):
    W = Window(2 * n)
    return colours_of(getattr(views, key)(u, W), W, n)


def drawn(fig, dpi):
    buf = io.BytesIO()
    fig.savefig(buf, dpi=dpi, transparent=True)
    plt.close(fig)
    buf.seek(0)
    return Image.open(buf).convert("RGBA")


def mark(ax, x, y, state, r):
    """A tick, a half and a cross, so that nobody has to tell green from red."""
    colour = STATE[state][0]
    t = np.linspace(0, 2 * np.pi, 90)
    ax.fill(x + r * np.cos(t), y + r * np.sin(t), color=GROUND, zorder=20)
    ax.plot(x + r * np.cos(t), y + r * np.sin(t), color=colour, lw=2.4, zorder=21)
    if state == "open":
        ax.plot([x - 0.45 * r, x - 0.1 * r, x + 0.5 * r], [y, y - 0.38 * r, y + 0.42 * r], color=colour, lw=3.2, zorder=22, solid_capstyle="round")
    elif state == "partly":
        q = np.linspace(np.pi / 2, 3 * np.pi / 2, 60)
        ax.fill(x + 0.98 * r * np.cos(q), y + 0.98 * r * np.sin(q), color=colour, zorder=22, lw=0)
    else:
        for s in (-1, 1):
            ax.plot([x - 0.38 * r, x + 0.38 * r], [y - s * 0.38 * r, y + s * 0.38 * r], color=colour, lw=3.2, zorder=22, solid_capstyle="round")


def card(row):
    """The small card of the front page: 321 dots across, shown at a third of that."""
    w, h = 321, 408
    fig = plt.figure(figsize=(w / 100, h / 100))
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set(xlim=(0, w), ylim=(0, h))
    ax.axis("off")
    ax.add_patch(FancyBboxPatch((3, 3), w - 6, h - 6, boxstyle="round,pad=0,rounding_size=24", fc=GROUND, ec="#3a3156", lw=1.4))
    words = textwrap.wrap(row["name"], 15)
    for k, line in enumerate(words):
        ax.text(w / 2, 56 + 19 * (len(words) - 1) - 39 * k, line, color=INK, fontsize=25, ha="center", va="center")
    base = drawn(fig, 100)
    t = np.linspace(0, 2 * np.pi, 200)
    pic = inside(row["key"], MOMENT[row["key"]], 280)
    face = Image.new("RGBA", base.size, (0, 0, 0, 0))
    face.paste(pic, (20, 18), pic)
    under = base.copy()
    under.alpha_composite(face)
    fig = plt.figure(figsize=(w / 100, h / 100))                 # the mark goes over the picture
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set(xlim=(0, w), ylim=(0, h))
    ax.axis("off")
    ax.plot(160 + 140.5 * np.cos(t), 250 + 140.5 * np.sin(t), color="#4d4270", lw=1.2)
    mark(ax, 275, 128, row["state"], 23)
    under.alpha_composite(drawn(fig, 100))
    small_file(under, os.path.join(OUT, "card_" + row["key"] + ".png"), 250)


def pair(row):
    """Inside on the left, side on the right, on one dark panel."""
    w, h, u = 1200, 556, MOMENT[row["key"]]
    fig = plt.figure(figsize=(w / 100, h / 100))
    back = fig.add_axes((0, 0, 1, 1))
    back.set(xlim=(0, w), ylim=(0, h))
    back.axis("off")
    back.add_patch(FancyBboxPatch((3, 3), w - 6, h - 6, boxstyle="round,pad=0,rounding_size=26", fc=GROUND, ec="#3a3156", lw=1.4))
    back.text(248, h - 40, "from inside", color=SOFT, fontsize=24, ha="center", va="center")
    title = OWN_TITLE.get(row["key"], SIDE_TITLE[row["kind"]])
    back.text(832, h - 40, title, color=SOFT, fontsize=24, ha="center", va="center")
    ax = fig.add_axes((492 / w, 34 / h, 680 / w, 425 / h))
    sides.frame(ax)
    getattr(sides, row["key"])(ax, u)
    sides.frame(ax)
    picture = drawn(fig, 100)
    pic = inside(row["key"], u, 440)
    picture.paste(pic, (28, 90), pic)
    small_file(picture, os.path.join(OUT, "pair_" + row["key"] + ".png"), 250)


MOVING = [("brain_wave", "the brain's wave"), ("wormhole", "a wormhole"), ("squeezed_link", "a squeezed link"), ("fish_window", "a window"),
          ("lost_station", "the brain's static"), ("throat", "a throat"), ("hovering", "above a black hole"), ("high_speed", "near light speed")]


def moving(frames=34, across=4, n=192):
    """Eight ways in, moving together. The light grows in six and shrinks in the two that physics rules out for that reason."""
    gap, foot = 14, 34
    w, h = across * (n + gap) + gap, 2 * (n + gap + foot) + gap
    fig = plt.figure(figsize=(w / 100, h / 100))
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set(xlim=(0, w), ylim=(h, 0))
    ax.axis("off")
    ax.add_patch(FancyBboxPatch((0, 0), w, h, boxstyle="square,pad=0", fc=GROUND, ec=GROUND))
    spots = []
    for k, (key, name) in enumerate(MOVING):
        x, y = gap + (k % across) * (n + gap), gap + (k // across) * (n + gap + foot)
        spots.append((key, x, y))
        ax.text(x + n / 2, y + n + 20, name, color=INK, fontsize=12.5, ha="center", va="center")
    base = drawn(fig, 100)
    film = []
    for t in range(frames):
        u = 0.02 + 0.96 * t / (frames - 1)
        f = base.copy()
        for key, x, y in spots:
            pic = inside(key, u, n)
            f.paste(pic, (x, y), pic)
        film.append(f.convert("RGB"))
    ramp = (plt.get_cmap("inferno")(np.linspace(0, 1, 54))[:, :3] * 255).astype(int)
    greys = [[13 + int(q * (241 - 13)), 10 + int(q * (237 - 10)), 23 + int(q * (249 - 23))] for q in np.linspace(0, 1, 10)]
    few = Image.new("P", (1, 1))                                # one set of colours for every frame keeps it steady and small
    few.putpalette([int(v) for row in [*ramp, *greys] for v in row])
    film = [f.quantize(palette=few, dither=Image.Dither.NONE) for f in film]
    times = [110] * frames
    times[0], times[-1] = 700, 1600
    os.makedirs(OUT, exist_ok=True)
    film[0].save(os.path.join(OUT, "moving_in.gif"), save_all=True, append_images=film[1:], duration=times, loop=0, optimize=True, disposal=1)


GOING_IN = ["brain_wave", "wormhole", "hovering"]              # one of each verdict, for the top of the front page


def going_in(steps=20):
    """Three ways in, one after another: what you see, where you are, and what became of the idea."""
    w, h, n, rows = 800, 520, 372, {r["key"]: r for r in tunnels()}
    film, times = [], []
    sides.ONLY_YOU.append(True)                                  # this is read on phones, where the other labels would be too small
    for key in GOING_IN:
        r, first, last = rows[key], 0.02, 0.97
        for t in range(steps + 1):
            done = t == steps
            u = first + (last - first) * min(t, steps - 1) / (steps - 1)
            fig = plt.figure(figsize=(w / 100, h / 100), facecolor=GROUND)
            back = fig.add_axes((0, 0, 1, 1))
            back.set(xlim=(0, w), ylim=(0, h))
            back.axis("off")
            back.text(24, h - 38, r["name"], color=INK, fontsize=25, ha="left", va="center", weight="bold")
            title = {"head": "the brain's map of sight", "way": "from the side", "light": "the path of the light"}[r["kind"]]
            back.text(24 + n / 2, h - 92, "what you see", color=SOFT, fontsize=17, ha="center", va="center")
            back.text(600, h - 92, title, color=SOFT, fontsize=17, ha="center", va="center")
            back.plot([424, 776], [92, 92], color="#4d4270", lw=5, solid_capstyle="round")
            back.plot([424, 424 + 352 * u], [92, 92], color=sides.LIGHT, lw=5, solid_capstyle="round")
            back.plot([424 + 352 * u], [92], "o", color=sides.LIGHT, ms=17, mec=INK, mew=2)
            if done:
                mark(back, 440, 36, r["state"], 17)
                back.text(470, 36, STATE[r["state"]][1], color=STATE[r["state"]][0], fontsize=20, ha="left", va="center", weight="bold")
            ax = fig.add_axes((416 / w, 128 / h, 368 / w, 230 / h))
            sides.frame(ax)
            getattr(sides, key)(ax, u)
            sides.frame(ax)
            f = drawn(fig, 100)
            ground = Image.new("RGBA", f.size, GROUND)
            ground.alpha_composite(f)
            pic = inside(key, u, n)
            ground.paste(pic, (24, 116), pic)
            film.append(ground.convert("RGB"))
            times.append(1900 if done else 700 if t == 0 else 110)
    sides.ONLY_YOU.clear()
    save_film(film, times, "going_in.gif", colours=128)


def save_film(film, times, name, colours):
    """One set of colours for every frame, chosen from a few of them, keeps a moving picture steady and small."""
    some = film[:: max(1, len(film) // 12)] + film[-1:]
    strip = Image.new("RGB", (film[0].width, film[0].height * len(some)))
    for k, f in enumerate(some):
        strip.paste(f, (0, k * f.height))
    few = strip.quantize(colours, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    flat = [f.quantize(palette=few, dither=Image.Dither.NONE) for f in film]
    os.makedirs(OUT, exist_ok=True)
    flat[0].save(os.path.join(OUT, name), save_all=True, append_images=flat[1:], duration=times, loop=0, optimize=True, disposal=1)


def all_at_once(rows, n=150):
    """Every tunnel in one picture, sorted by what became of it: nine across, the ones that hold side by side and the ones that failed below."""
    gap, head, across = 12, 70, 9
    w = across * (n + gap) + gap
    groups = [("open", 0, 0, 5), ("partly", 0, 5, 4), ("no", 1, 0, 9)]
    deep = [-(-sum(r["state"] == s for r in rows) // wide) for s, _, _, wide in groups]
    top = [0, head + max(deep[:2]) * (n + gap)]
    h = top[1] + head + deep[2] * (n + gap) + gap
    fig = plt.figure(figsize=(w / 100, h / 100))
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set(xlim=(0, w), ylim=(h, 0))
    ax.axis("off")
    ax.add_patch(FancyBboxPatch((0, 0), w, h, boxstyle="square,pad=0", fc=GROUND, ec=GROUND))
    spots = []
    for state, band, left, wide in groups:
        mine = [r["key"] for r in rows if r["state"] == state]
        x0, y0 = gap + left * (n + gap), top[band]
        words = {"open": f"{len(mine)} still stand", "partly": f"{len(mine)} work, with a catch", "no": f"{len(mine)} have failed"}[state]
        ax.text(x0 + 4, y0 + head / 2 + 6, words, color=STATE[state][0], fontsize=30, ha="left", va="center", weight="bold")
        spots += [(key, x0 + (k % wide) * (n + gap), y0 + head + (k // wide) * (n + gap)) for k, key in enumerate(mine)]
    f = drawn(fig, 100)
    for key, x, y in spots:
        pic = inside(key, MOMENT[key], n)
        f.paste(pic, (x, y), pic)
    small_file(f, os.path.join(OUT, "all_at_once.png"), 200)


def link_preview():
    """The picture that other sites show beside a link to the study: 1280 by 640, for GitHub's settings and the play pages."""
    w, h = 1280, 640
    fig = plt.figure(figsize=(w / 100, h / 100))
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set(xlim=(0, w), ylim=(h, 0))
    ax.axis("off")
    ax.add_patch(FancyBboxPatch((0, 0), w, h, boxstyle="square,pad=0", fc=GROUND, ec=GROUND))
    for k, line in enumerate(("Why would anyone", "see a tunnel", "with a light?")):
        ax.text(64, 92 + 80 * k, line, color=INK, fontsize=43, ha="left", va="center", weight="bold")
    ax.text(64, 392, f"{len(tunnels())} ways to make one.\n{sum(r['state'] == 'no' for r in tunnels())} have failed so far.", color=sides.LIGHT, fontsize=29, ha="left", va="center", linespacing=1.3)
    ax.text(64, 556, "Physics and the origin of consciousness\nA working draft, AI-assisted, not peer reviewed", color=SOFT, fontsize=16.5, ha="left", va="center", linespacing=1.45)
    f = drawn(fig, 100)
    for key, x, y, n in (("wormhole", 706, 60, 330), ("brain_wave", 1010, 330, 236), ("squeezed_link", 1062, 74, 176), ("fish_window", 772, 418, 176)):
        pic = inside(key, MOMENT[key], n)
        f.paste(pic, (x, y), pic)
    f.convert("RGB").save(os.path.join(ROOT, "docs", "link-preview.png"), optimize=True)


def numbers(rows):
    """Print how wide each light is at the start, halfway and at the end, and how the list divides."""
    print(toy_title(__file__))
    print(f"{len(rows)} tunnels: " + ", ".join(f"{sum(r['state'] == s for r in rows)} {STATE[s][1]}" for s in STATE))
    print("how wide the light is, in degrees from its middle to its rim")
    print(f"  {'':24s}{'start':>8s}{'halfway':>9s}{'end':>8s}")
    grow = 0
    for r in rows:
        if r["key"] in WIDTH:
            a, b, c = (min(float(WIDTH[r["key"]](u)), 180.0) for u in (0.0, 0.5, 1.0))
            grow += c > a
            print(f"  {r['name']:24s}{a:8.1f}{b:9.1f}{c:8.1f}  {'grows' if c > a else 'shrinks'}")
    print(f"  one round light in {len(WIDTH)} of {len(rows)}; it ends larger than it began in {grow}")


def main():
    rows = tunnels()
    names = [r["key"] for r in rows]
    assert set(names) == set(MOMENT), "every tunnel in tunnels.tsv needs its moment, and no others"
    picked = [a for a in sys.argv[1:] if not a.startswith("--")]
    numbers(rows)
    if "--numbers" in sys.argv:
        return
    for r in rows:
        if not picked or r["key"] in picked:
            card(r)
            pair(r)
    if not picked:
        moving()
        going_in()
        all_at_once(rows)
        link_preview()
    print(f"  pictures -> {os.path.relpath(OUT, ROOT)}")


if __name__ == "__main__":
    main()
