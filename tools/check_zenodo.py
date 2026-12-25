#!/usr/bin/env python3
"""Hold .zenodo.json, CITATION.cff and docs/VERSION to the same answers.

Zenodo accepts only a subset of the Citation File Format: a CITATION.cff whose
`license` is a list, which the format allows and this repository needs because
the prose and the programs carry different licences, is rejected outright. That
is why .zenodo.json exists here, and v1.4.0 and v1.4.1 both failed to archive
before it did.

But Zenodo reads .zenodo.json and ignores CITATION.cff entirely when both are
present, so the two can drift apart and nothing would say so: the citation box
on GitHub would show one thing and the DOI record another. This gate is what
says so. It holds the title, the version and the authors identical across both
files and against docs/VERSION, and it checks that the licence Zenodo is given
is a single lower-case SPDX string, which is the form that failed twice.

It cannot check that the metadata is *right*, only that the three files agree.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPDX = re.compile(r"^[a-z0-9.\-]+$")


def cff_value(text, key):
    """A top-level scalar from the CITATION.cff, without a YAML parser."""
    match = re.search(rf'^{key}:\s*"?(.+?)"?\s*$', text, re.M)
    return match.group(1) if match else None


def main():
    problems = []
    zpath = os.path.join(ROOT, ".zenodo.json")
    cpath = os.path.join(ROOT, "CITATION.cff")

    for path in (zpath, cpath, os.path.join(ROOT, "docs", "VERSION")):
        if not os.path.exists(path):
            print(f"{os.path.basename(path)} is missing")
            return 1

    try:
        zen = json.load(open(zpath, encoding="utf-8"))
    except json.JSONDecodeError as error:
        print(f".zenodo.json is not valid JSON, so Zenodo would reject it: {error}")
        return 1

    cff = open(cpath, encoding="utf-8").read()
    version = open(os.path.join(ROOT, "docs", "VERSION"), encoding="utf-8").read().strip()

    for field, cff_key in (("title", "title"), ("version", "version")):
        theirs, ours = zen.get(field), cff_value(cff, cff_key)
        if theirs != ours:
            problems.append(f"{field}: .zenodo.json says {theirs!r},"
                            f" CITATION.cff says {ours!r}")
    if zen.get("version") != version:
        problems.append(f"version: .zenodo.json says {zen.get('version')!r},"
                        f" docs/VERSION says {version!r}")

    # the authors have to be the same people, written Family, Given for Zenodo
    cff_authors = re.findall(r"- family-names:\s*(.+?)\s*\n\s*given-names:\s*(.+?)\s*\n",
                             cff + "\n")
    wanted = [f"{family}, {given}" for family, given in cff_authors]
    got = [c.get("name") for c in zen.get("creators", [])]
    if wanted != got:
        problems.append(f"creators: .zenodo.json has {got}, CITATION.cff has {wanted}")

    # the DOI now appears in three places a reader meets: the citation file GitHub's
    # "Cite this repository" button reads, the badge at the top of the study, and the
    # block anyone citing it will copy. They have to be one DOI.
    doi = cff_value(cff, "doi")
    if doi:
        def page(name):
            path = os.path.join(ROOT, "docs", "source", name)
            if not os.path.exists(path):
                problems.append(f"{name} is missing, so the DOI in CITATION.cff is unchecked")
                return ""
            return open(path, encoding="utf-8").read()

        header, running = page("00_header.md"), page("98_running.md")
        for where, text in (("the badge in 00_header.md", header),
                            ("the cite block in 98_running.md", running)):
            if doi not in text:
                problems.append(f"CITATION.cff gives the DOI {doi}, which is not in {where}")
        for found in set(re.findall(r"10\.5281/zenodo\.\d+", header + running)) - {doi}:
            problems.append(f"a different DOI, {found}, appears beside the one in CITATION.cff")

    licence = zen.get("license")
    if not isinstance(licence, str):
        problems.append("license in .zenodo.json must be one string, not a list:"
                        " a list is what Zenodo rejected in v1.4.0 and v1.4.1")
    elif not SPDX.match(licence):
        problems.append(f"license {licence!r} is not a lower-case SPDX identifier")

    if zen.get("upload_type") == "publication" and not zen.get("publication_type"):
        problems.append("upload_type publication needs a publication_type")

    if problems:
        print(f"Zenodo metadata: {len(problems)} problems")
        for p in problems:
            print(" - " + p)
        return 1
    print(f"Zenodo metadata: .zenodo.json, CITATION.cff and docs/VERSION agree on title,"
          f" version {version} and authors; the licence Zenodo gets is {licence!r}.")
    print("Agreement only: whether the metadata is correct is for a human.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
