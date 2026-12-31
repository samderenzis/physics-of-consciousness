"""Shared helpers for every toy: numpy, headless plotting and figure saving.

Every toy imports this module, so a toy runs the same way on its own
(``python toys/01_orch_or/01_tau_calculator.py``) and through ``run_toys.py``.

Flags understood by every toy when run directly:
  --quick   smaller grids / fewer steps (seconds instead of tens of seconds)
  --show    open plot windows as well as saving the PNG files
"""
import os
import sys

# One thread for the linear algebra. Many threads fighting over small tables make some
# toys ten times slower. It has to be set before numpy is loaded.
for _name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_name, "1")

import numpy as np  # noqa: E402
import matplotlib  # noqa: E402

SHOW = ("--show" in sys.argv) or os.environ.get("TOYS_SHOW") == "1"
if not SHOW:
    matplotlib.use("Agg")  # headless: write files, never open windows
import matplotlib.pyplot as plt  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG_DIR = os.environ.get("TOYS_FIG_DIR", os.path.join(ROOT, "figures"))

# physical constants (CODATA 2018, SI)
HBAR = 1.054571817e-34      # J s
H = 6.62607015e-34          # J s
G = 6.67430e-11             # m^3 kg^-1 s^-2
C = 2.99792458e8            # m / s
KB = 1.380649e-23           # J / K
QE = 1.602176634e-19        # C
EPS0 = 8.8541878128e-12     # F / m
U = 1.66053906660e-27       # kg (atomic mass unit)
ME = 9.1093837015e-31       # kg
MP = 1.67262192369e-27      # kg


# One documented base seed for every random generator in the repository.
# Each toy asks for rng(offset) with its own fixed offset, so toys stay
# independent; the generator is seeded with SEED + offset. SEED defaults to 0
# (the value every printed number in the README was produced with) and can be
# changed with the TOYS_SEED environment variable or run_toys.py --seed.
SEED = int(os.environ.get("TOYS_SEED", "0"))


def rng(offset=0):
    """Reproducible generator seeded with SEED + offset (see SEED above)."""
    return np.random.default_rng(SEED + offset)


def left_over(value, floor=1e-12):
    """How to print what an exact cancellation leaves. Under the floor it is the machine's own
    rounding, which differs from one processor to the next, so it is named and given no figure."""
    return "rounding only" if abs(value) < floor else f"{value:.1e}"


def first_least(values, slack=1e-9):
    """Index of the smallest value. Among values that differ only by rounding the first listed wins,
    so a tie falls the same way on every machine."""
    values = np.asarray(values)
    return int(np.flatnonzero(values <= values.min() + slack)[0])


def toy_status(toy_file):
    """The status label from the toy's docstring line "Status: [Label] ...", or ''."""
    import ast
    import re
    doc = ast.get_docstring(ast.parse(open(toy_file, encoding="utf-8").read())) or ""
    m = re.search(r"^Status: \[([^\]]+)\]", doc, re.M)
    return m.group(1) if m else ""


def toy_title(toy_file):
    """The toy's one-line description, without its "Level N - " prefix."""
    import ast
    import re
    doc = ast.get_docstring(ast.parse(open(toy_file, encoding="utf-8").read())) or ""
    first = doc.strip().splitlines()[0] if doc.strip() else ""
    first = re.sub(r"^Level \d+\s*-\s*", "", first).rstrip(".")
    return first[:1].upper() + first[1:]


def savefig(fig, toy_file, suffix=""):
    """Save ``fig`` to figures/<section>/<toy><suffix>.png and close it.

    The figure title starts with the toy's status label, e.g. "[Proposed here] ...",
    taken from the "Status:" line of the toy's docstring.
    """
    section = os.path.basename(os.path.dirname(os.path.abspath(toy_file)))
    name = os.path.splitext(os.path.basename(toy_file))[0] + suffix + ".png"
    out_dir = os.path.join(FIG_DIR, section)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, name)
    label = toy_status(toy_file)
    if label:
        current = fig._suptitle.get_text() if fig._suptitle is not None else ""
        if not current.startswith("["):
            short = toy_title(toy_file)
            fig.suptitle(f"[{label}] {current or short}", fontsize=10, x=0.01, ha="left")
            while fig._suptitle.get_window_extent().x1 > fig.bbox.x1 and fig._suptitle.get_fontsize() > 6:
                fig._suptitle.set_fontsize(fig._suptitle.get_fontsize() - 0.5)     # a long title is made to fit
    fig.tight_layout()
    fig.savefig(path, dpi=110)
    # the same picture without its unused see-through layer, packed tighter: about an eighth smaller
    from PIL import Image
    with Image.open(path) as picture:
        flat = picture.convert("RGB")
    flat.save(path, optimize=True)
    print(f"  figure -> {os.path.relpath(path, ROOT)}")
    if SHOW:
        plt.show()
    plt.close(fig)
    return path


def quick_flag():
    """True when the toy was started with --quick."""
    return "--quick" in sys.argv
