#!/usr/bin/env python3
"""Build the reader documents from docs/source/ and the toy files, so the code
shown is always the code that runs.

  python tools/build_readme.py            # rebuild everything (runs every toy to capture its output)
  python tools/build_readme.py --no-run   # rebuild without re-running toys (reuses docs/.outputs/)

One output is written, generated and never edited by hand: README.md, the
whole study in one file. Its order is: title and abstract, labels, scope and
stance, physics held fixed, a linked contents list by Part, the glossary and
at-a-glance table, Parts I to IV with their sections, then the synthesis,
open checks, how to run the toys, and the sources.

The hand-written sources are docs/source/00_header.md, 01_notation.md,
02_find_your_idea.md, 03_methods.md, parts/part_N.md, sections/NN_*.md,
04_keep_in_mind.md, 05_when_physics_had_to_catch_up.md, 06_start_here.md,
07_reading_paths.md, 08_three_levels.md,
90_synthesis.md, 91_claims.md, 95_open_checks.md, 96_limitations.md,
98_running.md and 99_sources.md. Sections are grouped into three Parts (PARTS below) but keep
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
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
SRC = os.path.join(DOCS, "source")
OUT_CACHE = os.path.join(DOCS, ".outputs")

PARTS = [
    ("I", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 25, 26, 27, 28, 29, 30, 31, 34, 35,
           43, 44, 55, 83, 84, 85]),
    ("II", [13, 14, 17, 20, 22, 32, 33, 38, 39, 40, 41, 42, 60, 61, 62,
            66, 68, 69, 75, 76, 88]),
    ("III", [15, 16, 18, 19, 21, 23, 24, 36, 37, 45, 46, 47, 48, 49, 50, 51, 52,
             53, 54, 56, 57, 58, 59, 63, 64, 65, 67, 70, 71, 72, 73, 74, 77, 78,
             86, 87, 89]),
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


def load_limits():
    """One-line limits per toy from docs/limits.tsv, keyed 'SS/LL'."""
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
            sys.exit(f"no limits line for toy {section_num}/{name[:2]} in docs/limits.tsv")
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
    # 36 sections bold the status line and sections 37 to 39 do not, so accept both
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


def shared_block():
    """Render docs/source/shared.tsv as the table of reused quantities."""
    rows = []
    for ln in open(os.path.join(SRC, "shared.tsv"), encoding="utf-8"):
        parts = ln.rstrip("\n").split("\t")
        if len(parts) != 5 or parts[0] == "key":
            continue
        _, value, meaning, sections, _ = parts
        secs = ", ".join(sections.split())
        rows.append(f"| {value} | {meaning} | {secs} |")
    head = ["| Value | What it is | Sections that state it |", "|---|---|---|"]
    return "\n".join(head + rows)


def main():
    run = "--no-run" not in sys.argv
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
                    read(n).replace("<!-- SHARED -->", shared_block()))
             for n in ("06_start_here.md", "01_notation.md", "02_find_your_idea.md",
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


PLAYGROUND = """## What this study asks

What can established physics say about where consciousness comes from, and what can
it not say? Eighty-nine sections take one idea each, from Orch OR and integrated
information through the electromagnetic field theories and on to near-death reports,
telepathy, remote viewing, hauntings, black holes, trance, stars, death and a coin flip. Each gives its idea the strongest form it has, works out what
would have to be physically true for it to hold, and names the observation that would
prove it wrong.

It is written with AI assistance. It is a working draft, it is not peer reviewed, and
no human specialist has read it. It does not claim to have settled anything. What it
offers is narrower. Its numbers are meant to be traceable: each should cite a source, be
printed by a program you can run, or show its arithmetic in the text, and [Open
checks](study/open-checks.md) lists the ones known to fall short. Every claim says how
well it is supported, and every figure the study has had to withdraw is still listed next
to what replaced it.

![Six renderings of candidate tunnel structures, five of them scored, with a chart of how the bright region changes as the observer moves inward](figures/17_tunnel_physics_comparison/05_side_by_side_and_looming.png)

*Six renderings of candidate tunnel structures, each from its own optics, and the trait
that divides them: does the bright region grow as the observer moves in, or shrink? Five
are scored; the photon ring is a second view of the black hole rather than a candidate of
its own. Three shrink, which rules them out if the light does grow. The cortical front and
the wormhole both grow, and have to be separated on other traits. That conditional carries
the weight here. One corpus has ever coded the trait: Drab (1981), where 22 of the 30
tunnel cases that mentioned a light said it grew larger, in a sample that was not
NDE-specific and that this study has read second-hand. The optics of each structure is
established physics; the scoring, the comparison and the reading of the reports are this
study's own work and open to rescoring ([section 17](study/17-tunnel-physics-comparison.md)).*

