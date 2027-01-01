#!/usr/bin/env python3
"""Build the reader documents from docs/source/ and the toy files, so the code
shown is always the code that runs.

  python tools/build_readme.py            # rebuild everything (runs every toy to capture its output)
  python tools/build_readme.py --no-run   # rebuild without re-running toys (reuses docs/.outputs/)
  python tools/build_readme.py --jobs 4   # the same full rebuild with four toys running at a time
  python tools/build_readme.py --jobs 4 --json results.json   # and a record of each toy's time

Everything it writes is generated and never edited by hand: README.md, the front
page; one page a section and a few more under study/; and docs/full-study.md, the
whole study in one file. The order is: title and abstract, labels, scope and
stance, physics held fixed, a linked contents list by Part, the glossary and
at-a-glance table, Parts I to IV with their sections, then the synthesis,
open checks, how to run the toys, and the sources.

The hand-written sources are docs/source/00_front_page.md (the front page only), 00_about.md (the page about the
study, only in study/), 00_header.md, 01_notation.md,
02_find_your_idea.md, 03_methods.md, parts/part_N.md, sections/NN_*.md,
04_keep_in_mind.md, 05_when_physics_had_to_catch_up.md, 06_start_here.md,
07_reading_paths.md, 08_three_levels.md, 09_every_tunnel.md with tunnels.tsv,
10_tunnel_sources.md (made by tools/tunnel_sources.py),
89_cross_links.md, 90_synthesis.md, 91_claims.md, 92_interface.md, 93_profile.md,
94_frontier.md, 95_open_checks.md, 96_limitations.md, 97_samplers.md,
98_running.md and 99_sources.md. Sections are grouped into four Parts (PARTS below) but keep
their numbers, so cross-references and toy paths stay valid.

Each section file may contain the marker <!-- TOYS NN -->, which is replaced
by a table of that section's five toys and, for each toy, a collapsible block
with its code, the text it prints and its figure.
The educational pages may contain the marker <!-- CANON NN -->, which is
replaced by section NN's own status line and its own predictions and
falsifiers, lifted from its source. Those pages therefore hold no second copy
of a claim that could drift away from the section it came from.
The line "**Working draft vX, built YYYY-MM-DD.**" is stamped under the title:
the version comes from docs/VERSION and the date is today's (UTC), or the
date given by the SOURCE_DATE_EPOCH environment variable when it is set.
The markers {{VERSION}} and {{DATE}}, in the header and anywhere else in the
sources (the How to cite block), are filled the same way.
"""
import ast
import contextlib
import datetime
import glob
import importlib.util
import io
import json
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
SRC = os.path.join(DOCS, "source")
OUT_CACHE = os.path.join(DOCS, ".outputs")

PARTS = [
    ("I", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 25, 26, 27, 28, 29, 30, 31, 34, 35,
           43, 44, 55, 83, 84, 85]),
    ("II", [13, 14, 17, 20, 22, 32, 33, 38, 39, 40, 41, 42, 60, 61, 62,
            66, 68, 69, 75, 76, 88, 93, 94, 95, 96]),
    ("III", [15, 16, 18, 19, 21, 23, 24, 36, 37, 45, 46, 47, 48, 49, 50, 51, 52,
             53, 54, 56, 57, 58, 59, 63, 64, 65, 67, 70, 71, 72, 73, 74, 77, 78,
             86, 87, 89, 90, 91, 92, 97]),
    ("IV", [79, 80, 81, 82]),
]


def slug(text):
    s = text.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def toys_for(section_num):
    return sorted(glob.glob(os.path.join(ROOT, "toys", f"{section_num}_*", "[0-9][0-9]_*.py")))


def first_line(path):
    """The toy's title: its docstring's first lines, joined, up to the Status
    line, a blank line or the first full stop, whichever comes first."""
    doc = ast.get_docstring(ast.parse(open(path).read())) or ""
    lines = []
    for l in doc.strip().splitlines():
        if not l.strip() or l.startswith("Status:"):
            break
        lines.append(l.strip())
    line = " ".join(lines)
    m = re.search(r"(?<!\bal)(?<!\be\.g)(?<!\bi\.e)\.(\s|$)", line)
    if m:
        line = line[:m.start() + 1]
    return re.sub(r"^Level \d+\s*-\s*", "", line)


