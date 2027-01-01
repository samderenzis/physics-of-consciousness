#!/usr/bin/env python3
"""Gate: no function may accept a parameter it never reads.

Open check 33. Toy 13.3's power() took an alpha argument and used a hard-coded
2.5758, so every significance level but the default silently got the default's
answer. Nothing published was wrong, because the toy only ever called it at
0.005, but no gate would have caught it, and two more of the same kind were
worse: tools/recurring_structure.py's form constant accepted the amplitude it
starts from and ignored it, which is what sets the slowing exponent that
sections 14 and 29 report, and toys/_phi.py's cut_probs ignored the half of the
cut it is named for, so phi(nodes=...) would have credited a subsystem with the
information it receives from outside itself.

A parameter is read if its name appears as a load anywhere in the body, which
includes being passed on, so this is deliberately permissive: it catches the
argument that goes nowhere at all, not the one used lightly. The same pass
checks named constants, which are read across files: a constant counts as used
if any scanned file loads that name, so the shared constants in toys/_common.py
pass while a number written down in one toy and never used does not. That half
of the gate caught four more, one of which mattered: section 31's toy held the
published standard deviation of the silent Q10 and never carried it into the
functional share that section quotes.

Run: python tools/check_unused_params.py [dir ...]   (default: toys tools tests)
"""
import ast
import os
import sys

# Interface parameters: every toy's main is called as main(quick=...) by
# run_toys.py whether or not it has a short path, so an unread `quick` is the
# contract, not an oversight.
SKIP_NAMES = {"self", "cls", "quick", "args", "kwargs"}

# (path, function, name) deliberately accepted and not read. A module-level
# constant is written with "<module>" as the function. Each entry needs a reason
# here, so that nothing joins the list quietly.
ALLOWED = set()


def unread_params(tree):
    out = []
    for node in ast.walk(tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        a = node.args
        names = [p.arg for p in a.posonlyargs + a.args + a.kwonlyargs]
        if a.vararg:
            names.append(a.vararg.arg)
        if a.kwarg:
            names.append(a.kwarg.arg)
        read = set()
        for sub in ast.walk(node):
            if isinstance(sub, ast.Name) and isinstance(sub.ctx, ast.Load):
                read.add(sub.id)
            elif isinstance(sub, ast.Attribute):
                base = sub.value
                while isinstance(base, (ast.Attribute, ast.Subscript)):
                    base = base.value
                if isinstance(base, ast.Name):
                    read.add(base.id)
        for nm in names:
            if nm not in read and nm not in SKIP_NAMES:
                out.append((node.lineno, node.name, nm))
    return out


def module_constants(tree):
    """Module-level UPPER_CASE assignments, with the line each is written on."""
    out = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for tgt in node.targets:
                if isinstance(tgt, ast.Name) and tgt.id.isupper():
                    out[tgt.id] = node.lineno
    return out


def names_read(tree):
    read = set()
    for sub in ast.walk(tree):
        if isinstance(sub, ast.Name) and isinstance(sub.ctx, ast.Load):
            read.add(sub.id)
        elif isinstance(sub, ast.Attribute) and isinstance(sub.ctx, ast.Load) and isinstance(sub.value, ast.Name):
            read.add(sub.attr)                              # a shared module's constant, read as bm.RAYS
    return read


def main(argv):
    roots = argv[1:] or ["toys", "tools", "tests"]
    here = os.path.dirname(os.path.abspath(__file__))
    base = os.path.dirname(here)
    bad, checked = [], 0
    consts, read_anywhere = {}, set()
    for root in roots:
        for dirpath, _, files in os.walk(os.path.join(base, root)):
            for f in sorted(files):
                if not f.endswith(".py"):
                    continue
                path = os.path.join(dirpath, f)
                rel = os.path.relpath(path, base)
                checked += 1
                with open(path) as fh:
                    tree = ast.parse(fh.read(), filename=rel)
                for line, func, nm in unread_params(tree):
                    if (rel, func, nm) in ALLOWED:
                        continue
                    bad.append(f"{rel}:{line}: {func}() accepts '{nm}' and never reads it")
                consts[rel] = module_constants(tree)
                read_anywhere |= names_read(tree)
    n_consts = 0
    for rel, named in consts.items():
        for nm, line in sorted(named.items(), key=lambda kv: kv[1]):
            n_consts += 1
            if nm in read_anywhere or (rel, "<module>", nm) in ALLOWED:
                continue
            bad.append(f"{rel}:{line}: {nm} is defined and read nowhere in the study")
    for b in bad:
        print(b)
    print(f"{checked} files scanned for parameters accepted and never read, "
          f"and {n_consts} named constants for values defined and never used")
    if bad:
        print("gate fails: give the parameter its job, drop it, or list it in ALLOWED with a reason")
        return 1
    print("every parameter is read where it is accepted and every named constant is used "
          "somewhere: gate passes")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
