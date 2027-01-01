"""Make the page "Where each tunnel comes from", its data file and its picture.
Status: [Proposed here].

  python tools/tunnel_sources.py

It joins docs/source/tunnels.tsv, which says how each tunnel stands, with tools/tunnel_facts.py, which says what each
rests on. How wide each light is comes from tools/every_tunnel.py, so it is worked out and not typed in. It writes
docs/source/10_tunnel_sources.md, data/tunnel_sources.tsv with data/tunnel_sources_columns.tsv, and
figures/tunnels/what_each_rests_on.png. None of the four is written by hand.
"""
import csv
import io
import os

import every_tunnel as et
from tunnel_facts import F
from tunnel_views import ROOT

from _common import plt, toy_title  # noqa: E402  (tunnel_views has put toys/ on the path)

PAGE = os.path.join(ROOT, "docs", "source", "10_tunnel_sources.md")
TABLE = os.path.join(ROOT, "data", "tunnel_sources.tsv")
HOLDS = os.path.join(ROOT, "data", "tunnel_sources_columns.tsv")
PICTURE = os.path.join(et.OUT, "what_each_rests_on.png")
STATE = {"open": "still standing", "partly": "works, with a catch", "no": "didn't hold up"}
KIND = {"head": "Made in the head", "way": "A way through", "light": "Only light, bent or squeezed", "edge": "An edge or a window"}
LIGHT = {"formula": "comes out of the formula", "shape": "its size comes from the formula, its brightness was chosen",
         "sky": "an ordinary sky, bent by the formula", "view": "the ordinary view in front of you",
         "added": "put there by us", "none": "none"}
TAG = {"M": "measured", "T": "from theory", "E": "one published estimate", "C": "chosen by us"}
COLOUR = {"M": "#257de0", "T": "#00a383", "E": "#9b59d0", "C": "#f47230"}


def listed(key, tag):
    return "; ".join(words for t, words in F[key]["numbers"] if t == tag)


def counted(key):
    return [sum(t == g for t, _ in F[key]["numbers"]) for g in TAG]


def width(key):
    if key not in et.WIDTH:
        return ""
    return " / ".join(f"{min(float(et.WIDTH[key](u)), 180):.0f}" for u in (0, 0.5, 1))


def tally(rows):
    """What the tunnels rest on, added up: the page, the front page's test and the chart all take their counts from here."""
    out = {t: sum(counted(r["key"])[k] for r in rows) for k, t in enumerate(TAG)}
    out["all"] = sum(out.values())
    out["unmeasured"] = sum(counted(r["key"])[0] == 0 for r in rows)
    out["ways"] = sum(r["kind"] == "way" for r in rows)
    out["light put in"] = sum(F[r["key"]]["light"] == "added" and r["kind"] == "way" for r in rows)
    out["also put in"] = sum(F[r["key"]]["light"] == "added" and r["kind"] != "way" for r in rows)
    out["one map"] = sum(t == "M" and "Horton & Hoyt" in w for r in rows for t, w in F[r["key"]]["numbers"])
    out["own light"] = sum(F[r["key"]]["light"] == "formula" for r in rows)
    return out


