"""Build the blind rater packet for section 17.

Writes, under data/section17_rater_packet/:
  sheet_rater_a.csv, sheet_rater_b.csv  the 81 structure-trait cells, blank,
                                        each in its own shuffled order
  renders/                              the three render figures of toys
                                        17.2 to 17.4 (no scores on them)

The packet text (README.md) and the preregistration draft are written by
hand and kept beside the sheets. The study's own scores (toy 17.1, figure
17.1, section 17's table) are deliberately left out.

Filled sheets go back to data/section17_rescoring_rater_a.csv and _b.csv
(tools/kappa.py matches rows by structure and trait, so order and the
extra item column do not matter):

    python tools/make_rater_packet.py --collect A_FILLED.csv B_FILLED.csv

Seeds are fixed so the packet is reproducible.
"""
import csv
import os
import random
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACKET = os.path.join(ROOT, "data", "section17_rater_packet")
SEEDS = {"a": 17001, "b": 17002}
RENDERS = ["02_render_speed_and_hovering.png", "03_render_wormhole.png", "04_render_rings_cortex_glock.png"]


def cells():
    with open(os.path.join(ROOT, "data", "section17_rescoring_rater_a.csv"), newline="", encoding="utf-8") as f:
        return [(r["structure"], r["trait"]) for r in csv.DictReader(f)]


def build():
    cs = cells()
    assert len(cs) == 81 and len(set(cs)) == 81, "expected 81 distinct cells"
    os.makedirs(os.path.join(PACKET, "renders"), exist_ok=True)
    for r, seed in SEEDS.items():
        order = cs[:]
        random.Random(seed).shuffle(order)
        with open(os.path.join(PACKET, f"sheet_rater_{r}.csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["item", "structure", "trait", "score"])
            for i, (s, t) in enumerate(order, 1):
                w.writerow([i, s, t, ""])
    figdir = os.path.join(ROOT, "figures", "17_tunnel_physics_comparison")
    for name in RENDERS:
        src = os.path.join(figdir, name)
        if os.path.exists(src):
            shutil.copyfile(src, os.path.join(PACKET, "renders", name))
        else:
            print(f"missing {src}; run python run_toys.py 17 first")
    a = [l.split(",", 1)[1] for l in open(os.path.join(PACKET, "sheet_rater_a.csv"), encoding="utf-8")][1:]
    b = [l.split(",", 1)[1] for l in open(os.path.join(PACKET, "sheet_rater_b.csv"), encoding="utf-8")][1:]
    same = sum(x == y for x, y in zip(a, b))
    print(f"wrote 2 sheets of {len(cs)} cells; rows in the same position in both: {same}")


def collect(path_a, path_b):
    for r, p in (("a", path_a), ("b", path_b)):
        with open(p, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        keys = {(x["structure"], x["trait"]) for x in rows}
        assert keys == set(cells()), f"{p} does not hold exactly the 81 cells"
        bad = [x for x in rows if x["score"].strip() not in ("0", "1", "2", "")]
        assert not bad, f"{p} has scores other than 0, 1, 2: {bad[:3]}"
        rows.sort(key=lambda x: cells().index((x["structure"], x["trait"])))
        with open(os.path.join(ROOT, "data", f"section17_rescoring_rater_{r}.csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["structure", "trait", "score"])
            for x in rows:
                w.writerow([x["structure"], x["trait"], x["score"].strip()])
    print("copied both sheets into data/; now run python tools/kappa.py")


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "--collect":
        collect(sys.argv[2], sys.argv[3])
    else:
        build()
