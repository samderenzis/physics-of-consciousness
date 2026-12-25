"""Fail if a gate in tools/ is not run by the CI workflow.

Eleven of thirteen gates were on disk and not in .github/workflows/ci.yml, so a push
would have gone green while most of the study's own checks never ran. This gate closes
that: every tools/check_*.py that can fail has to appear in the workflow, and every
reporter has to appear in the step that is allowed not to fail.

A tool is a reporter if its own docstring says it reports rather than fails. Add a new
gate and this fails until the workflow runs it, which is the point.
"""

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, "tools")
WORKFLOW = os.path.join(ROOT, ".github", "workflows", "ci.yml")

# This gate cannot sensibly require itself, and the publication gate runs check_verify
# a second way, on release tags only.
SELF = "check_ci_covers_gates.py"

# The two tools that print findings and exit 0. Reading this off a docstring was tried
# first and got both of them wrong, so they are named.
REPORTERS = ("check_evidence_overlap.py", "find_unregistered_figures.py")


def gate_files():
    """Every checking tool on disk, split into the ones that fail and the ones that report.

    A reporter named here but absent from tools/ is a problem too, because the workflow
    would be running something that is gone.
    """
    fails, reports = [], []
    for name in sorted(os.listdir(TOOLS)):
        if not (name.startswith("check_") or name.startswith("find_unregistered")):
            continue
        if name == SELF or not name.endswith(".py"):
            continue
        (reports if name in REPORTERS else fails).append(name)
    return fails, reports


def workflow_text():
    """The workflow, and the one step that is allowed not to fail the build."""
    text = open(WORKFLOW, encoding="utf-8").read()
    lenient = re.findall(r"\|\| true", text)
    return text, len(lenient)


def missing_from(names, text):
    """Which of these tools the workflow never names."""
    return [n for n in names if n not in text]


def not_lenient(names, text):
    """Reporters the workflow runs without allowing them to fail."""
    loose = []
    for name in names:
        for line in text.split("\n"):
            if name in line and "|| true" not in line:
                loose.append(name)
                break
    return loose


def main():
    fails, reports = gate_files()
    text, lenient_steps = workflow_text()
    problems = []
    for name in REPORTERS:
        if not os.path.exists(os.path.join(TOOLS, name)):
            problems.append(f"tools/{name} is named as a reporter and is not on disk")
    for name in missing_from(fails, text):
        problems.append(f"the workflow does not run tools/{name}, which can fail")
    for name in missing_from(reports, text):
        problems.append(f"the workflow does not run tools/{name}, which reports only")
    for name in not_lenient(reports, text):
        problems.append(f"tools/{name} reports only, so the workflow should let it pass")

    print(f"Gates that can fail: {len(fails)}. Reporters: {len(reports)}."
          f" Steps allowed not to fail: {lenient_steps}.")
    if problems:
        print(f"{len(problems)} problem(s):")
        for problem in problems:
            print(f"    {problem}")
        return 1
    print("Every gate in tools/ is run by .github/workflows/ci.yml, and the reporters"
          " are run where a report cannot fail the build: gate passes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