def columns(name):
    """The data file's columns: a short name, what it holds, and how to find it."""
    return [
        ("key", "The short name used by the programs", lambda k, r: k),
        ("name", "The name on the page", lambda k, r: r["name"]),
        ("kind", "What sort of thing makes it", lambda k, r: KIND[r["kind"]]),
        ("verdict", "How the study says it stands", lambda k, r: STATE[r["state"]]),
        ("sections", "Sections of the study that work it out", lambda k, r: r["sections"]),
        ("principle", "The idea in one plain sentence", lambda k, r: F[k]["principle"]),
        ("formula", "The core formula, in TeX", lambda k, r: F[k]["formula"]),
        ("light", "Where the light in the picture comes from", lambda k, r: LIGHT[F[k]["light"]]),
        ("numbers_measured", "PHYSICS: numbers someone measured, with the source", lambda k, r: listed(k, "M")),
        ("numbers_theory", "PHYSICS: numbers that follow from the formula or a textbook", lambda k, r: listed(k, "T")),
        ("numbers_estimated", "PHYSICS: numbers from one published estimate, whose paper names no measurement", lambda k, r: listed(k, "E")),
        ("numbers_chosen", "PHYSICS: numbers this study picked by hand", lambda k, r: listed(k, "C")),
        ("sources", "What the study cites for it", lambda k, r: F[k]["sources"]),
        ("source_missing", "Where a source or a reason is missing", lambda k, r: F[k]["missing"]),
        ("light_width", "Radius of the light in degrees at the start, half way and the end of the play page's slider", lambda k, r: width(k)),
        ("half_size_at", "Share of the way, in per cent, at which a light going from 5 to 80 degrees reaches half its final size",
         lambda k, r: "" if F[k]["half"] is None else str(F[k]["half"])),
        ("reports_for", "WITNESSES: what people report that fits", lambda k, r: F[k]["wit_for"]),
        ("reports_against", "WITNESSES or a plain gap: what doesn't fit", lambda k, r: F[k]["wit_against"]),
        ("nearest", "The tunnel it is most easily mixed up with", lambda k, r: name[F[k]["alike"]]),
        ("sets_apart", "What sets it apart from that one", lambda k, r: F[k]["apart"]),
        ("same_look", "Where two can't be told apart by looking", lambda k, r: F[k]["same"]),
        ("ask", "The one question to put to someone who was there", lambda k, r: F[k]["ask"]),
        ("data_to_add", "Real measurements nearby that could be added", lambda k, r: F[k]["data"]),
        ("could_change_verdict", "Whether that data could change the verdict", lambda k, r: F[k]["change"]),
        ("rank", "How much the data is worth adding, 1 is best, empty is not worth it", lambda k, r: str(F[k]["rank"] or "")),
    ]


def tables(rows):
    """The data file and the list of its columns, as text."""
    cols, buf = columns({r["key"]: r["name"] for r in rows}), io.StringIO()
    w = csv.writer(buf, delimiter="\t", quoting=csv.QUOTE_NONE, quotechar=None, lineterminator="\n")
    w.writerow([c[0] for c in cols])
    for r in rows:
        w.writerow([c[2](r["key"], r) for c in cols])
    return buf.getvalue(), "column\twhat it holds\n" + "".join(f"{a}\t{b}\n" for a, b, _ in cols)