## One argument, from the equation to the falsifier

The cemi field theory holds that the brain's electromagnetic field is where conscious
information lives. That requires the field to be strong enough to affect the firing of
the neurons producing it. This study puts that field at about 1 mV/mm.

A field acts on a neuron by moving the voltage across its membrane. How far has been
measured: 0.12 mV for each mV/mm in rat hippocampus (Bikson and colleagues 2004), and
about twice that in ferret cortex (Fröhlich and McCormick 2010). That has to compete with
the neuron's own noise. Heat is no obstacle, since the field clears thermal noise about
nine times over. The whole noise is larger: 0.19 to 0.54 mV, measured in cells of rat
cortex (Jacobson and colleagues 2005).

So in one cell at one moment the field is somewhere between 4.5 times under the noise and
3 times over it, depending on whose measurements are used. Networks do better than single
cells. Slices of ferret cortex began to respond at between 0.25 and 0.5 mV/mm, which is
less than the brain makes for itself. The physical step the theory needs is therefore
open. Its larger claim, that the field is where experience happens, gains nothing from
this, because any theory that cares about when neurons fire can use the same effect.

Until version 1.8.5 this page said the field was about forty times too weak. That rested
on a guess about how a cell collects a field, and the measurement has replaced it.

The falsifier is stated so it can fail. Record the field in a living, awake cortex, play
back an equal and opposite one, and leave the synapses alone. In slices, halving the
field that way made the phases of the rhythm vary 11 % more in length. If the same thing
in an awake cortex changes neither the timing of spikes nor the rhythm, in a sample large
enough to have seen that 11 %, the step fails ([section 4](study/04-cemi-field.md)).

## What it has got wrong

The record holds 95 corrections so far. Each is listed with what it said, what it says
now, and whether the conclusion it was supporting survived, so a reader who quoted an
earlier version can find out. Three of them:

| Where | It said | It says now | Conclusion |
|---|---|---|---|
| 36, the dilution radius | Two hidden dimensions at 1 TeV need a radius of 2.41 mm | 0.48 mm. Section 23 defines the Planck mass as reduced and section 36 used the unreduced one, a factor of 5.01 | Survives, and strengthens |
| 4, the noise floor | The brain's own field is about forty times too weak to be felt over a neuron's own noise | Within a factor of a few of it. The old figure guessed how far a field moves a cell's voltage, and the measured value is twelve times larger | Does not survive |
| 94, the xenon sizing | Six cells and roughly 120 animals | 1,110. The 120 was six cells at 20 an arm, written two sentences after calling 20 underpowered | Survives as an experiment, not as a costing |

Every gate in this repository passed every one of these. That is the useful fact about
them, and the [Limitations](study/limitations.md) now say what it means: a gate holds a
number in the prose to the program that computes it, and cannot tell whether the physics
in the program is right.

## How it is held together

