"""One thread for the linear algebra, set before any test loads numpy. See toys/_common.py.

The toys draw into .pytest_figures/ during tests, so figures/ stays as the full run left it. That too has to
be set before any test file loads a toy, whichever file runs first.
"""
import os

for _name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_name, "1")
os.environ.setdefault("TOYS_FIG_DIR", os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".pytest_figures"))
