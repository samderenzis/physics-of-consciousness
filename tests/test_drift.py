"""The page comparison allows a processor's rounding and nothing more, and ties fall one way."""
import importlib.util
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(rel):
    spec = importlib.util.spec_from_file_location(os.path.basename(rel)[:-3], os.path.join(ROOT, rel))
    module = importlib.util.module_from_spec(spec)
    sys.path.insert(0, os.path.join(ROOT, "toys"))
    spec.loader.exec_module(module)
    return module


def test_only_the_last_printed_digit_may_move():
    same = load("tools/check_drift.py").only_rounding
    assert same("kurtosis -0.290 to +0.308", "kurtosis -0.289 to +0.309")
    assert same("a push of 2.6e-14 (rounding)", "a push of 3.7e-14 (rounding)")
    assert same("it grows as 1.23e+05", "it grows as 1.24e+05")
    assert not same("kurtosis -0.290", "kurtosis -0.288")
    assert not same("3 hands 49 % of 9", "3 hands 50 % of 9")       # whole numbers may not move
    assert not same("won 0.51", "lost 0.51")
    assert not same("a gap of 0.25", "a gap of 0.25 and more")


def test_a_changed_date_is_no_drift_and_a_new_line_is():
    compare = load("tools/check_drift.py").compare
    one = "**Working draft v1.0.0, built 2026-01-01.** Not peer reviewed\nsize 0.12"
    assert compare(one, one.replace("2026-01-01", "2026-01-02")) == ([], 0)
    assert compare(one, one.replace("0.12", "0.13")) == ([], 1)
    assert compare(one, one + "\nanother line")[0]


def test_a_tie_goes_to_the_first_listed():
    common = load("toys/_common.py")
    assert common.first_least([3.0, 1.0 + 1e-15, 1.0, 2.0]) == 1
    assert common.first_least([3.0, 1.1, 1.0]) == 2
    assert common.left_over(4.4e-15) == "rounding only"
    assert common.left_over(-3e-5) == "-3.0e-05"
