"""Adversarial tests for tools/check_zenodo.py.

Zenodo rejected this repository's releases twice, both times silently as far as
the build was concerned: every gate passed and the archive simply never
appeared. The gate exists so the third kind of failure cannot be silent, and
these tests break the metadata one way at a time and require it to notice.
"""
import importlib.util
import json
import os
import shutil

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_gate():
    spec = importlib.util.spec_from_file_location(
        "check_zenodo", os.path.join(ROOT, "tools", "check_zenodo.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def sandbox(tmp_path):
    gate = load_gate()
    (tmp_path / "docs").mkdir()
    shutil.copy(os.path.join(ROOT, ".zenodo.json"), tmp_path / ".zenodo.json")
    shutil.copy(os.path.join(ROOT, "CITATION.cff"), tmp_path / "CITATION.cff")
    shutil.copy(os.path.join(ROOT, "docs", "VERSION"), tmp_path / "docs" / "VERSION")
    (tmp_path / "docs" / "source").mkdir()
    for name in ("00_header.md", "98_running.md"):
        shutil.copy(os.path.join(ROOT, "docs", "source", name),
                    tmp_path / "docs" / "source" / name)
    gate.ROOT = str(tmp_path)
    return gate, tmp_path


def rewrite(folder, change):
    path = folder / ".zenodo.json"
    data = json.load(open(path, encoding="utf-8"))
    change(data)
    json.dump(data, open(path, "w", encoding="utf-8"), indent=2)


def test_the_real_metadata_agrees(sandbox):
    gate, _ = sandbox
    assert gate.main() == 0


def test_a_licence_given_as_a_list_is_caught(sandbox):
    """Exactly what Zenodo rejected in v1.4.0 and v1.4.1."""
    gate, folder = sandbox
    rewrite(folder, lambda d: d.update(license=["MIT", "CC-BY-4.0"]))
    assert gate.main() == 1


def test_an_uppercase_licence_is_caught(sandbox):
    gate, folder = sandbox
    rewrite(folder, lambda d: d.update(license="CC-BY-4.0"))
    assert gate.main() == 1


def test_a_version_that_drifted_from_citation_cff_is_caught(sandbox):
    gate, folder = sandbox
    rewrite(folder, lambda d: d.update(version="9.9.9"))
    assert gate.main() == 1


def test_a_version_that_drifted_from_docs_version_is_caught(sandbox):
    gate, folder = sandbox
    (folder / "docs" / "VERSION").write_text("9.9.9\n", encoding="utf-8")
    assert gate.main() == 1


def test_a_title_that_drifted_is_caught(sandbox):
    """The citation box on GitHub and the DOI record must not say different things."""
    gate, folder = sandbox
    rewrite(folder, lambda d: d.update(title="Something else entirely"))
    assert gate.main() == 1


def test_a_dropped_author_is_caught(sandbox):
    gate, folder = sandbox
    rewrite(folder, lambda d: d.update(creators=[{"name": "Nobody, A"}]))
    assert gate.main() == 1


def test_a_publication_without_a_publication_type_is_caught(sandbox):
    gate, folder = sandbox
    rewrite(folder, lambda d: d.pop("publication_type"))
    assert gate.main() == 1


def test_json_that_zenodo_could_not_parse_is_caught(sandbox):
    gate, folder = sandbox
    (folder / ".zenodo.json").write_text("{ not json", encoding="utf-8")
    assert gate.main() == 1


# --- what GitHub actually renders ---
#
# Section 19 published an error box in place of a formula, because GitHub's markdown
# parser removed a backslash before its mathematics renderer ever saw the line. The
# source was valid LaTeX and every gate passed. These tests put each shape back and
# require tools/check_math_rendering.py to catch it.

def load_math_gate():
    spec = importlib.util.spec_from_file_location(
        "check_math_rendering", os.path.join(ROOT, "tools", "check_math_rendering.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def pages(tmp_path):
    gate = load_math_gate()
    (tmp_path / "sections").mkdir()
    gate.SRC = str(tmp_path)
    gate.ROOT = str(tmp_path)
    return gate, tmp_path


def write(folder, body):
    (folder / "sections" / "99_test.md").write_text(body + "\n", encoding="utf-8")


def test_clean_mathematics_passes(pages):
    gate, folder = pages
    write(folder, r"The ratio is $C=\dfrac{\text{triangles at }i}{k_i(k_i-1)/2}$ here.")
    assert gate.main() == 0


def test_the_real_repository_passes():
    """Not a sandbox: the actual sources, as GitHub will receive them."""
    assert load_math_gate().main() == 0


@pytest.mark.parametrize("formula, why", [
    (r"$C=\dfrac{\#\text{triangles}}{2}$", "the hash that printed an error box in section 19"),
    (r"$$\text{subjects}=\{S:\Phi(S)>0\}$$", "braces that silently vanish"),
    (r"$\alpha\text{ (Kehagias \& Sfetsos)}$", "an ampersand, an alignment character"),
    (r"$a\_b$", "an underscore"),
    (r"$50\%$", "a per-cent sign"),
])
def test_a_backslash_escape_inside_mathematics_is_caught(pages, formula, why):
    gate, folder = pages
    write(folder, f"Text around {formula} more text.")
    assert gate.main() == 1, why


# Version 1.15.2: a reader's picture showed a formula in a red box and a logarithm with a stray "!".
# Reading every page back from GitHub found 342 formulas in these shapes.
@pytest.mark.parametrize("line, words", [
    (r"$$\kappa\,\frac{a}{b}$$", "strips the backslash"),
    (r"- in a list, $C=B\log_2\!\left(1+x\right)$", "strips the backslash"),
    (r"| a table | $a\;b$ |", "strips the backslash"),
    (r"$D(q\|p)$", "strips the backslash"),
    (r"$$\begin{cases}a & b\\ c & d\end{cases}$$", "strips the backslash"),
    (r"$\operatorname{Var}(x)$", "refuses to draw"),
    (r"a noise of 13.1 $\mu$V", "touches"),
    (r"a rate in s$^{-1}$, as before", "touches"),
    (r"a time (about $1/(2r)$), and then", "ends in a bracket"),
    (r"| the overlap | $|\langle a|b\rangle|^2$ is 1 |", "no partner"),
    (r"the scale $M_*$ and again $M_*$", r"use \ast"),
    ("where $\\mathrm{BF}_{01}$ runs\nto 4.9, and $\\mathrm{BF}_{01}>3$ holds", "underscore"),
])
def test_a_shape_that_github_breaks_is_caught(pages, line, words):
    gate, folder = pages
    write(folder, line)
    faults, _ = gate.check(line)
    assert faults and any(words in said for _, said in faults), faults
    assert gate.main() == 1


@pytest.mark.parametrize("line", [
    r"$$C=B\log_2\left(1+\frac SN\right)\ \ge\ R,\qquad D(q\ \Vert\ p)$$",
    r"$\mathrm{Var}(x)$, $M_\ast$ and $\mathrm{PCI}^{\ast}$: 13.1 µV (or $2.4\times10^{5}$).",
    r"| $\lvert\langle a\vert b\rangle\rvert^2$ | $n_a$ and $n_b$ |",
    r"where $\mathrm{BF}_ {01}$ runs to 4.9, and $\mathrm{BF}_ {01}>3$ holds",
    "The agency paid $874 for a first try, then $50,000, and about $20 million was spent, $11 million of it late.",
    r"`$a\,b$` in code, and `docs/a_b_c.md` beside [a link](x/_y_.md) and $a_b$",
])
def test_a_shape_that_github_draws_is_left_alone(pages, line):
    gate, _ = pages
    assert gate.check(line)[0] == []


def test_the_shared_table_shows_whole_formulas():
    """The file holds what to search for, which can begin inside a formula. The page must not."""
    spec = importlib.util.spec_from_file_location("build", os.path.join(ROOT, "tools", "build_readme.py"))
    build = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(build)
    assert build.whole_formula("0.48$ mm") == "$0.48$ mm"
    assert build.whole_formula(r"2.9\times10^{42}") == r"$2.9\times10^{42}$"
    assert build.whole_formula("1,932") == "1,932"


def test_a_tag_like_less_than_is_caught(pages):
    gate, folder = pages
    write(folder, r"The condition $|L|<b$ holds.")
    assert gate.main() == 1


def test_a_less_than_before_a_digit_is_allowed(pages):
    """Only a letter can begin an HTML tag, so $x<3$ is fine and must not be churned."""
    gate, folder = pages
    write(folder, r"The condition $x<3$ holds.")
    assert gate.main() == 0


def test_a_doi_missing_from_the_badge_is_caught(sandbox):
    """The citation file, the badge and the cite block must name one DOI."""
    gate, folder = sandbox
    source = folder / "docs" / "source"
    (source / "00_header.md").write_text("# Title\n\nNo badge here.\n", encoding="utf-8")
    (source / "98_running.md").write_text("Cite: 10.5281/zenodo.25642966\n", encoding="utf-8")
    assert gate.main() == 1


def test_two_different_dois_are_caught(sandbox):
    gate, folder = sandbox
    source = folder / "docs" / "source"
    doi = "10.5281/zenodo.25642966"
    (source / "00_header.md").write_text(f"badge {doi}\n", encoding="utf-8")
    (source / "98_running.md").write_text("cite 10.5281/zenodo.99999999\n", encoding="utf-8")
    assert gate.main() == 1


# --- what GitHub actually renders: tables ---
#
# The corrections table carried a blank line in the middle of it, and the claims
# registry carried five. A markdown table ends at the first blank line, so every row
# below one of those breaks reached the reader as a paragraph of pipe characters:
# 247 of the registry's 351 rows, on the published page, for as long as it existed.
# The source was valid markdown, the build reproduced it exactly and every gate
# passed. These tests put each shape back and require the gate to catch it.

def load_table_gate():
    spec = importlib.util.spec_from_file_location(
        "check_table_rendering", os.path.join(ROOT, "tools", "check_table_rendering.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def table_pages(tmp_path):
    gate = load_table_gate()
    (tmp_path / "sections").mkdir()
    gate.SRC = str(tmp_path)
    gate.ROOT = str(tmp_path)
    return gate, tmp_path


GOOD = "| Where | It said |\n|---|---|\n| 4, the floor | the noise floor |\n"


def test_a_whole_table_passes(table_pages):
    gate, folder = table_pages
    write(folder, GOOD)
    assert gate.main() == 0


def test_a_blank_line_inside_a_table_is_caught(table_pages):
    gate, folder = table_pages
    write(folder, GOOD + "\n| 8, the conversion | an endpoint |\n")
    assert gate.main() == 1


def test_rows_with_no_header_are_caught(table_pages):
    gate, folder = table_pages
    write(folder, "Some prose about the parallels.\n\n| Cosmic selection | 19.5 |\n")
    assert gate.main() == 1


def test_a_separator_where_the_header_belongs_is_caught(table_pages):
    gate, folder = table_pages
    write(folder, "|---|---|\n| 4, the floor | the noise floor |\n")
    assert gate.main() == 1


def test_an_escaped_pipe_is_not_a_cell_break(table_pages):
    """Section 36 writes an absolute value as \\|r\\| inside a cell."""
    gate, folder = table_pages
    write(folder, "| The size | Against a null |\n|---|---|\n| \\|r\\| = 0.3 | 125 subjects |\n")
    assert gate.main() == 0


def test_a_dropped_column_is_caught(table_pages):
    gate, folder = table_pages
    write(folder, "| Where | It said | It says now |\n|---|---|---|\n| 4, the floor | only two |\n")
    assert gate.main() == 1


def test_mathematics_may_carry_a_pipe(table_pages):
    gate, folder = table_pages
    write(folder, "| Horizons | What it is |\n|---|---|\n"
                  "| blanket | $\\mu\\perp\\eta\\mid b$ | and a stray pipe | here |\n")
    assert gate.main() == 0


def test_the_real_repository_tables_pass():
    """Not a sandbox: the actual sources, as GitHub will receive them."""
    assert load_table_gate().main() == 0


# --- toy constants against the shared registry ---
#
# shared.tsv declared body temperature as 310 K "for every thermal figure" and named
# sections 04 and 08. Section 08's own toy ran at 310.15, and so did section 19's, while
# eleven others ran at 310. No figure moved, every gate passed, and the registry
# disagreed with two toys in silence. These tests put that shape back.

def load_const_gate():
    spec = importlib.util.spec_from_file_location(
        "check_shared_constants", os.path.join(ROOT, "tools", "check_shared_constants.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def toy_tree(tmp_path):
    gate = load_const_gate()
    (tmp_path / "docs" / "source").mkdir(parents=True)
    (tmp_path / "toys" / "08_x").mkdir(parents=True)
    (tmp_path / "docs" / "source" / "shared.tsv").write_text(
        "key\tvalue\tmeaning\tsections\tretired\nbody_temp\t310 K\tbody temperature\t04 08\t\n",
        encoding="utf-8")
    gate.ROOT = str(tmp_path)
    gate.SHARED = str(tmp_path / "docs" / "source" / "shared.tsv")
    return gate, tmp_path


def write_toy(folder, body):
    (folder / "toys" / "08_x" / "01_t.py").write_text(body + "\n", encoding="utf-8")


def test_a_matching_constant_passes(toy_tree):
    gate, folder = toy_tree
    write_toy(folder, "T_BODY = 310.0  # K")
    assert gate.main() == 0


def test_a_constant_that_disagrees_with_the_registry_is_caught(toy_tree):
    gate, folder = toy_tree
    write_toy(folder, "T_BODY = 310.15  # 37 C")
    assert gate.main() == 1


def test_a_constant_the_registry_does_not_name_is_ignored(toy_tree):
    gate, folder = toy_tree
    write_toy(folder, "SOME_OTHER = 42.0")
    assert gate.main() == 0


def test_rounding_within_a_part_in_ten_thousand_passes(toy_tree):
    gate, folder = toy_tree
    write_toy(folder, "T_BODY = 310.01")
    assert gate.main() == 0


def test_the_real_repository_constants_agree():
    """Not a sandbox: the actual toys against the actual registry."""
    assert load_const_gate().main() == 0


# --- links that lead nowhere ---
#
# Two links in the front page's own text named pages that do not exist, through every
# version up to 1.8.4. The build places links written as headings and never looked
# at links written as file paths.

def load_link_gate():
    spec = importlib.util.spec_from_file_location(
        "check_links", os.path.join(ROOT, "tools", "check_links.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def site(tmp_path):
    (tmp_path / "study").mkdir()
    (tmp_path / "study" / "04-cemi-field.md").write_text(
        "## 4. The field\n\nBack to [the front](../README.md#front).\n", encoding="utf-8")
    return tmp_path


def front(folder, body):
    (folder / "README.md").write_text("# Front\n\n" + body + "\n", encoding="utf-8")


def test_good_links_pass(site):
    front(site, "[a](study/04-cemi-field.md) [b](study/04-cemi-field.md#4-the-field) "
                "[c](https://example.org/x.md)")
    problems, checked = load_link_gate().broken_links(str(site))
    assert problems == [] and checked == 3


def test_a_link_to_a_missing_page_is_caught(site):
    """Exactly what the front page carried."""
    front(site, "[section 4](study/cemi-field.md)")
    problems, _ = load_link_gate().broken_links(str(site))
    assert [p[1] for p in problems] == ["study/cemi-field.md"]


def test_a_link_to_a_missing_heading_is_caught(site):
    front(site, "[section 4](study/04-cemi-field.md#5-the-field)")
    problems, _ = load_link_gate().broken_links(str(site))
    assert len(problems) == 1


def test_a_link_inside_code_is_left_alone(site):
    front(site, "```text\n[x](study/nowhere.md)\n```")
    problems, _ = load_link_gate().broken_links(str(site))
    assert problems == []
