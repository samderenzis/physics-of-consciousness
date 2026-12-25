#!/usr/bin/env python3
"""Gate: no function may return a value that nothing anywhere reads.

Open check 33's other half. That check found parameters accepted and never read;
this one looks the other way, at values computed, returned, and then dropped by
every caller in the study. A return nobody reads is the same hazard in reverse:
the figure it carries is never compared with anything, so if it is wrong, no
test and no gate notices.

Most of the study's block functions both print and return, which is deliberate:
the print is for the reader of the README and the return is for the test that
pins the number. Those pass, because the test reads the value. A function fails
only when every call site in toys, tools and tests throws the value away. Then
either the return should go, or a test should be reading it.

How a call site counts as reading the value: the call is anything but a bare
expression statement. Assigned, compared, passed on, unpacked, asserted,
printed, indexed, iterated, returned again: all of those read it. A call
standing alone on its own line reads nothing. A function the scan never sees
called is not reported here, since that is a different fault and the test suite
covers it by importing and running every toy.

One deliberate loosening. A test may hold a table of function names and call
each through a variable, which is how the block table in tests/test_toys.py
reads these returns. The scan cannot follow that, so a name written as a string
anywhere in the scanned files counts as read. That is weaker than following the
call, and it means a name mentioned in a comment-like string would pass, but the
alternative is a gate that fails on the very test written to satisfy it. The
test is what pins the value; this gate only makes sure one exists.

Run: python tools/check_ignored_returns.py [dir ...]   (default: toys tools tests)
"""
import ast
import os
import sys

# Functions whose return value is deliberately for the caller to ignore. Each
# entry needs a reason here, so that nothing joins the list quietly.
ALLOWED = {
    # main(quick=...) returns an exit status by convention; run_toys.py calls it
    # for its side effects and reads the status only when a toy fails.
    "main",
    # savefig returns the path it wrote, as a convenience for a caller that wants
    # to report it. Every toy calls it last, for the file, and the figures are
    # checked by their presence on disk rather than by that path.
    "savefig",
}


def returns_a_value(node):
    """True when the function has a return with something after it."""
    for sub in ast.walk(node):
        if isinstance(sub, ast.Return) and sub.value is not None:
            # a bare `return None` carries nothing, so it does not count
            if not (isinstance(sub.value, ast.Constant) and sub.value.value is None):
                return True
    return False


def defined_functions(tree):
    """Every function in the file that returns a value, by name and line."""
    out = {}
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if returns_a_value(node) and node.name not in ALLOWED:
                out.setdefault(node.name, node.lineno)
    return out


def call_sites(tree):
    """Every call in the file, as name -> whether any site reads the value."""
    discarded = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
            name = called_name(node.value)
            if name:
                discarded.add(name)
    read = set()
    for node in ast.walk(tree):
        for call in ast.walk(node):
            if not isinstance(call, ast.Call):
                continue
            name = called_name(call)
            if not name:
                continue
            read.add(name)
    # a name is read somewhere if it is called at all outside a bare statement
    return discarded, read


def called_name(call):
    """The plain name of what a call calls, or None for anything else."""
    if isinstance(call.func, ast.Name):
        return call.func.id
    if isinstance(call.func, ast.Attribute):
        return call.func.attr
    return None


def bare_statement_names(tree):
    """Names called as a bare expression statement in this file."""
    out = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
            name = called_name(node.value)
            if name:
                out.add(name)
    return out


def string_constants(tree):
    """Every string written in this file, for names a test dispatches by."""
    return {node.value for node in ast.walk(tree)
            if isinstance(node, ast.Constant) and isinstance(node.value, str)}


def value_reading_names(tree):
    """Names whose call result is used for something in this file."""
    out = set()
    bare = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
            bare.add(id(node.value))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and id(node) not in bare:
            name = called_name(node)
            if name:
                out.add(name)
    return out


def scan(paths):
    defined = {}        # name -> list of (path, line)
    bare = set()        # names called as a bare statement anywhere
    used = set()        # names whose value is read anywhere
    files = 0
    for root in paths:
        for base, dirs, names in os.walk(root):
            dirs[:] = [d for d in dirs if d != "__pycache__"]
            for name in sorted(names):
                if not name.endswith(".py"):
                    continue
                path = os.path.join(base, name)
                with open(path) as handle:
                    try:
                        tree = ast.parse(handle.read(), filename=path)
                    except SyntaxError as err:
                        print(f"{path}: could not parse: {err}")
                        return None
                files += 1
                for fn, line in defined_functions(tree).items():
                    defined.setdefault(fn, []).append((path, line))
                bare |= bare_statement_names(tree)
                used |= value_reading_names(tree)
                used |= string_constants(tree)
    return defined, bare, used, files


def main(argv):
    paths = argv[1:] or ["toys", "tools", "tests"]
    result = scan(paths)
    if result is None:
        return 1
    defined, bare, used, files = result

    ignored = []
    for name, places in sorted(defined.items()):
        if name in bare and name not in used:
            for path, line in places:
                ignored.append((path, line, name))

    for path, line, name in ignored:
        print(f"{path}:{line}: {name} returns a value and every call site drops it")
    print(f"{files} files scanned for returns nothing reads, "
          f"across {len(defined)} functions that return a value")
    if ignored:
        print("gate fails: read the value in a test, or drop the return")
        return 1
    print("every returned value is read somewhere: gate passes")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