def page(rows):
    """The page, as text."""
    from build_readme import headings, section_files, slug
    name, n, c = {r["key"]: r["name"] for r in rows}, len(rows), tally(rows)
    heads = {str(k): headings(open(f, encoding="utf-8").read(), 2)[0] for k, f in section_files().items()}
    link = {k: f"[section {k}](#{slug(h)})" for k, h in heads.items()}
    L = [f"""## Where each tunnel comes from

<!-- Made by tools/tunnel_sources.py from docs/source/tunnels.tsv and tools/tunnel_facts.py. Change those, and run it again. -->

Nobody has measured any of these {n} tunnels. What people report is one kind of evidence, and what a formula rests on is
another. This page keeps the two apart. For each tunnel it says which numbers were measured, which follow from theory and
which we picked, and what sets it apart from the one it is most easily mixed up with.

**Of {c['all']} settings behind the {n} tunnels, {c['M']} were measured, {c['T']} follow from theory, {c['E']} rest on one published estimate, and {c['C']}
were chosen by us.** {c['unmeasured']} of the {n} rest on no measured number. For the black holes and the fish's window that is no fault,
because a tested law does the work there. For the others it is a gap. One reader, an AI, listed the settings from the
programs, and another might split a few of them differently. {c['one map']} of the {c['M']} measured ones are the same thing, the brain's map of
sight, because {c['one map']} tunnels are drawn on it.

**We put the light there ourselves in {c['light put in']} of the {c['ways']} ways through.** The formula says how large it looks and not why there is one.
The glow in Light behind the static, which is made in the head, was put there by us as well.
Only {c['own light']} tunnels, all made in the head, make light of their own.

![A row of squares for each tunnel: blue for measured, green for theory, purple for a published estimate, orange for chosen](figures/tunnels/what_each_rests_on.png)

**The estimate** is the width of the brain's stripes, 2.4 to 3.2 mm, and it sets how many rings, rays or spiral arms four of the
tunnels show. It comes from one paper (Bressloff et al. 2002, page 476), which names no study for its count. The pictures use
the middle of it. Until version 1.16.0 they used about 18 mm, set by hand, which made the rings 6 to 7 times too wide.

The same facts are in `data/tunnel_sources.tsv`, one line to a tunnel, with `data/tunnel_sources_columns.tsv` to say what each column holds.

### What people report

These are counts of what was told, and not measurements of a tunnel.

| What was asked or counted | Result | Where from |
|---|---|---|
| Said the light grew | 22 of 30 who told of a light in a tunnel | Drab 1981: 71 tunnels, not all near death. Read second hand |
| Said the light grew, when nobody asked | 1 of 31 who told of a light, and 29 said nothing about its size | our own count in published accounts, one reader, not blind |
| Were moving | 67 of 71, and 27 of 28 | Drab 1981; Lerner et al. 2026 |
| Told of a tunnel at all | 19 of 62, 6 of 23, 1 of 22 | van Lommel et al. 2001; Xue et al. 2026; Ohkado & Greyson 2014 |
| Tunnel had no colour | 22 of 28 | Lerner et al. 2026 |
| Walls ran parallel | 6 of 28 | Lerner et al. 2026 |
| Went back through it | 8 of 71, and 1 of 31 who left by a passage and told the return | Drab 1981; our own count, one reader |
| Chose a black tunnel as their view | 0 of 50 people losing side vision | Crabb et al. 2013 |

### The chart

The four counts at the end of each row are its settings: measured, from theory, one published estimate, chosen by us.
"""]
    for kind in KIND:
        L.append(f"\n#### {KIND[kind]}: side by side\n\n| Tunnel | The idea | What sets it apart | Its light | Measured, theory, estimate, chosen |\n|---|---|---|---|---|")
        for r in rows:
            if r["kind"] == kind:
                f = F[r["key"]]
                L.append(f"| **[{r['name']}](#{slug(r['name'])})** ({STATE[r['state']]}) | {f['principle']} | *Beside {name[f['alike']]}:* {f['apart']} | {LIGHT[f['light']]} | {', '.join(map(str, counted(r['key'])))} |")
    L.append("\n### One by one\n")
    for kind in KIND:
        for r in rows:
            if r["kind"] != kind:
                continue
            f, state, tick = F[r["key"]], STATE[r["state"]], {"open": "✓", "partly": "◐", "no": "✕"}[r["state"]]
            where = " and ".join(link[k] for k in r["sections"].split())
            L.append(f"<details>\n<summary><b>{tick} {r['name']}</b></summary>\n")
            L.append(f"{f['principle']} It {'is ' if r['state'] == 'open' else ''}{state} ({where}).\n")
            L.append(f"- **Beside {name[f['alike']]}:** {f['apart']}")
            if f["same"]:
                L.append(f"- **Where the look can't tell them apart:** {f['same']}")
            L.append(f"- **Ask a witness:** {f['ask']}")
            L.append(f"- **Formula:** {f['formula']}.")
            for t, words in TAG.items():
                if listed(r["key"], t):
                    L.append(f"- **{words[0].upper() + words[1:]}:** {listed(r['key'], t)}.")
            L.append(f"- **Its light:** {LIGHT[f['light']]}.")
            L.append(f"- **Reports that fit:** {f['wit_for']} **That don't:** {f['wit_against']}")
            L.append(f"- **Rests on:** {f['sources']}" + (f" **Missing:** {f['missing']}" if f["missing"] else ""))
            L.append(f"- **Data that could be added:** {f['data']}" + ("" if f["data"].startswith("Nothing") else f" **Could it change the verdict?** {f['change']}"))
            L.append("\n</details>\n")
    L.append(open(os.path.join(ROOT, "docs", "source", "tunnel_data_nearby.md"), encoding="utf-8").read().strip())
    return "\n".join(L) + "\n"