def run_toy(path):
    sys.path.insert(0, os.path.dirname(os.path.dirname(path)))
    spec = importlib.util.spec_from_file_location("toy", path)
    mod = importlib.util.module_from_spec(spec)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        spec.loader.exec_module(mod)
        mod.main(quick=False)
    return "\n".join(l for l in buf.getvalue().splitlines() if not l.strip().startswith("figure ->"))


RUN_ONE = ("import sys; sys.path.insert(0, 'tools'); import build_readme as b; "
           "sys.stdout.write(b.run_toy(sys.argv[1]))")


def run_apart(path):
    """Run one toy in a process of its own, keep what it prints, and say how it went."""
    rel, start = os.path.relpath(path, ROOT), time.time()
    done = subprocess.run([sys.executable, "-c", RUN_ONE, path], cwd=ROOT, capture_output=True,
                          text=True, encoding="utf-8",
                          env=dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1"))
    if done.returncode == 0:
        cache = os.path.join(OUT_CACHE, rel.replace(os.sep, "__") + ".txt")
        with open(cache, "w", encoding="utf-8") as fh:
            fh.write(done.stdout)
    return {"id": rel, "passed": done.returncode == 0, "seconds": round(time.time() - start, 1),
            "error": done.stderr.strip().split("\n")[-1] if done.returncode else None}


def run_all_toys(jobs, record=None):
    """Run every toy once, `jobs` at a time, and keep what each prints.

    One full run serves both ends: a toy that raises stops the build here, and the pages are
    then built from what was just printed, so nothing has to run a second time.
    """
    paths = sorted(glob.glob(os.path.join(ROOT, "toys", "[0-9][0-9]_*", "[0-9][0-9]_*.py")))
    os.makedirs(OUT_CACHE, exist_ok=True)
    with ThreadPoolExecutor(jobs) as pool:
        results = list(pool.map(run_apart, paths))
    if record:
        with open(record, "w", encoding="utf-8") as fh:
            json.dump(results, fh, indent=1)
    failed = [r for r in results if not r["passed"]]
    print(f"{len(results) - len(failed)} of {len(results)} toys ran, {jobs} at a time")
    for r in failed:
        print(f"    FAILED {r['id']}: {r['error']}")
    if failed:
        sys.exit(1)


def option(name):
    """The value after a command-line option, or None."""
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else None


def load_limits():
    """One-line limits per toy from docs/source/limits.tsv, keyed 'SS/LL'."""
    limits = {}
    for line in open(os.path.join(SRC, "limits.tsv")):
        if line.strip() and not line.startswith("#"):
            key, text = line.rstrip("\n").split("\t", 1)
            limits[key] = text
    return limits


LIMITS = None


def toy_block(section_num, run, prefix=""):
    global LIMITS
    if LIMITS is None:
        LIMITS = load_limits()
    rows, blocks = [], []
    for path in toys_for(section_num):
        rel = os.path.relpath(path, ROOT)
        name = os.path.basename(path)
        level = int(name[:2])
        rows.append(f"| {level} | [`{name}`]({prefix}{rel}) | {first_line(path)} |")
        cache = os.path.join(OUT_CACHE, rel.replace("/", "__") + ".txt")
        if run or not os.path.exists(cache):
            out = run_toy(path)
            os.makedirs(OUT_CACHE, exist_ok=True)
            open(cache, "w").write(out)
        out = open(cache).read()
        fig = os.path.join("figures", os.path.basename(os.path.dirname(path)), name[:-3] + ".png")
        code = open(path).read().rstrip()
        has_fig = os.path.exists(os.path.join(ROOT, fig))
        alt = first_line(path).rstrip(".")
        img = f"![{alt}]({prefix}{fig})\n\n" if has_fig else ""
        limit = LIMITS.get(f"{section_num}/{name[:2]}")
        if limit is None:
            sys.exit(f"no limits line for toy {section_num}/{name[:2]} in docs/source/limits.tsv")
        img += f"*Limits:* {limit}\n\n"
        what = "code, output, figure" if has_fig else "code, output"
        blocks.append(
            f"<details>\n<summary><b>Level {level}: <code>{name}</code></b> ({what})</summary>\n\n"
            f"```python\n{code}\n```\n\nOutput of `python run_toys.py {section_num}/{name[:2]} -v`:\n\n"
            f"```text\n{out}\n```\n\n{img}</details>\n"
        )
    table = "| Level | File | What it shows |\n|---|---|---|\n" + "\n".join(rows)
    return table + "\n\n" + "\n".join(blocks)


def stamp():
    version = open(os.path.join(DOCS, "VERSION")).read().strip()
    epoch = os.environ.get("SOURCE_DATE_EPOCH")
    when = (datetime.datetime.fromtimestamp(int(epoch), datetime.timezone.utc) if epoch
            else datetime.datetime.now(datetime.timezone.utc))
    return version, when.strftime("%Y-%m-%d")


def read(*p):
    return open(os.path.join(SRC, *p), encoding="utf-8").read()


def split_fences(text):
    """Yield (is_code, chunk) pieces, so headings and links inside code are left alone."""
    out, buf, code = [], [], False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            if not code:
                out.append((False, "\n".join(buf)))
                buf, code = [line], True
            else:
                buf.append(line)
                out.append((True, "\n".join(buf)))
                buf, code = [], False
            continue
        buf.append(line)
    out.append((code, "\n".join(buf)))
    return out


def join_fences(pieces):
    return "\n".join(c for _, c in pieces)


def headings(text, level=None):
    hs = []
    for code, chunk in split_fences(text):
        if code:
            continue
        for line in chunk.split("\n"):
            m = re.match(r"(#{1,6}) (.+)", line)
            if m and (level is None or len(m.group(1)) == level):
                hs.append(m.group(2).strip())
    return hs


def anchors(text):
    return {slug(h) for h in headings(text)}


LOCAL = re.compile(r"\]\((?!https?:|#|\.\.?/|/|mailto:)([^)\s]+)\)")
ANCHOR = re.compile(r"\]\(#([^)\s]+)\)")


def relink(files):
    """files: {relative output path: text}. Rewrite (#anchor) links that point
    to another output file, and root-relative paths in files below the root."""
    amap = {}
    for path, text in files.items():
        for a in anchors(text):
            amap.setdefault(a, []).append(path)
    out, broken = {}, []
    for path, text in files.items():
        here = anchors(text)
        up = os.path.relpath(ROOT, os.path.join(ROOT, os.path.dirname(path))) + "/" if os.path.dirname(path) else ""

        def fix_anchor(m, path=path, here=here):
            a = m.group(1)
            if a in here:
                return m.group(0)
            where = amap.get(a)
            if not where:
                broken.append((path, a))
                return m.group(0)
            target = "README.md" if "README.md" in where else where[0]
            rel = os.path.relpath(os.path.join(ROOT, target), os.path.join(ROOT, os.path.dirname(path)))
            return f"]({rel}#{a})"

        pieces = []
        for code, chunk in split_fences(text):
            if not code:
                # The root-relative links the source wrote (toys, figures) get the
                # prefix first. Only then are anchors turned into links between
                # pages, because those are already relative to this page and the
                # prefix would push them up a level that does not exist.
                if up:
                    chunk = LOCAL.sub(lambda m: f"]({up}{m.group(1)})", chunk)
                chunk = ANCHOR.sub(fix_anchor, chunk)
            pieces.append((code, chunk))
        out[path] = join_fences(pieces)
    return out, broken


SECTION_PATHS = {}


def canon_block(section_num):
    """Section NN's status line and falsifiers, lifted from that section's source.

    A reader who enters at the plain summary has to meet the same label and the
    same falsifier as a reader who enters at the formula, or the beginner route
    quietly becomes the confident one. Generating this block means the
    educational pages keep no copy of their own: there is nothing to go stale,
    the drift check already covers it, and tools/check_education.py only has to
    show that every educational entry carries one.
    """
    path = section_files()[int(section_num)]
    text = open(path, encoding="utf-8").read()
    title = text.split("\n", 1)[0].lstrip("# ").strip()
    # a status line may be bold or not, so accept both
    status = re.search(r"\n(\*{0,2}Status:.*?)\n\n", text, re.S)
    falsifiers = re.search(r"\n### Predictions and falsifiers\n(.*?)(?=\n### )", text, re.S)
    assert status, f"section {section_num} states no status line"
    assert falsifiers, f"section {section_num} states no predictions and falsifiers"
    return "\n".join([
        f"**Canonical panel, from [{title}](#{slug(title)}).** "
        "Its status and its falsifiers, in that section's own words:",
        "", status.group(1).strip(), "", falsifiers.group(1).strip()])


def section_files():
    found = {}
    for f in sorted(glob.glob(os.path.join(SRC, "sections", "*.md"))):
        found[int(os.path.basename(f)[:2])] = f
    listed = [n for _, ns in PARTS for n in ns]
    assert sorted(listed) == sorted(found), "PARTS must list every section exactly once"
    SECTION_PATHS.update(found)
    return found


def part_text(num):
    return read("parts", f"part_{num}.md").strip()


def whole_formula(value):
    """A value as a table can show it. The file holds what to search the sections for, which can begin
    in the middle of a formula, as in `0.48$ mm`; the missing dollar signs go back in here."""
    if value.count("$") % 2:
        return "$" + value
    return f"${value}$" if "\\" in value and "$" not in value else value


def shared_block():
    """Render docs/source/shared.tsv as the table of reused quantities."""
    rows = []
    for ln in open(os.path.join(SRC, "shared.tsv"), encoding="utf-8"):
        parts = ln.rstrip("\n").split("\t")
        if len(parts) != 5 or parts[0] == "key":
            continue
        _, value, meaning, sections, _ = parts
        secs = ", ".join(sections.split())
        rows.append(f"| {whole_formula(value)} | {meaning} | {secs} |")
    head = ["| Value | What it is | Sections that state it |", "|---|---|---|"]
    return "\n".join(head + rows)


def main():
    run = "--no-run" not in sys.argv
    if run and option("--jobs"):
        run_all_toys(int(option("--jobs")), option("--json"))
        run = False
    version, date = stamp()
    header = read("00_header.md").replace("{{VERSION}}", version).replace("{{DATE}}", date)
    title, _, rest = header.partition("\n")
    header = (f"{title}\n\n**Working draft v{version}, built {date}.** Not peer reviewed; "
              f"see [How to cite this working draft](#how-to-cite-this-working-draft).\n{rest}")
    secs = section_files()
    sec_text = {}
    for n, f in secs.items():
        text = open(f, encoding="utf-8").read()
        sec_text[n] = re.sub(r"<!-- TOYS (\d\d) -->", lambda m: toy_block(m.group(1), run), text).strip()
    front = [re.sub(r"<!-- CANON (\d\d) -->",
                    lambda m: canon_block(m.group(1)),
                    re.sub(r"<!-- TUNNEL PAIRS (\w+) -->", lambda m: tunnel_pairs(m.group(1)),
                           read(n).replace("<!-- SHARED -->", shared_block())))
             for n in ("06_start_here.md", "09_every_tunnel.md", "10_tunnel_sources.md", "01_notation.md", "02_find_your_idea.md",
                       "07_reading_paths.md", "08_three_levels.md", "04_keep_in_mind.md",
                       "05_when_physics_had_to_catch_up.md", "03_methods.md")]
    tail = [read(n) for n in ("89_cross_links.md", "90_synthesis.md", "91_claims.md", "92_interface.md",
                             "93_profile.md", "94_frontier.md",
                             "95_open_checks.md", "96_limitations.md",
                             "97_samplers.md", "98_running.md", "99_sources.md")]
    parts = [(num, part_text(i + 1), ns) for i, (num, ns) in enumerate(PARTS)]

    body = list(front)
    for num, ptext, ns in parts:
        body.append(ptext)
        body.extend(sec_text[n] for n in ns)
    body.extend(tail)
    body_text = "\n\n".join(b.strip() for b in body)

    # Contents: front matter, the three Parts with their sections nested, then the back matter
    part_heads = {headings(ptext, 2)[0]: ns for _, ptext, ns in parts}
    toc = ["## Contents", ""]
    for h in headings(body_text, 2):
        if re.match(r"\d+\. ", h):
            continue
        toc.append(f"- [{h}](#{slug(h)})")
        if h in part_heads:
            toc.extend(f"  - [{headings(sec_text[n], 2)[0]}](#{slug(headings(sec_text[n], 2)[0])})"
                       for n in part_heads[h])
    readme = header.rstrip() + "\n\n" + "\n".join(toc) + "\n\n" + body_text.rstrip() + "\n"

    # stamp every remaining marker (the How to cite block in 98_running.md uses them too)
    readme = readme.replace("{{VERSION}}", version).replace("{{DATE}}", date)
    pages, page_broken = split_build(header, sec_text, front, tail, parts)
    out, broken = relink({"docs/full-study.md": readme})
    readme = out["docs/full-study.md"]
    broken = list(broken) + list(page_broken)
    # remove the outputs of the short-lived split build (v0.4 draft), if present
    for old in [os.path.join(ROOT, "FULL_STUDY.md")] + glob.glob(os.path.join(DOCS, "sections", "*.md")):
        if os.path.exists(old):
            os.remove(old)
    if os.path.isdir(os.path.join(DOCS, "sections")):
        os.rmdir(os.path.join(DOCS, "sections"))
    with open(os.path.join(DOCS, "full-study.md"), "w", encoding="utf-8") as fh:
        fh.write(readme)
    biggest = max(pages.items(), key=lambda kv: len(kv[1].encode()))
    print(f"{len(pages)} pages written ({len(readme.split())} words in all); "
          f"largest {biggest[0]} at {len(biggest[1].encode()) / 1024:.0f} KB, "
          f"GitHub's limit is 512 KB")
    print(f"docs/full-study.md written for local reading "
          f"({len(readme.encode()) / 1024 / 1024:.1f} MB, not displayable on GitHub)")
    for p, a in sorted(set(broken)):
        print(f"  unresolved link #{a} in {p}")
    if broken:
        sys.exit(1)


def tunnel_rows():
    """docs/source/tunnels.tsv, one dictionary to a tunnel. tools/every_tunnel.py draws the pictures it names."""
    lines = read("tunnels.tsv").rstrip("\n").split("\n")
    keys = lines[0].split("\t")
    return [dict(zip(keys, line.split("\t"))) for line in lines[1:]]


# The kinds a tunnel can be, in reading order, with the line that heads each on the front page.
TUNNEL_KINDS = [
    ("head", "Made in the head", "no outside to look at, so the other view is the brain's map, or the eye"),
    ("way", "A way through", "a real shape, so it has a side"),
    ("light", "Only light, bent or squeezed", "no tube at all"),
    ("edge", "An edge or a window", "nothing to travel down"),
]
TUNNEL_STATE = {"open": ("✓", "Still standing"), "partly": ("◐", "Works, with a catch"), "no": ("✕", "Didn't hold up")}
# Where the light in the pictures comes from, in a sentence. tools/tunnel_facts.py says which holds for each.
TUNNEL_LIGHT = {
    "formula": "It comes out of the formula.",
    "shape": "Its size comes from the formula, and we chose its brightness.",
    "sky": "It's an ordinary sky, bent by the formula.",
    "view": "It's only the ordinary view in front of you.",
    "added": "We put it there. The formula gives its size, and no reason for it.",
    "none": "There is none."}


def tunnel_apart(key):
    """What sets one tunnel apart from the one it is most easily mixed up with, and where its light comes from."""
    from tunnel_facts import F
    name = {r["key"]: r["name"] for r in tunnel_rows()}
    return name[F[key]["alike"]], F[key]["apart"], F[key]["same"], TUNNEL_LIGHT[F[key]["light"]]


# The play pages are served from docs/ by GitHub Pages, which is switched on by hand in the repository's settings. While it
# is off, their address gives "not found", and the front page's first link has to go somewhere that works.
PLAY_SITE_IS_ON = True
PLAY_SITE = "https://samderenzis.github.io/physics-of-consciousness/"


def front_page(draft):
    """The front page's words, with the tunnels, the line about the draft, and the first link the site can honour."""
    text = read("00_front_page.md")
    start, _, rest = text.partition("<!-- PLAY SITE ON -->")
    on, _, rest = rest.partition("<!-- PLAY SITE OFF -->")
    off, _, rest = rest.partition("<!-- PLAY SITE END -->")
    text = start + (on if PLAY_SITE_IS_ON else off).strip() + rest
    if not PLAY_SITE_IS_ON:
        text = text.replace(PLAY_SITE + "rings-to-play-with.html", "study/92-walk-on-real-eyes.md")
    return text.replace("<!-- TUNNEL CARDS -->", tunnel_cards()).replace("<!-- DRAFT LINE -->", draft).strip()


def tunnel_cards():
    """The front page's gallery. Small pictures in a line wrap by themselves, seven across on a desk and three on a phone."""
    rows, out = tunnel_rows(), []
    for kind, title, aside in TUNNEL_KINDS:
        mine = [r for r in rows if r["kind"] == kind]
        cards = "\n".join(
            f'<a href="study/every-tunnel.md#{slug(r["name"])}"><img src="figures/tunnels/card_{r["key"]}.png" width="107" '
            f'alt="{r["name"]}: {TUNNEL_STATE[r["state"]][1].lower()}, {r["note"]}"></a>' for r in mine)
        out.append(f"**{title}:** {aside}.\n\n<p>\n{cards}\n</p>")
    return "\n\n".join(out)


def tunnel_pairs(kind):
    """The page of every tunnel: a heading, the two views and what became of it, for each of one kind."""
    out = []
    titles = {n: headings(open(f, encoding="utf-8").read(), 2)[0] for n, f in section_files().items()}
    for r in tunnel_rows():
        if r["kind"] != kind:
            continue
        sign, state = TUNNEL_STATE[r["state"]]
        secs = [int(n) for n in r["sections"].split()]
        where = " and ".join(f"[section {n}](#{slug(titles[n])})" for n in secs)
        rival, apart, same, light = tunnel_apart(r["key"])
        out.append(f"#### {r['name']}\n\n"
                   f"![{r['name']}, from inside and from the side](figures/tunnels/pair_{r['key']}.png)\n\n"
                   f"**From inside:** {r['inside']} **The other view:** {r['side']}\n\n"
                   f"**What sets it apart from {rival}:** {apart}" + (f" *{same}*" if same else "") + "\n\n"
                   f"**Its light:** {light}\n\n"
                   f"**{sign} {state}: {r['note']}.** {r['verdict']} ({where[0].upper() + where[1:]})")
    return "\n\n".join(out)


def page_name(path):
    """docs/source/sections/22_instant_telepathy_physics.md -> 22-instant-telepathy-physics."""
    stem = os.path.basename(path)[:-3]
    return stem.replace("_", "-")


def split_build(header, sec_text, front, tail, parts):
    """One page per section under study/, plus a front page GitHub will render.

    GitHub refuses to display a markdown file over about 512 KB, and the single
    file is over ten times that, so the published form is a page each. The pieces were always
    written separately and only joined at the end, so this is a reshuffle.
    """
    files = {}
    order = []          # (page path, its own first heading) in reading order

    def add(path, text):
        files[path] = text.strip() + "\n"
        order.append((path, headings(text, 2)[0] if headings(text, 2) else ""))

    front_names = ("start-here", "every-tunnel", "tunnel-sources", "notation", "find-your-idea", "reading-paths",
                   "three-levels", "keep-in-mind", "when-physics-had-to-catch-up",
                   "methods")
    # zip stops at the shorter of the two and says nothing, so adding a page to the
    # front list in build_readme and forgetting it here silently renamed every page
    # after it and dropped the last three. It did exactly that on 25 December 2026.
    assert len(front_names) == len(front), (
        f"{len(front)} front pages and {len(front_names)} names for them")
    for name, text in zip(front_names, front):
        add(f"study/{name}.md", text)
    for (num, ptext, ns) in parts:
        add(f"study/part-{num.lower()}.md", ptext)
        for n in ns:
            source = SECTION_PATHS[n]
            add(f"study/{page_name(source)}.md", sec_text[n])
    for name, text in zip(("cross-links", "synthesis", "claims", "interface", "profile",
                           "frontier", "open-checks",
                           "limitations", "samplers", "running", "sources"), tail):
        add(f"study/{name}.md", text)

    # The front page is docs/source/00_front_page.md. What used to fill it, the study's scope, its labels and how it
    # checks itself, is a page of its own: 00_about.md and then the rest of 00_header.md.
    title, _, abstract = header.partition("\n")
    draft, _, abstract = abstract.strip().partition("\n")
    # The DOI badge lives in 00_header.md so the study pages carry it, but on the front page
    # it has to sit at the top to read as a badge.
    badge, body = "", []
    for line in abstract.strip().split("\n"):
        if line.startswith("[![DOI]") and not badge:
            badge = line
        else:
            body.append(line)
    add("study/about.md", read("00_about.md").strip() + "\n\n" + "\n".join(body).strip())
    order.insert(0, order.pop())
    contents = []
    for path, heading in order:
        if not heading:
            continue
        indent = "  " if path.startswith("study/") and re.match(r"study/\d\d-", path) else ""
        contents.append(f"{indent}- [{heading}]({path})")
    count = sum(1 for path, _ in order if re.match(r"study/\d\d-", path))
    readme = "\n\n".join(part for part in [
        title.partition(":")[0].strip(),
        front_page(draft.strip() + " " + badge),
        "## Contents",
        f"<details>\n<summary><b>All {count} sections, and the pages round them</b></summary>\n",
        "\n".join(contents),
        "</details>",
    ] if part) + "\n"
    files["README.md"] = readme

    out, broken = relink(files)
    for path, text in out.items():
        full = os.path.join(ROOT, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as fh:
            fh.write(text)
    return out, broken


if __name__ == "__main__":
    main()
