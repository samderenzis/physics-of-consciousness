#!/usr/bin/env python3
"""Single runner for every toy in this repository.

Usage
-----
  python run_toys.py --list                    # list every toy by section and level
  python run_toys.py all                       # run everything (headless)
  python run_toys.py 01                        # every toy in section 01
  python run_toys.py orch_or                   # same, by section name
  python run_toys.py 01/03                     # one toy: section 01, level 3
  python run_toys.py 14_nde_tunnel/02          # one toy, full section name
  python run_toys.py all --quick               # fast smoke test of the whole set
  python run_toys.py 02 --show                 # also open plot windows
  python run_toys.py all --json results.json   # per-toy results as JSON ('-' for stdout)
  python run_toys.py all --seed 7              # change the base seed of every RNG

Every toy exposes ``main(quick=False)``. Plots are always written to
figures/<section>/<toy>.png; ``--show`` additionally opens windows.
The exit code is 0 when every selected toy passed and 1 otherwise.
Every random generator is seeded from one base seed (toys/_common.py,
default 0); -v prints it.
"""
import argparse
import contextlib
import glob
import json
import importlib.util
import io
import os
import sys
import time
import traceback

ROOT = os.path.dirname(os.path.abspath(__file__))
TOY_DIR = os.path.join(ROOT, "toys")


def discover():
    toys = []
    for path in sorted(glob.glob(os.path.join(TOY_DIR, "[0-9][0-9]_*", "[0-9][0-9]_*.py"))):
        section = os.path.basename(os.path.dirname(path))
        name = os.path.splitext(os.path.basename(path))[0]
        toys.append({"section": section, "level": name[:2], "name": name, "path": path,
                     "id": f"{section}/{name}"})
    return toys


def summary_line(path):
    with open(path, encoding="utf-8") as fh:
        src = fh.read()
    start = src.find('"""')
    if start < 0:
        return ""
    return src[start + 3:].split("\n", 1)[0].strip()


def select(toys, selectors):
    if not selectors or "all" in selectors:
        return toys
    chosen = []
    for sel in selectors:
        sel = sel.strip("/")
        if "/" in sel:
            sec, lvl = sel.split("/", 1)
            hits = [t for t in toys if (t["section"] == sec or t["section"][:2] == sec
                    or t["section"][3:] == sec) and (t["level"] == lvl[:2] or t["name"] == lvl)]
        else:
            hits = [t for t in toys if t["section"] == sel or t["section"][:2] == sel
                    or t["section"][3:] == sel]
        if not hits:
            raise SystemExit(f"No toy or section matches '{sel}'. Try --list.")
        chosen += [t for t in hits if t not in chosen]
    return chosen


def run_one(toy, quick, verbose):
    spec = importlib.util.spec_from_file_location(f"toy_{toy['section']}_{toy['name']}", toy["path"])
    module = importlib.util.module_from_spec(spec)
    buf = io.StringIO()
    t0 = time.time()
    try:
        ctx = contextlib.nullcontext() if verbose else contextlib.redirect_stdout(buf)
        with ctx:
            spec.loader.exec_module(module)
            module.main(quick=quick)
        return True, time.time() - t0, buf.getvalue()
    except Exception:  # noqa: BLE001 - report every failure, keep going
        return False, time.time() - t0, buf.getvalue() + traceback.format_exc()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("selectors", nargs="*", help="'all', a section (01 or orch_or), or a toy (01/03)")
    ap.add_argument("--list", action="store_true", help="list toys and exit")
    ap.add_argument("--quick", action="store_true", help="smaller, faster runs")
    ap.add_argument("--show", action="store_true", help="open plot windows too")
    ap.add_argument("--verbose", "-v", action="store_true", help="print each toy's output live")
    ap.add_argument("--fail-fast", action="store_true", help="stop at the first failure")
    ap.add_argument("--fig-dir", help="where PNGs go (default: figures/)")
    ap.add_argument("--seed", type=int, help="base seed for every RNG (default 0, or $TOYS_SEED)")
    ap.add_argument("--json", metavar="PATH", help="write per-toy results as JSON to PATH ('-' = stdout)")
    args = ap.parse_args()

    if args.show:
        os.environ["TOYS_SHOW"] = "1"
    if args.fig_dir:
        os.environ["TOYS_FIG_DIR"] = os.path.abspath(args.fig_dir)
    if args.seed is not None:
        os.environ["TOYS_SEED"] = str(args.seed)
    seed = int(os.environ.get("TOYS_SEED", "0"))
    sys.path.insert(0, TOY_DIR)

    toys = discover()
    if args.list:
        current = None
        for t in toys:
            if t["section"] != current:
                current = t["section"]
                print(f"\n{current}")
            print(f"  {t['level']}  {t['name']:<34} {summary_line(t['path'])}")
        print(f"\n{len(toys)} toys in {len({t['section'] for t in toys})} sections")
        return 0

    chosen = select(toys, args.selectors or ["all"])
    log = sys.stderr if args.json == "-" else sys.stdout   # keep stdout clean for JSON
    if args.verbose:
        print(f"base seed: {seed} (each toy uses seed + its own offset)", file=log)
    failures = 0
    results = []
    total = time.time()
    for t in chosen:
        ok, dt, out = run_one(t, args.quick, args.verbose)
        status = "ok  " if ok else "FAIL"
        print(f"[{status}] {t['id']:<52} {dt:6.2f}s", file=log)
        results.append({"id": t["id"], "section": t["section"], "level": t["level"], "passed": ok,
                        "seconds": round(dt, 3), "error": None if ok else out.rstrip().splitlines()[-1:]})
        if not ok:
            failures += 1
            print("\n".join("        " + line for line in out.rstrip().splitlines()[-25:]), file=log)
            if args.fail_fast:
                break
    elapsed = time.time() - total
    print(f"\n{len(results) - failures}/{len(results)} toys passed in {elapsed:.1f}s", file=log)
    if args.json:
        report = {"seed": seed, "quick": args.quick, "passed": len(results) - failures, "failed": failures,
                  "seconds": round(elapsed, 2), "toys": results}
        text = json.dumps(report, indent=2)
        if args.json == "-":
            print(text)
        else:
            with open(args.json, "w", encoding="utf-8") as fh:
                fh.write(text + "\n")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