def picture(rows):
    """A row of squares for each tunnel, one square to a setting."""
    c = tally(rows)
    fig, ax = plt.subplots(figsize=(8.6, 14.2), facecolor="white")
    y = 0.0
    for s in STATE:
        group = [r for r in rows if r["state"] == s]
        ax.text(0, y, f"{STATE[s][0].upper() + STATE[s][1:]} ({len(group)})", fontsize=13, weight="bold", color="#191919", va="center")
        y -= 1
        for r in group:
            ax.text(5.7, y, r["name"], fontsize=11.5, color="#191919", va="center", ha="right")
            x = 6.05
            for t in TAG:
                for _ in range(counted(r["key"])[list(TAG).index(t)]):
                    square(ax, x, y, t)
                    x += 0.72
            words = LIGHT[F[r["key"]]["light"]].replace("its size comes from the formula, its brightness was chosen", "size worked out, brightness chosen")
            ax.text(12.6, y, words.replace("none", "no light"), fontsize=9.5, color="#666666", va="center")
            y -= 1
        y -= 0.5
    top = 3.6
    ax.text(0, top, "What each tunnel rests on", fontsize=18, weight="bold", color="#191919", va="center")
    for (x, up), t in zip(((0, 2.45), (7.0, 2.45), (0, 1.4), (7.0, 1.4)), TAG):
        square(ax, x, up, t)
        ax.text(x + 0.8, up, f"{TAG[t]} ({c[t]})", fontsize=11.5, color="#191919", va="center")
    ax.text(12.6, 0, "Where its light comes from", fontsize=10.5, color="#191919", va="center", weight="bold")
    ax.set(xlim=(-0.2, 19.8), ylim=(y + 0.4, top + 0.8))
    ax.axis("off")
    fig.subplots_adjust(0.01, 0.005, 0.99, 0.995)
    et.small_file(et.drawn(fig, 110), PICTURE, 64)
    plt.close(fig)


def square(ax, x, y, tag):
    """One setting. The measured ones carry an m, so that nobody has to tell blue from green."""
    ax.add_patch(plt.Rectangle((x, y - 0.33), 0.62, 0.66, color=COLOUR[tag], lw=0))
    if tag in "ME":
        ax.text(x + 0.31, y - 0.02, tag.lower(), color="white", fontsize=9, ha="center", va="center", weight="bold")


def check(rows):
    """The two lists have to hold the same tunnels, and a number may not hold the mark that parts numbers."""
    names = {r["key"] for r in rows}
    assert names == set(F), f"without facts: {sorted(names - set(F))}; not in tunnels.tsv: {sorted(set(F) - names)}"
    assert all(";" not in w and t in TAG for f in F.values() for t, w in f["numbers"])
    assert all(f["light"] in LIGHT and f["alike"] in F for f in F.values())


def main():
    rows = et.tunnels()
    check(rows)
    data, holds = tables(rows)
    for path, text in ((TABLE, data), (HOLDS, holds), (PAGE, page(rows))):
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    picture(rows)
    c = tally(rows)
    print(toy_title(__file__))
    print(f"{len(rows)} tunnels, {c['all']} settings: " + ", ".join(f"{c[t]} {words}" for t, words in TAG.items()))
    print(f"{c['unmeasured']} rest on no measured number; the light was put in by us in {c['light put in']} of {c['ways']} ways through; {c['own light']} make their own")


if __name__ == "__main__":
    main()
