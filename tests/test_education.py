"""Adversarial tests for tools/check_education.py.

A gate nobody has watched fail is not evidence. Five faults in this repository's
own checking machinery were found across versions 1.2.0 and 1.3.0, and in every
case the gate had been passing for as long as it had been wrong. So this gate is
not merely run against the clean repository: each test breaks the pages in one
specific way and requires the gate to notice.

The fault each test introduces is one the educational pages could really take:
a status attached by hand rather than drawn from its section, a canonical marker
pointing nowhere, a figure with no toy behind it, a duplicated term, a dropped
link, a concept with no provenance, and a budget quietly exceeded.
"""
import importlib.util
import os
import shutil
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "docs", "source")


def load_gate():
    spec = importlib.util.spec_from_file_location(
        "check_education", os.path.join(ROOT, "tools", "check_education.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def sandbox(tmp_path):
    """A copy of the source pages the gate reads, pointed at by the gate's SRC.

    Pages the gate reads in full are copied whole. Every other source file is
    reduced to its own headings, which is all the gate needs from them: it
    resolves link destinations against them.
    """
    gate = load_gate()
    folder = tmp_path / "source"
    (folder / "sections").mkdir(parents=True)
    full = set(gate.PAGES) | {gate.NOTATION}
    for root, _, names in os.walk(SRC):
        rel = os.path.relpath(root, SRC)
        out = folder if rel == "." else folder / rel
        out.mkdir(parents=True, exist_ok=True)
        for name in names:
            if not name.endswith(".md"):
                continue
            source = os.path.join(root, name)
            if rel == "." and name in full:
                shutil.copy(source, out / name)
                continue
            with open(source, encoding="utf-8") as handle:
                heads = [line for line in handle if line.startswith("## ")]
            (out / name).write_text("".join(heads), encoding="utf-8")
    gate.SRC = str(folder)
    return gate, folder


def edit(folder, name, old, new):
    path = folder / name
    text = path.read_text(encoding="utf-8")
    assert text.count(old) >= 1, f"the test's own anchor is gone from {name}: {old[:40]}"
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def test_the_clean_pages_pass(sandbox):
    gate, _ = sandbox
    assert gate.main() == 0


def test_a_status_attached_by_hand_is_caught(sandbox):
    """The whole design is that a label reaches a reader only from its own section."""
    gate, folder = sandbox
    edit(folder, gate.PILOT, "### 8. Taking consciousness as fundamental",
         "### 8. Taking consciousness as fundamental **[E]**")
    assert gate.main() == 1


def test_a_canonical_marker_pointing_nowhere_is_caught(sandbox):
    """A marker naming a section that does not exist would silently emit nothing."""
    gate, folder = sandbox
    edit(folder, gate.PILOT, "<!-- CANON 01 -->", "<!-- CANON 97 -->")
    assert gate.main() == 1


def test_a_concept_without_provenance_is_caught(sandbox):
    """A concept whose marker is removed would be taught with no label at all."""
    gate, folder = sandbox
    edit(folder, gate.PILOT, "<!-- CANON 02 -->", "")
    assert gate.main() == 1


def test_a_figure_with_no_toy_behind_it_is_caught(sandbox):
    """Numbers belong in the sections, where a program prints them."""
    gate, folder = sandbox
    edit(folder, gate.PILOT, "The most mathematically developed theory",
         "It reaches 0.919 in the small subject. The most mathematically developed theory")
    assert gate.main() == 1


def test_a_duplicated_glossary_term_is_caught(sandbox):
    gate, folder = sandbox
    edit(folder, gate.NOTATION, "| Qualia |", "| Decoherence |")
    assert gate.main() == 1


def test_an_unclassified_glossary_term_is_caught(sandbox):
    gate, folder = sandbox
    edit(folder, gate.NOTATION, "| Established | 1, 3, 8, 12 |", "| Obvious | 1, 3, 8, 12 |")
    assert gate.main() == 1


def test_a_dropped_link_in_start_here_is_caught(sandbox):
    """A reader who cannot reach the claims register cannot check anything."""
    gate, folder = sandbox
    edit(folder, "06_start_here.md", "#the-claims-this-study-rests-on", "#somewhere-else")
    assert gate.main() == 1


def test_an_emptied_reading_path_is_caught(sandbox):
    gate, folder = sandbox
    path = folder / "07_reading_paths.md"
    text = path.read_text(encoding="utf-8")
    head, _, tail = text.partition("### Advanced")
    path.write_text(head + "### Advanced\n\nNothing here yet.\n", encoding="utf-8")
    assert gate.main() == 1


def test_going_over_budget_is_caught(sandbox):
    gate, folder = sandbox
    path = folder / gate.PILOT
    path.write_text(path.read_text(encoding="utf-8") + "\n\n" + ("padding " * 1200),
                    encoding="utf-8")
    assert gate.main() == 1


# --- the canonical panels, which the builder generates and this gate only counts ---
#
# tools/check_education.py proves every concept carries a marker. It does not prove the
# marker produces the right text, because the text is build_readme.py's work. These tests
# cover that seam: the panel a reader sees has to be the section's own status and the
# section's own falsifiers, and it has to follow the section when the section changes.

def load_builder():
    spec = importlib.util.spec_from_file_location(
        "build_readme", os.path.join(ROOT, "tools", "build_readme.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def pilot_sections():
    gate = load_gate()
    import re
    return re.findall(r"<!-- CANON (\d\d) -->",
                      open(os.path.join(SRC, gate.PILOT), encoding="utf-8").read())


@pytest.mark.parametrize("number", pilot_sections())
def test_every_panel_carries_its_own_sections_words(number):
    """Not a paraphrase of the status and falsifiers: the section's own text."""
    import glob
    import re
    builder = load_builder()
    panel = builder.canon_block(number)
    path = glob.glob(os.path.join(SRC, "sections", f"{number}_*.md"))[0]
    source = open(path, encoding="utf-8").read()

    status = re.search(r"\n(\*{0,2}Status:.*?)\n\n", source, re.S).group(1).strip()
    assert status in panel, f"section {number}'s status is not in its panel"

    falsifiers = re.search(r"\n### Predictions and falsifiers\n(.*?)(?=\n### )",
                           source, re.S).group(1).strip()
    assert falsifiers in panel, f"section {number}'s falsifiers are not in its panel"
    assert len(falsifiers.splitlines()) >= 1


def test_a_panel_follows_its_section_when_the_section_changes(tmp_path):
    """The point of generating the panel: there is no copy that can fall behind."""
    import glob
    import re
    builder = load_builder()
    folder = tmp_path / "source"
    (folder / "sections").mkdir(parents=True)
    for path in glob.glob(os.path.join(SRC, "sections", "*.md")):
        shutil.copy(path, folder / "sections" / os.path.basename(path))

    target = glob.glob(str(folder / "sections" / "02_*.md"))[0]
    text = open(target, encoding="utf-8").read()
    old = re.search(r"\n(\*{0,2}Status:.*?)\n\n", text, re.S).group(1).strip()
    open(target, "w", encoding="utf-8").write(
        text.replace(old, "**Status: Speculative.** Rewritten by this test.", 1))

    builder.SRC = str(folder)
    panel = builder.canon_block("02")
    assert "Rewritten by this test." in panel, "the panel did not follow its section"
    assert old not in panel, "the panel still carries the status the section no longer states"


def test_a_destination_that_does_not_exist_is_caught(sandbox):
    gate, folder = sandbox
    edit(folder, "07_reading_paths.md", "](#keep-in-mind)", "](#a-page-that-is-not-there)")
    assert gate.main() == 1


def test_a_bare_integer_figure_is_caught(sandbox):
    """The first version of this gate only caught decimals and thousands commas."""
    gate, folder = sandbox
    edit(folder, gate.PILOT, "The most mathematically developed theory",
         "It reaches 919 in the small subject. The most mathematically developed theory")
    assert gate.main() == 1


def test_a_panel_follows_its_section_when_the_falsifier_changes(tmp_path):
    """The status is half the promise; the falsifier is the half a reader acts on."""
    import glob
    import re
    builder = load_builder()
    folder = tmp_path / "source"
    (folder / "sections").mkdir(parents=True)
    for path in glob.glob(os.path.join(SRC, "sections", "*.md")):
        shutil.copy(path, folder / "sections" / os.path.basename(path))

    target = glob.glob(str(folder / "sections" / "02_*.md"))[0]
    text = open(target, encoding="utf-8").read()
    old = re.search(r"\n### Predictions and falsifiers\n(.*?)(?=\n### )",
                    text, re.S).group(1).strip()
    first = old.splitlines()[0]
    open(target, "w", encoding="utf-8").write(
        text.replace(first, "- **[C]** Rewritten falsifier, for this test.", 1))

    builder.SRC = str(folder)
    panel = builder.canon_block("02")
    assert "Rewritten falsifier, for this test." in panel, "the panel did not follow the falsifier"
    assert first not in panel, "the panel still carries a falsifier the section no longer states"