[Corrections](study/running.md#corrections) is the full record. The rest of the
machinery is there to make the work checkable, not to make it true.

| | |
|---|---|
| 89 sections, one idea each | each with status, core formula, predictions and falsifiers, evidence, criticism |
| 445 runnable programs | every chart is drawn by one of them, and most of the calculated numbers are printed by one |
| 2,482 labelled claims | Established, Contested, Speculative, or Proposed here |
| 26 automated checks | run on every push, with a rebuild that fails if anything but the date differs in the built pages |
| 95 published corrections | with the figure each one replaced |

None of that establishes that anything here is correct. It establishes that the figures
the checks can reach match the programs, that the pages match their sources, and that the record of what
changed is complete. Whether the physics is right is a separate question, and an open
one: no specialist has reviewed this.

## Where to start

Pick the line that sounds like what you came for.

| If you want to | Go to |
| --- | --- |
| Look up an idea you have been wondering about | [Find your idea](study/find-your-idea.md), 324 plain questions mapped to the page that takes each apart |
| See the whole picture at a glance | [Synthesis](study/synthesis.md), which marks every pair of sections as sharing, clashing or untouched |
| Check what the study is actually claiming | [The claims this study rests on](study/claims.md), every figure with its source, label and grade |
| Try some exploratory maths | [Sampler equations](study/samplers.md), five written here, each with a limit check and a number |
| See what two areas predict together | [New concepts from cross-links](study/cross-links.md), five pairs and what each pair predicts alone |
| Read about consciousness itself | Part I below, from Orch OR and IIT through to where consciousness came from |
| Read about telepathy, near-death reports or hauntings | Part II below, each one treated as if true and then tested |
| Read the speculative constructions | Part III below, including people beside stars, what a fundamental consciousness would be like, how the author's own view did when it was tested, and the choices it still has to make |
| Play | Part IV below, twenty strange ideas built to see what they do |
| Run something | `python run_toys.py 1`, or any section number |
| Know what is still wrong with it | [Open checks](study/open-checks.md) and [Limitations](study/limitations.md) |
| Add to it, as a person or as an AI | [AGENTS.md](AGENTS.md), which says where everything lives and what the checks enforce |

## How to use it

**Find an idea.** [Find your idea](study/find-your-idea.md) maps plain questions,
such as whether the brain is a quantum computer or whether two minds could reach
each other, to the page that takes each one apart.

**Read one page.** Every section states the idea it is isolating, its core formula,
what would make it work, what stops it, the evidence either way with a grade on each
piece, and the measurement that would settle it, with the sample size that
measurement needs.

**Run a toy.** Each page has five programs, from a one-screen demonstration to a
small model. They need Python and the packages in `requirements.txt`.

```bash
pip install -r requirements.txt
python run_toys.py 1          # the five toys of section 1
python run_toys.py 1/03 -v    # one toy, with its output
```

**Try your own.** Every toy is a single file that prints numbers and draws one
figure. Copy the nearest one, change the physics, and watch what the numbers do.
[How this was built](study/running.md) says how the pages are generated and what
each check enforces, so an addition can be held to the same standard.

## If you have seen something yourself

First-person reports count here. Somebody who notices carefully is often the first
to notice at all, and several of the claims in this study exist because people
reported something before anyone measured it. What a report cannot do by itself is
tell you which of several explanations is right, because memory rewrites itself
around what happened next and a near miss is easy to forget.

Four habits make an observation worth far more, and they cost almost nothing:

- **Write it down before you check.** A note made before the outcome is known is
  evidence. The same note made afterwards is a memory of a memory.
- **Date it, and say how sure you were.** "Fairly sure, Tuesday morning" can be
  weighed later. "I knew it" cannot.
- **Record the misses too.** A run of hits means nothing without the denominator.
  The misses are what turn a story into a measurement.
- **Say what else it could have been.** Naming the ordinary explanation yourself
  is what separates an observation from a conviction.

A report kept that way is graded **First-person report** where it appears, which
says plainly what it is: something a careful person saw, not yet a measurement.

## What the labels mean

Each claim and each toy carries one: **Established** for textbook physics,
**Contested** where specialists disagree, **Speculative** for an idea with no
evidence either way, and **Proposed here** for something worked out in this study
that nobody has tested. An idea labelled Speculative is not being advanced as true.
It is being taken seriously enough to find out what would make it false.
"""


def page_name(path):
    """docs/source/sections/22_instant_telepathy_physics.md -> 22-instant-telepathy-physics."""
    stem = os.path.basename(path)[:-3]
    return stem.replace("_", "-")


def split_build(header, sec_text, front, tail, parts):
    """One page per section under study/, plus a front page GitHub will render.

    GitHub refuses to display a markdown file over about 512 KB, and the single
    file is 2.4 MB, so the published form is a page each. The pieces were always
    written separately and only joined at the end, so this is a reshuffle.
    """
    files = {}
    order = []          # (page path, its own first heading) in reading order

    def add(path, text):
        files[path] = text.strip() + "\n"
        order.append((path, headings(text, 2)[0] if headings(text, 2) else ""))

    front_names = ("start-here", "notation", "find-your-idea", "reading-paths",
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

    # The front page: what this is, how to use it, and where everything lives.
    title, _, abstract = header.partition("\n")
    draft, _, abstract = abstract.strip().partition("\n")
    contents = ["## Contents", ""]
    for path, heading in order:
        if not heading:
            continue
        indent = "  " if path.startswith("study/") and re.match(r"study/\d\d-", path) else ""
        contents.append(f"{indent}- [{heading}]({path})")
    # The DOI badge lives in 00_header.md so the study pages carry it, but in the README
    # it has to sit at the top to read as a badge rather than as a line of markup a
    # hundred lines down, which is where it landed when it was first added.
    badge, body = "", []
    for line in abstract.strip().split("\n"):
        if line.startswith("[![DOI]") and not badge:
            badge = line
        else:
            body.append(line)
    readme = "\n\n".join(part for part in [
        title.strip(),
        draft.strip(),
        badge,
        PLAYGROUND.strip(),
        "\n".join(body).strip(),
        "\n".join(contents),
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
