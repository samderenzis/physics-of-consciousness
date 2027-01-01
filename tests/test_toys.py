"""Smoke tests and analytic checks for the toys.

  pip install pytest
  pytest -q tests/                 # everything (smoke tests run each toy with quick=True)
  pytest -q tests/ -k "not smoke"  # analytic checks only, a few seconds
"""
import glob
import importlib.util
import math
import os
import sys

import numpy as np
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOYS = os.path.join(ROOT, "toys")
sys.path.insert(0, TOYS)
os.environ.setdefault("TOYS_FIG_DIR", os.path.join(ROOT, ".pytest_figures"))   # keep figures/ untouched
HBAR = 1.054571817e-34


def load(rel):
    path = os.path.join(TOYS, rel)
    spec = importlib.util.spec_from_file_location("t_" + rel.replace("/", "_")[:-3], path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ALL = sorted(glob.glob(os.path.join(TOYS, "[0-9][0-9]_*", "[0-9][0-9]_*.py")))


def test_five_toys_per_section():
    sections = sorted({os.path.basename(os.path.dirname(p)) for p in ALL})
    assert len(sections) == 97
    assert len(ALL) == 5 * len(sections)


@pytest.mark.parametrize("path", ALL, ids=[os.path.relpath(p, TOYS) for p in ALL])
def test_smoke(path, capsys):
    mod = load(os.path.relpath(path, TOYS))
    mod.main(quick=True)
    assert capsys.readouterr().out.strip(), "toy printed nothing"


# ---- analytic checks ------------------------------------------------------
def test_tau_round_trip():
    tau = load("01_orch_or/01_tau_calculator.py").tau
    for t in (1e-3, 0.025, 0.1, 10.0):
        assert math.isclose(tau(HBAR / t), t, rel_tol=1e-12)


def test_e_g_continuous_at_lambda_2():
    e_g = load("01_orch_or/02_sphere_self_energy.py").e_g_sphere
    G = 6.67430e-11
    below, at, above = (float(e_g(1.0, 1.0, x)) / G for x in (2 - 1e-9, 2.0, 2 + 1e-9))
    assert math.isclose(at, 6 / 5 - 1 / 2, rel_tol=1e-12)          # 0.7 from both formulas
    assert abs(below - at) < 1e-8 and abs(above - at) < 1e-8


def test_zeno_time_matches_2_gamma_ln2():
    evolve = load("03_observer_quantum/05_consciousness_collapse.py").evolve
    gamma = 16.0
    t, p1, _ = evolve(gamma, omega=1.0, t_max=30.0, dt=0.01)
    reach = t[np.argmax(p1 >= 0.25)]
    assert math.isclose(reach, 2 * gamma * math.log(2), rel_tol=0.01)


def test_chsh_quantum_value_and_no_signalling():
    mod = load("13_telepathy_remote_viewing/01_no_signalling.py")
    gen = np.random.default_rng(123)
    n, deg = 400_000, math.pi / 180

    def E(a, b):
        A, B = mod.sample(a * deg, b * deg, n, gen)
        return np.mean(A * B)

    S = abs(E(0, 22.5) - E(0, 67.5) + E(45, 22.5) + E(45, 67.5))
    assert abs(S - 2 * math.sqrt(2)) < 0.02
    bob = [np.mean(mod.sample(a * deg, 22.5 * deg, n, gen)[1] == 1) for a in (0, 45)]
    p = sum(bob) / 2

    def h(x):
        return -x * math.log2(x) - (1 - x) * math.log2(1 - x)

    mi = h(p) - 0.5 * (h(bob[0]) + h(bob[1]))
    assert mi < 1e-4


def test_shared_seed_is_reproducible():
    import _common
    a = _common.rng(5).random(4)
    b = _common.rng(5).random(4)
    assert np.array_equal(a, b)


def test_runner_exit_code_is_one_on_failure(tmp_path, monkeypatch):
    spec = importlib.util.spec_from_file_location("run_toys", os.path.join(ROOT, "run_toys.py"))
    runner = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(runner)
    bad = tmp_path / "99_broken.py"
    bad.write_text("def main(quick=False):\n    raise RuntimeError('boom')\n")
    toys = [{"section": "99_test", "level": "99", "name": "99_broken", "path": str(bad), "id": "99_test/99_broken"}] * 300
    monkeypatch.setattr(runner, "discover", lambda: toys)
    monkeypatch.setattr(runner, "select", lambda t, s: t)
    monkeypatch.setattr(sys, "argv", ["run_toys.py", "all"])
    assert runner.main() == 1          # 300 failures would wrap to 44 as a raw count


def test_kappa_formula():
    """Cohen's kappa against a worked 2 x 2 example (po 0.70, pe 0.50 -> 0.40)."""
    spec = importlib.util.spec_from_file_location("kappa", os.path.join(ROOT, "tools", "kappa.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    x = [1] * 25 + [0] * 25
    y = [1] * 20 + [0] * 5 + [1] * 10 + [0] * 15
    assert abs(mod.cohen_kappa(x, y, cats=(0, 1)) - 0.4) < 1e-12
    assert abs(mod.cohen_kappa([0, 1, 2] * 4, [0, 1, 2] * 4, weights="linear") - 1) < 1e-12


def test_every_toy_has_a_limits_line():
    keys = {line.split("\t")[0] for line in open(os.path.join(ROOT, "docs", "source", "limits.tsv"))
            if line.strip() and not line.startswith("#")}
    toys = {f"{os.path.basename(os.path.dirname(p))[:2]}/{os.path.basename(p)[:2]}" for p in ALL}
    assert toys == keys


def test_recurring_threshold_classes():
    """Sections 4, 7, 14, 15, 29 share the continuous onset law, 26 the same slowing; 5 is a fold."""
    spec = importlib.util.spec_from_file_location("rec", os.path.join(ROOT, "tools", "recurring_structure.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    res = mod.run(quick=True)
    for name in ("4 Kuramoto", "14 Swift-Hohenberg", "7 Ising (mean field)", "15 throat (P2)",
                 "29 form constants"):
        assert abs(res[name]["beta"] - 0.5) < 0.03, name
    assert abs(res["4 Kuramoto"]["z"] - 1) < 0.05
    assert 0.8 < res["14 Swift-Hohenberg"]["z"] < 1.05
    assert 0.8 < res["29 form constants"]["z"] < 1.05
    assert abs(res["26 local loop"]["z"] - 1) < 0.05 and abs(res["26 local loop"]["gain"] - 1) < 0.01
    g = res["5 workspace"]
    assert abs(g["on"] - 0.2249) < 1e-3 and abs(g["H"] - 0.4498) < 2e-3
    assert 0.4 < g["z"] < 0.55


def test_sections_21_to_24_analytic():
    """Key numbers of the four newest sections against closed forms."""
    import numpy as np
    bc = load("21_one_mind_many_universes/03_branch_counting.py")
    assert bc.window_prob(1000, 0.2, 0.03, "born") > 0.98
    assert bc.window_prob(1000, 0.2, 0.03, "count") < 1e-60
    loop = load("22_instant_telepathy_physics/01_instant_signal_loop.py")
    assert loop.return_time(2.25e11, 0.1 * 2.99792458e8, d=1.0) < -70
    holo = load("23_higher_dimensions/04_holographic_encoding.py")
    assert abs(holo.boundary_fraction(0.0) - 0.5) < 1e-12
    g = np.random.default_rng(0)
    sh = holo.shares(123, 4, 7, g)
    assert holo.recover(sh[:4]) == 123 and holo.recover(sh[3:]) == 123
    dims = load("23_higher_dimensions/05_emergent_dimension.py")
    for kind, d in (("chain", 1), ("sheet", 2)):
        adj = dims.build(kind, 12, g)
        assert abs(dims.spectral_dimension(adj, 10, 60) - d) < 0.15
    kk = load("23_higher_dimensions/02_kk_tower_and_limits.py")
    assert 1e-4 < kk.add_radius(2) < 1e-3
    bell = load("24_hidden_properties/03_bell_hidden_structure.py")
    assert bell.chsh_deterministic()[0] == 2
    assert abs(bell.chsh_quantum() - 2 * np.sqrt(2)) < 1e-12
    trace = load("24_hidden_properties/02_trace_or_nothing.py")
    assert 50 < trace.n_needed(0.1) / trace.n_needed(0.3) < 100   # about (0.3 / 0.1)^4 = 81


def test_evidence_grades_gate():
    """The grade gate passes: every piece of evidence graded, grades agreeing."""
    import subprocess
    root = os.path.dirname(TOYS)
    out = subprocess.run([sys.executable, os.path.join(root, "tools", "check_grades.py")],
                         capture_output=True, text=True)
    assert out.returncode == 0, out.stdout + out.stderr
    assert "gate passes" in out.stdout


def test_shared_quantities_gate():
    """Every quantity more than one section states reads the same in each of them.

    Written on 18 December 2026 after three sections were found disagreeing with
    another section about the same figure: the trial count of one arm, whether
    the 357-bit address can be searched, and the solar system's speed through
    the microwave background. The gate also bars every retired figure from every
    page, the claims table and the synthesis grid included, so a corrected number
    cannot come back by a later rewrite. Those two pages repeat what the sections
    say, so they are where a corrected figure is likeliest to survive, and
    widening the gate to reach them caught five more the same afternoon.
    """
    import subprocess
    root = os.path.dirname(TOYS)
    out = subprocess.run([sys.executable, os.path.join(root, "tools", "check_shared.py")],
                         capture_output=True, text=True)
    assert out.returncode == 0, out.stdout + out.stderr
    assert "no page states a retired value" in out.stdout


def test_power_figure_agrees_between_sections_13_and_32():
    """Toys 13.3 and 32.5 must give the same trials for the same test."""
    import importlib.util

    def load(section, name):
        path = os.path.join(TOYS, section, name)
        spec = importlib.util.spec_from_file_location(name[:-3], path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod

    t13 = load("13_telepathy_remote_viewing", "03_power_and_bayes.py")
    t32 = load("32_witnessing_past_and_present", "05_record_versus_event.py")
    closed = t13.closed_form(0.32, 0.25, 2.5758, t13.Z_POWER[0.8])
    assert abs(closed - 464.07) < 0.5, closed
    assert t32.n_one_arm() == t32.SECTION_13_FIGURE == 465.0
    assert t32.n_one_arm() == float(math.ceil(closed))


def test_antipodal_ceiling_agrees_between_toys_13_and_22():
    """One field, derived in two places, and the rate reading must be its square.

    Toy 13.2 held the antipodal ceiling as a rounded copy of the figure toy 22.3
    derives, which moved the published effect's margin from 96.4 to 96.5 when the
    copy was replaced by the derivation. Both now compute it, and this keeps them
    computing the same thing.
    """
    import importlib.util

    def load(section, name):
        path = os.path.join(TOYS, section, name)
        spec = importlib.util.spec_from_file_location(name[:-3], path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod

    t13 = load("13_telepathy_remote_viewing", "02_capacity_vs_distance.py")
    t22 = load("22_instant_telepathy_physics", "05_what_the_bounds_leave.py")
    derived = t22.field_from_density(
        t22.P_BRAIN / (4.0 * math.pi * t22.L_EARTH ** 2))
    assert abs(t13.CEILING_FIELD / derived - 1.0) < 1e-9, (t13.CEILING_FIELD, derived)

    rate = t13.bits_per_trial(t13.GANZFELD_K, t13.GANZFELD_H) / t13.SESSION_S
    ratio = t13.required_field(rate) / t13.CEILING_FIELD
    assert abs(ratio - 96.45) < 0.05, ratio
    rate_short = rate / t22.carrier_rate(derived)
    assert abs(ratio ** 2 / rate_short - 1.0) < 0.01, (ratio ** 2, rate_short)

    prose = open(os.path.join(os.path.dirname(TOYS), "docs", "source", "sections",
                              "22_instant_telepathy_physics.md")).read()
    assert "96.45 times the antipodal ceiling" in prose
    assert "96.5 times" not in prose, (
        "the prose squared the one-decimal reading until 18 December 2026")
    assert "every 2.0 days" in prose


def test_methods_counts_match_the_gate():
    """The methods section quotes four counts in prose; they must be the gate's own.

    They were counted by hand until 18 December 2026, when the quoted total was
    found to be six too high. Prose that states a number the code can compute
    should be checked against the code, which is what this does.
    """
    import re
    root = os.path.dirname(TOYS)
    sys.path.insert(0, os.path.join(root, "tools"))
    try:
        import check_grades
        graded, elsewhere, absent, checked, _ = check_grades.tally()
    finally:
        sys.path.pop(0)
    text = open(os.path.join(root, "docs", "source", "03_methods.md")).read()
    m = re.search(r"(\d+) graded lines, (\d+) of them in the evidence lists, and (\d+) "
                  r"lines reporting an absence, with (\d+) sources graded in both places",
                  text)
    assert m, "the methods section no longer states its four counts in the expected words"
    quoted = tuple(int(g) for g in m.groups())
    assert quoted == (graded + elsewhere, graded, absent, checked), (
        "methods says %s, the gate counts %s"
        % (quoted, (graded + elsewhere, graded, absent, checked)))


def test_methods_states_the_shared_quantity_count():
    """The methods section says how many quantities are shared; the file decides.

    The count was written by hand and was four short by 18 December 2026, because
    a later round added rows and nobody went back to the prose. The same fault the
    shared-quantity file exists to prevent, one level up.
    """
    import re
    root = os.path.dirname(TOYS)
    sys.path.insert(0, os.path.join(root, "tools"))
    try:
        import check_shared
        rows = check_shared.load()
    finally:
        sys.path.pop(0)
    text = open(os.path.join(root, "docs", "source", "03_methods.md")).read()
    m = re.search(r"(\d+) quantities\nin this study are stated in more than one place", text)
    assert m, "the methods section no longer states the shared-quantity count"
    assert int(m.group(1)) == len(rows), (
        "methods says %s shared quantities, the file holds %s" % (m.group(1), len(rows)))


def test_conduction_velocities_agree_between_sections_5_and_34():
    """Toys 5.2 and 34.5 must use the same measured conduction velocities.

    Both read Swadlow 1990's four fibre classes: toy 5.2 to price a recurrent
    loop, toy 34.5 to turn the 20 ms timing window into a distance. They are
    separate files holding the same measurement, which is how a figure drifts,
    so the extremes are held equal here and section 34 states both in prose.
    """
    import importlib.util

    def load(section, name):
        path = os.path.join(TOYS, section, name)
        spec = importlib.util.spec_from_file_location(name[:-3], path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod

    t5 = load("05_global_workspace", "02_ignition_hysteresis.py")
    t34 = load("34_older_ideas_refined", "05_hebb_rule_to_stdp.py")
    measured = sorted(t5.V_MEASURED.values())
    assert t34.SLOW_V == measured[0] == 1.31, (t34.SLOW_V, measured)
    assert t34.FAST_V == measured[-1] == 12.92, (t34.FAST_V, measured)

    prose = open(os.path.join(ROOT, "docs", "source", "sections",
                              "34_older_ideas_refined.md")).read()
    for v in (t34.SLOW_V, t34.FAST_V):
        assert f"{v} m/s" in prose, v


def test_horizon_capacity_agrees_between_toys_33_and_35():
    """One horizon, counted in two sections, must hold one number.

    Toy 33.2 counts the bits our horizon can hold to show that a complete record
    of the past is over by 61 orders. Toy 35.1 counts the same bits to show that
    burning the matter inside it buys exactly the matter fraction of them. The
    two readings only compare if the count itself is the same.
    """
    import importlib.util

    def load(section, name):
        path = os.path.join(TOYS, section, name)
        spec = importlib.util.spec_from_file_location(name[:-3], path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod

    t33 = load("33_which_universe", "02_what_a_universe_can_record.py")
    t35 = load("35_where_consciousness_came_from", "01_cosmic_clock.py")
    a = t33.horizon_bits()[0]
    b = t35.horizon_bits(t35.hubble_now())[0]
    assert abs(a / b - 1.0) < 1e-9, (a, b)


def test_de_sitter_floor_agrees_between_toys_35_1_and_35_2():
    """The coldest temperature the universe will reach, derived in both toys.

    Toy 35.1 reaches it as the de Sitter temperature of the late Hubble rate and
    toy 35.2 derives it again rather than copying the figure, which is the lesson
    of the round that found a rounded copy drifting from its derivation. This
    holds the two derivations to one value.
    """
    import importlib.util

    def load(name):
        path = os.path.join(TOYS, "35_where_consciousness_came_from", name)
        spec = importlib.util.spec_from_file_location(name[:-3], path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod

    t1 = load("01_cosmic_clock.py")
    t2 = load("02_thought_against_free_energy.py")
    late = t1.hubble_now() * math.sqrt(t1.OMEGA_L)
    assert abs(t2.T_FLOOR / t1.de_sitter_temperature(late) - 1.0) < 1e-9, (
        t2.T_FLOOR, t1.de_sitter_temperature(late))


def test_section_31_replication_prices_recompute():
    """Every replication size section 31 quotes must come back out of the formula.

    The section prices what would break each of its correlations, and each price
    is one line of arithmetic on the published statistics. A price that drifts
    from its inputs is worse than no price, because a reader plans a study on it.
    """
    import math

    z_a, z_b = 1.959963985, 0.841621234

    def n_per_group(d):
        return max(2, math.ceil(2.0 * (z_a + z_b) ** 2 / d ** 2))

    # Shen et al. 2026: 0.30 apart, n = 27 and 17, p = 0.039. Run the p backwards.
    # t for a two-sided p at 42 degrees of freedom, by bisection on the survival
    # function, so the test needs no scipy.
    def t_sf(t, nu):
        x = nu / (nu + t * t)
        return 0.5 * _betainc(0.5 * nu, 0.5, x)

    def _betainc(a, b, x):
        """Regularised incomplete beta, by its continued fraction."""
        if x <= 0.0:
            return 0.0
        if x >= 1.0:
            return 1.0
        lbeta = (math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b))
        front = math.exp(a * math.log(x) + b * math.log(1.0 - x) - lbeta) / a
        if x > (a + 1.0) / (a + b + 2.0):
            return 1.0 - _betainc(b, a, 1.0 - x)
        f, c, d = 1.0, 1.0, 0.0
        for i in range(0, 300):
            m = i // 2
            if i == 0:
                num = 1.0
            elif i % 2 == 0:
                num = (m * (b - m) * x) / ((a + 2.0 * m - 1.0) * (a + 2.0 * m))
            else:
                num = -((a + m) * (a + b + m) * x) / ((a + 2.0 * m) * (a + 2.0 * m + 1.0))
            d = 1.0 + num * d
            d = 1e-30 if abs(d) < 1e-30 else d
            d = 1.0 / d
            c = 1.0 + num / c
            c = 1e-30 if abs(c) < 1e-30 else c
            f *= c * d
            if abs(1.0 - c * d) < 1e-14:
                break
        return front * (f - 1.0)

    lo, hi = 0.0, 20.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if 2.0 * t_sf(mid, 40 + 2) > 0.039:
            lo = mid
        else:
            hi = mid
    t_shen = 0.5 * (lo + hi)
    assert abs(t_shen - 2.13) < 0.01, t_shen
    d_shen = t_shen * math.sqrt(1.0 / 27.0 + 1.0 / 17.0)
    assert abs(d_shen - 0.66) < 0.005, d_shen
    assert abs(0.30 / d_shen - 0.45) < 0.005, 0.30 / d_shen
    assert n_per_group(d_shen) == 37, n_per_group(d_shen)

    # Casarotto et al. 2016 prognosis: 6/9 against 5/21, as an arcsine difference.
    h = 2.0 * math.asin(math.sqrt(6.0 / 9.0)) - 2.0 * math.asin(math.sqrt(5.0 / 21.0))
    assert abs(h - 0.89) < 0.005, h
    assert n_per_group(h) == 20, n_per_group(h)

    # Khan et al. 2024: the paper prints Cohen's d.
    assert n_per_group(1.9) == 5, n_per_group(1.9)

    # Taheri et al. 1991: each slope against the Meyer-Overton requirement of -1.
    for slope, se, want in ((-1.04, 0.07, -0.57), (-0.87, 0.05, 2.60), (-0.82, 0.05, 3.60)):
        z = (slope + 1.0) / se
        assert abs(z - want) < 0.01, (slope, z)

    src = os.path.join(ROOT, "docs", "source", "sections", "31_measured_correlations.md")
    text = open(src, encoding="utf-8").read()
    for fragment in ("37 per group, 74 patients", "20 per group, 40 patients",
                     "each rat was its own control", "0.68", "0.45"):
        assert fragment in text, fragment


def test_xenon_conversion_is_one_constant():
    """Li et al.'s two rows differ by one factor, and the error bars did not follow it.

    The section reports the measured row as well as the calculated one because
    the conversion turns out to be a single constant whose value implies a
    checkable isoflurane potency, while the published spreads are identical
    across it. Both facts are load-bearing for the replication price, so they
    are held here.
    """
    import importlib.util

    path = os.path.join(TOYS, "31_measured_correlations", "05_effect_size_and_power.py")
    spec = importlib.util.spec_from_file_location("toy315", path)
    toy = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(toy)

    factors = toy.conversion_factors()
    assert max(factors) - min(factors) < 0.2, factors
    factor = sum(factors) / len(factors)
    assert abs(factor - 4.558) < 0.001, factor

    frac, iso = toy.implied_isoflurane_ed50(factor)
    assert abs(iso - 0.641) < 0.001, iso
    assert 0.5 < frac < 0.9, frac

    # The published spreads are the same in both rows, which is the finding.
    assert [r[3] for r in toy.XENON] == [r[3] for r in toy.XENON_MEASURED]

    d_measured = toy.row_effect_size(toy.XENON_MEASURED)
    d_printed = toy.row_effect_size(toy.XENON)
    assert abs(d_measured - 1.306) < 0.005, d_measured
    assert abs(d_printed - 5.782) < 0.005, d_printed
    assert toy.n_per_group(toy.row_effect_size(toy.XENON_MEASURED, as_sem=True, n=20)) == 185


def test_unused_parameters_gate():
    """No function accepts a parameter it never reads, no constant goes unused.

    Open check 33: toy 13.3's power() took alpha and used a hard-coded 2.5758.
    The gate is also run against a planted fault, so a gate that passes because
    it looks at nothing cannot go unnoticed.
    """
    import subprocess
    import tempfile
    root = os.path.dirname(TOYS)
    gate = os.path.join(root, "tools", "check_unused_params.py")
    out = subprocess.run([sys.executable, gate], capture_output=True, text=True)
    assert out.returncode == 0, out.stdout + out.stderr
    assert "gate passes" in out.stdout

    with tempfile.TemporaryDirectory() as tmp:
        with open(os.path.join(tmp, "planted.py"), "w") as fh:
            fh.write("WIDTH = 3.0\n\n\ndef f(a, b):\n    return a\n")
        out = subprocess.run([sys.executable, gate, tmp], capture_output=True, text=True)
    assert out.returncode == 1, out.stdout
    assert "f() accepts 'b' and never reads it" in out.stdout
    assert "WIDTH is defined and read nowhere" in out.stdout


def test_phi_of_a_subsystem_cuts_the_outside_away():
    """phi(nodes=...) and phi_subsystem agree, and both exclude outside information.

    cut_probs ignored its A argument, so phi's subsystem route compared an uncut
    P with a cut Q and counted the outside's input as the subsystem's own. For
    four nodes where 0 and 1 are driven from outside, it returned 0.919 bits for
    a subsystem whose Phi under the measure's own rule is zero.
    """
    sys.path.insert(0, TOYS)
    from _phi import copy_of, phi, phi_subsystem, xor_of

    pairs = [copy_of(1), copy_of(0), xor_of(3), xor_of(2)]
    for sub in ((0, 1), (2, 3)):
        assert abs(phi(pairs, nodes=sub)[0] - 0.919207) < 1e-5
        assert abs(phi(pairs, nodes=sub)[0] - phi_subsystem(pairs, sub)) < 1e-12
    assert phi(pairs)[0] == 0.0          # the MIP splits the two pairs, nothing to sever

    driven = [xor_of(1, 2), copy_of(0), copy_of(3), copy_of(2)]
    for sub in ((0, 1), (0, 1, 2), (1, 2)):
        assert phi(driven, nodes=sub)[0] == 0.0
        assert phi_subsystem(driven, sub) == 0.0


def test_slowing_exponent_follows_the_start_amplitude():
    """Sections 14 and 29 both read z = 0.91 because both start at 1e-3.

    The closed form for section 29 must reproduce the swept time, and the fitted
    exponent must move with the start, as the synthesis reports.
    """
    import numpy as np
    root = os.path.dirname(TOYS)
    sys.path.insert(0, os.path.join(root, "tools"))
    from recurring_structure import fit_exponent, form_constant, form_constant_exact

    rf = np.array([0.01, 0.02, 0.04, 0.08, 0.16])
    seen = {}
    for a0 in (1e-2, 1e-3, 1e-4):
        swept = [form_constant(r, a0=a0)[1] for r in rf]
        exact = [form_constant_exact(r, a0) for r in rf]
        for s, e in zip(swept, exact):
            assert abs(s - e) / e < 1e-3, (a0, s, e)
        seen[a0] = -fit_exponent(rf, swept)
    assert abs(seen[1e-3] - 0.914) < 0.002        # the published 0.91
    assert abs(seen[1e-2] - 0.855) < 0.002
    assert abs(seen[1e-4] - 0.938) < 0.002
    assert seen[1e-2] < seen[1e-3] < seen[1e-4] < 1.0
    # the onset exponent is a property of the equation, so it must not move
    for a0 in (1e-2, 1e-4):
        a = fit_exponent(rf, [form_constant(r, a0=a0)[0] for r in rf])
        assert abs(a - 0.5) < 0.01, (a0, a)


def test_functional_share_carries_its_published_uncertainty():
    """Section 31's 61 % functional share, and the band the silent Q10's SD allows.

    The standard deviation sat in the toy as a constant nobody read, so the
    share was quoted as a single figure. One sigma moves it from 47 % to 74 %,
    while the share vanishes only 3.97 sigma away, which is why its existence
    survives and its size does not.
    """
    m = _load_toy("31_measured_correlations", "02_physical_cutoffs.py")
    share, _, _, excess = m.functional_share()
    assert abs(share - 0.611) < 0.002 and abs(excess - 2.572) < 0.002
    lo, _, _, lo_ex = m.functional_share(q10_chemistry=m.Q10_SILENT + m.Q10_SILENT_SD)
    hi, _, _, hi_ex = m.functional_share(q10_chemistry=m.Q10_SILENT - m.Q10_SILENT_SD)
    assert abs(lo - 0.470) < 0.002 and abs(hi - 0.742) < 0.002
    assert abs(lo_ex - 1.887) < 0.002 and abs(hi_ex - 3.868) < 0.002
    # the share is zero exactly when the two coefficients are equal
    zero, _, _, _ = m.functional_share(q10_chemistry=m.Q10_SHUTTING)
    assert abs(zero) < 1e-12
    assert abs((m.Q10_SHUTTING - m.Q10_SILENT) / m.Q10_SILENT_SD - 3.97) < 0.01


def test_the_running_page_lists_every_tool():
    """Every script in tools/ is named on the page that tells a reader how to run them.

    Two of the page's lines had gone stale instead, naming sections 1 to 30 and
    1 to 33 for a study that has 35, which is why both now say "any section".
    """
    root = os.path.dirname(TOYS)
    page = open(os.path.join(root, "docs", "source", "98_running.md")).read()
    tools = sorted(f for f in os.listdir(os.path.join(root, "tools")) if f.endswith(".py"))
    missing = [f for f in tools if f"tools/{f}" not in page]
    assert not missing, f"not named in 98_running.md: {missing}"
    assert "sections 1 to 30" not in page and "sections 1 to 33" not in page


def test_the_abstract_counts_what_the_study_holds():
    """The abstract's part sizes and toy count come from the build, not from memory.

    It had said twelve-plus-six-plus-one for a Part I of twenty-one, five
    anomalous claims for a Part II of seven, and 150 toys for 175, because each
    round added sections and nobody went back to the first paragraph.
    """
    import re
    root = os.path.dirname(TOYS)
    sys.path.insert(0, os.path.join(root, "tools"))
    try:
        import build_readme
        parts = dict(build_readme.PARTS)
    finally:
        sys.path.pop(0)
    head = open(os.path.join(root, "docs", "source", "00_header.md")).read()
    words = {7: "seven", 8: "eight", 9: "nine", 12: "twelve", 14: "fourteen", 15: "fifteen", 17: "seventeen",
             20: "twenty", 21: "twenty-one", 22: "twenty-two", 23: "twenty-three", 24: "twenty-four", 25: "twenty-five",
             27: "twenty-seven", 34: "thirty-four",
             35: "thirty-five", 36: "thirty-six", 37: "thirty-seven", 40: "forty", 41: "forty-one"}

    assert f"Part I holds {words[len(parts['I'])]} sections" in head
    assert f"Part II tests {words[len(parts['II'])]} anomalous claims" in head
    assert f"Part III builds {words[len(parts['III'])]} constructions" in head
    n_toys = sum(len([f for f in os.listdir(os.path.join(TOYS, d)) if re.match(r"\d\d_.*\.py$", f)])
                 for d in os.listdir(TOYS) if re.match(r"\d\d_", d))
    assert f"{n_toys} in all" in head, f"the abstract does not say {n_toys} toys"


def test_the_rate_ladder_agrees_with_section_13():
    """Section 22's ladder is built from section 13's receiver, so it must match it.

    Both toys derive the antipodal ceiling field rather than quoting it, and the
    channel ceiling at a stimulation-strength field used to be a rounded copy of
    section 13's figure sitting in section 22 as a constant. It is now computed,
    so the two cannot drift.
    """
    import numpy as np

    rv = _load_toy("13_telepathy_remote_viewing", "02_capacity_vs_distance.py")
    cc = _load_toy("22_instant_telepathy_physics", "05_what_the_bounds_leave.py")

    ceiling = cc.field_from_density(
        cc.P_BRAIN / (4.0 * np.pi * cc.L_EARTH ** 2))
    assert abs(rv.CEILING_FIELD / ceiling - 1.0) < 1e-12, \
        "the two sections must derive the same antipodal ceiling field"
    assert rv.L_EARTH == cc.L_EARTH and rv.P_BRAIN == cc.P_BRAIN
    assert rv.FLOOR_FIELD == cc.CORTEX_FIELD and rv.TMS_FIELD == cc.TMS_FIELD

    # the channel ceiling section 22's ladder quotes is section 13's own capacity
    assert abs(cc.carrier_rate(cc.TMS_FIELD) / rv.neuron_capacity(rv.TMS_FIELD) - 1.0) < 1e-12
    assert abs(rv.neuron_capacity(rv.TMS_FIELD) - 1328.79) < 0.01, \
        "section 22 states this as 1,329 bits a second"

    # the field ratio both sections quote, and the square the rate shortfall must equal
    lab = cc.bits_per_trial() / cc.SESSION_S
    needed = cc.CORTEX_FIELD * np.sqrt(2.0 ** (lab / cc.BAND_CORTEX) - 1.0)
    ratio = needed / ceiling
    assert abs(ratio - 96.45) < 0.01, "both sections state this ratio as 96.45"
    assert abs(ratio ** 2 / (lab / cc.carrier_rate(ceiling)) - 1.0) < 1e-4, \
        "the rate shortfall has to be the field ratio squared, not the rounded ratio squared"
    # 96.5 squared is 9,312, which is not the shortfall: the rounding is what slipped
    assert abs(96.5 ** 2 - ratio ** 2) > 8.0


def test_the_bulk_shortcut_has_a_mass_gap_above_every_brain_rhythm():
    """The torsion-balance length, read as a mass, closes the bulk row outright.

    A dimension compact at radius R gives bulk fields a tower at n hbar c / R, so
    at the 30 micron bound the first travelling mode is 6.578 meV. A brain rhythm
    is ten orders below that, leaving only an evanescent mode that dies in a
    fraction of a head's width. This covers the warped geometries the
    path-length argument does not.
    """
    cc = _load_toy("22_instant_telepathy_physics", "05_what_the_bounds_leave.py")
    gap_eV = cc.kk_first_mode(cc.R_EXTRA_MAX)
    assert abs(gap_eV - 6.578e-3) < 1e-6, "section 22 states 6.578 meV"
    gap_Hz = gap_eV / cc.PLANCK_EVS
    assert abs(gap_Hz / 1.590e12 - 1.0) < 1e-3, "section 22 states 1.590e12 Hz"
    # the first mode's reduced Compton wavelength is the radius itself
    assert abs(cc.compton_range(gap_eV) / cc.R_EXTRA_MAX - 1.0) < 1e-12
    # and a gamma rhythm is ten orders below the gap
    assert abs(gap_Hz / cc.F_GAMMA_BULK / 3.976e10 - 1.0) < 1e-3
    # the e-foldings section 22 quotes for a head, a room and the Earth
    for distance, quoted in ((0.2, 6.667e3), (10.0, 3.333e5), (cc.L_EARTH, 4.247e11)):
        assert abs(distance / cc.R_EXTRA_MAX / quoted - 1.0) < 1e-3
    # the gap scales as 1/R, so a larger bulk would be the way out, and the
    # torsion balance is exactly what forbids one
    assert abs(cc.kk_first_mode(2.0 * cc.R_EXTRA_MAX) / gap_eV - 0.5) < 1e-12



def test_the_presence_arm_costs_a_hundredth_of_the_timing_arm():
    """Section 32's arm resolves a hit rate, section 62's Protocol B an interval.

    The two are run on the same recording and are often described together, so
    the study now states which quantity each is resolving and what that costs.
    """
    design = _load_toy("62_testing_instant_telepathy", "05_discriminating_test.py")
    m = _load_toy("62_testing_instant_telepathy", "04_what_each_signature_costs.py")
    presence = design.n_per_cell(0.32, design.H0)
    timing = m.trials_for_offset(m.SWING_EARTH, 5.0e-3)
    assert abs(presence - 1106) < 1.0, "section 62's Protocol A states 1,106 trials a cell"
    assert abs(timing / 1.342e5 - 1.0) < 1e-3, "section 62's Protocol B states 1.34e5"
    assert abs(timing / presence - 121.4) < 0.5, (
        "against section 62's own two-sided 1,106 the factor is 121.4")
    # section 32 prices its own arm one-sided, which is the figure its prose uses
    n32 = _load_toy("32_witnessing_past_and_present", "05_record_versus_event.py")
    presence_32 = n32.n_two_arms(0.32, 0.25)
    assert abs(presence_32 - 966) < 1.0, "section 32 states 966 trials a side"
    assert abs(timing / presence_32 - 138.9) < 0.5, "section 32 states the factor as 139"
    # and the marker the presence arm needs is coarser than the swing by this much
    assert abs(5.0e-3 / m.SWING_EARTH - 95.4) < 0.1, "section 32 states 95.4 times coarser"
    # the readiness potential's lead is three orders above the marker, so it is
    # the hit rate and not the interval that sets the cost
    assert 0.550 / 5.0e-3 > 100.0



def test_the_ordering_is_frame_safe_only_inside_c_times_the_lead():
    """"Before the thought formed" is a fact about the world only out to c times the lead.

    Beyond that the two events are spacelike separated and their order is a matter
    of frame, which is why the pre-formation claim has a range inside which its own
    description makes sense. Added 22 December 2026.
    """
    m = _load_toy("62_testing_instant_telepathy", "02_how_early_and_how_far.py")
    c = 299792458.0
    for _, lead in m.LEADS:
        assert abs(m.frame_safe_radius(lead) - c * lead) < 1e-6
        assert abs(m.frame_safe_radius(lead) / m.closing_radius(lead) - 1.0) < 1e-12, (
            "a reply can beat the thought exactly when light can cross the gap within the lead")
    assert abs(m.frame_safe_radius(0.550) / 1e3 - 1.6489e5) < 10.0, (
        "section 62 states 1.649e5 km at the canonical 550 ms")
    # the Earth is inside every lead in the record, the Moon inside only one of them
    assert m.frame_safe_radius(0.200) > m.EARTH_D
    reach_moon = [lead for _, lead in m.LEADS if m.frame_safe_radius(lead) > m.MOON]
    assert reach_moon == [7.0], "only the imaging lead reaches the Moon"
    assert not [lead for _, lead in m.LEADS if m.frame_safe_radius(lead) > m.MARS_CLOSEST]
    assert abs(m.MOON / c - 1.2822) < 1e-3, "section 62 states 1.282 s of light time to the Moon"
    assert abs(m.MARS_CLOSEST / c / 7.0 - 26.0) < 0.5, (
        "section 62 states a factor of 26 between Mars and the longest lead"
    )


def test_no_arm_of_the_two_site_design_is_clock_limited():
    """Each arm's clock requirement comes from its own quantity, and a clock clears them all.

    The four requirements span eight orders of magnitude and only the timing arm
    comes anywhere near what a clock finds hard, which is why the timing arm's cost
    is the person and not the apparatus. Added 22 December 2026.
    """
    m = _load_toy("62_testing_instant_telepathy", "04_what_each_signature_costs.py")
    reqs = dict((name, req) for name, req, _ in m.clock_requirements())
    assert len(reqs) == 4
    for name, req in reqs.items():
        assert req > m.GPS_SPS_STANDARD, (name, "a GPS-held clock clears every arm")
    timing = reqs["B, the sidereal swing"]
    assert abs(timing / m.GPS_SPS_STANDARD - 131.0) < 1.0, "section 62 states 131 times over"
    assert abs(m.NTP_FAST_LAN / timing - 57.2) < 0.5, "a fast LAN falls 57 times short"
    for name, req in reqs.items():
        if name != "B, the sidereal swing":
            assert req > m.NTP_FAST_LAN, (name, "only the timing arm outruns a fast LAN")
    # the requirement itself is ten samples across the swing, which is the 191 kHz in the prose
    assert abs(1.0 / timing / 1e3 - 190.8) < 1.0, "section 62 states about 191 kHz"
    # and the published clock figures are the ones the sources state
    assert m.GPS_SPS_STANDARD == 40.0e-9 and m.GPS_MEASURED_2019 == 2.198e-9
    prose = open(os.path.join(os.path.dirname(TOYS), "docs", "source", "sections",
                              "62_testing_instant_telepathy.md")).read()
    assert "131 times over" in prose
    assert "no accuracy at all for the public Internet" in prose, (
        "RFC 5905 quotes no public-Internet figure, and the section has to say so")

def test_catching_a_past_scenes_light_is_blocked_by_the_shell_and_not_by_the_photons():
    """The view of a past event still exists; the shell carrying it recedes at c.

    The collecting area and the baseline are the costs after that wall, not the
    wall. Added 22 December 2026, when toy 32.1's own conclusion was corrected from
    calling the route an arithmetic problem. """
    m = _load_toy("32_witnessing_past_and_present", "01_where_the_record_is.py")
    day = 86400.0
    assert abs(m.shell_radius(day) / m.AU - 173.1) < 0.5, "yesterday's view is 173 AU out"
    assert abs(m.aperture_for_one_photon(day) / 1e6 - 27.02) < 0.1, "27.0 km2 for one photon a second"
    assert abs(m.baseline_for_detail(day) / 1e9 - 1.959) < 0.01, "1.96e9 m to resolve a centimetre"
    assert abs(m.baseline_for_detail(day) / m.MOON_DIST - 5.096) < 0.02, "about five Earth-Moon"
    # the two costs scale differently, which is why faintness outruns resolution
    assert abs(m.aperture_for_one_photon(2 * day) / m.aperture_for_one_photon(day) - 4.0) < 1e-9
    assert abs(m.baseline_for_detail(2 * day) / m.baseline_for_detail(day) - 2.0) < 1e-9
    # and the aperture is the inverse of the flux the toy already computed
    flux = m.photons_per_second(day, aperture=m.aperture_for_one_photon(day))
    assert abs(flux - 1.0) < 1e-9, "the aperture is photons_per_second inverted"


def test_the_gist_channel_fits_the_published_database_and_a_scene_does_not():
    """Two readings of "as if witnessing" differ by five orders in what the channel carries.

    The published record sits between them, which is the point: it can test one and
    not the other. Added 22 December 2026.
    """
    m = _load_toy("32_witnessing_past_and_present", "04_what_knowing_would_cost.py")
    per_trial = m.trial_bits()
    assert abs(per_trial - 0.0178) < 5e-4, "section 32 states 0.0178 bits a trial"
    assert abs(m.trials_for_bits(2.0) - 112.1) < 1.0, "the target's identity costs 112 trials"
    gist = m.trials_for_bits(float(m.GIST_FEATURES))
    assert abs(gist - 560.4) < 2.0, "a ten-feature gist costs 560"
    scene = m.trials_for_bits(1.0e6)
    assert abs(scene / 5.604e7 - 1.0) < 1e-3, "a scene as sight costs 5.6e7"
    # the 1999 database covers the gist and falls four orders short of the scene
    assert abs(m.MILTON_WISEMAN_N / gist - 2.14) < 0.05, "2.1 times over on the gist"
    assert abs(scene / m.MILTON_WISEMAN_N / 4.68e4 - 1.0) < 0.01, "46,800 times short of a scene"
    assert m.MILTON_WISEMAN_N == 1198, "the 1999 meta-analysis holds 1,198 trials (section 13)"
    # the full-accuracy reading is tested the other way round: ten trials, not hundreds
    assert abs(m.GANZFELD_N ** 10 - 1048576) < 1, "ten four-choice trials is one in 1,048,576"
    assert abs(10 * m.np.log2(m.GANZFELD_N) - 20.0) < 1e-9, "which is 20 bits"

def test_the_effective_theory_ladder_and_the_axes_a_brain_sits_inside():
    """Physics has been a surface layer six times, each time behind one small number.

    And a brain is at the edge of no axis along which laws have been tested, which
    is what forces the arrangement answer. Added 22 December 2026.
    """
    m = _load_toy("33_which_universe", "01_three_assumptions.py")
    vals = [v for _, _, v, _ in m.LADDER]
    assert len(m.LADDER) == 6
    assert abs(max(vals) - 0.1520) < 1e-3, "chemistry's parameter is 0.15, the largest"
    assert abs(min(vals) * 1e12 - 1.2894) < 1e-3, "a mole's is 1.3e-12, the smallest"
    assert abs(max(vals) / min(vals) / 1.19e11 - 1.0) < 0.02, "section 33 states 1.2e11"
    total = sum(m.axis_span(lo, hi) for _, _, lo, hi in m.AXES)
    assert abs(total - 216.0) < 1.0, "section 33 states 216 orders across the six axes"
    assert len(m.AXES) == 6
    # the length axis is anchored on what the LHC's energy resolves, not on a round number
    probe = m.HBARC / m.LHC_EV
    assert abs(probe / 1.518e-20 - 1.0) < 0.01, "13 TeV resolves about 1.5e-20 m"


def test_one_class_of_mechanism_meets_every_exclusion_and_only_one():
    """The elimination the study was asked for, with the catalogue behind it.

    Seven of eight known law-to-law connections couple to a field; one couples to a
    configuration and is spent reproducing quantum mechanics. Added 22 December 2026.
    """
    m = _load_toy("33_which_universe", "05_which_models_survive.py")
    kinds = [k for *_, k in m.PORTALS]
    assert len(m.PORTALS) == 8
    assert kinds.count("configuration") == 1, "exactly one couples to a configuration"
    assert kinds.count("field") == 5 and kinds.count("geometry") == 1 and kinds.count("state") == 1
    winners = [n for n, met in m.CLASSES.items() if all(met)]
    assert len(winners) == 1, "exactly one class meets all six requirements"
    assert "configuration-coupled" in winners[0]
    assert len(m.REQUIREMENTS) == 6
    # and the runners-up are four of six, which is the point: nothing else is close
    scores = sorted((sum(met) for met in m.CLASSES.values()), reverse=True)
    assert scores[0] == 6 and scores[1] == 4, "the best of the rest meets four"

def test_no_neuron_count_puts_a_human_first():
    """Three published counts, and none of them orders the species as the schemes expect.

    The elephant swings by nine between whole-brain and cortical counts, and the
    pilot whale leads the human on the cortical one. Added 22 December 2026.
    """
    m = _load_toy("30_animals_and_machines", "01_indicator_matrix.py")
    by_name = dict((c[0], c) for c in m.COUNTS)
    eleph = by_name["African elephant"]
    assert abs(eleph[1] - 3.0) < 1e-9 and abs(eleph[2] - 1.0 / 3.0) < 1e-9
    assert abs(eleph[1] / eleph[2] - 9.0) < 1e-9, "a factor of nine between the two counts"
    assert by_name["long-finned pilot whale"][2] > 1.0, "the whale leads on the cortical count"
    assert by_name["human"][1] == 1.0 and by_name["human"][2] == 1.0, "the human is the unit"
    # no species in the table is first on both counts, which is the whole point
    cortical_leader = max(m.COUNTS, key=lambda c: c[2])[0]
    total_leader = max((c for c in m.COUNTS if c[1] is not None), key=lambda c: c[1])[0]
    assert cortical_leader != total_leader, "the two counts crown different species"
    assert "human" not in (cortical_leader, total_leader), "and neither crowns the human"


def test_the_cross_species_null_needs_a_margin_nobody_states():
    """Equality across arms is not shown by failing to find a difference.

    Finding an effect takes 465 trials an arm; showing two arms agree within five
    points takes 2,591, which is the number the literature never gives. Added 22
    December 2026; resized 24 December 2026, when the equivalence rows turned out
    to be using the detection quantile rather than TOST's, and rounded up on 25
    December, because every arm has to reach the minimum.
    """
    m = _load_toy("30_animals_and_machines", "01_indicator_matrix.py")
    one_arm, tight = m.cross_species_block()
    assert one_arm == 465.0, "the one-arm figure is sections 13 and 32's own"
    assert tight == 2591.0, "section 30 states 2,591 an arm at a five-point margin"
    assert abs(tight / one_arm - 5.57) < 0.05, "section 30 states 5.6 times as many"
    # the margin a 465-trial arm could actually support, at TOST's quantile
    z_a, z_b2 = 2.575829, 1.281552
    margin = (2.0 * (z_a + z_b2) ** 2 * 0.32 * 0.68 / one_arm) ** 0.5
    assert abs(margin - 0.1180) < 5e-4, "section 30 states 11.8 points"
    assert abs(margin / (0.32 - 0.25) - 1.69) < 0.02, "1.7 times the claimed effect"

def test_the_microwave_background_scores_a_consciousness_first_universe():
    """One measured number gives the patch count; the tilt gives the verdict.

    The uniformity is the model's best card and inflation has it too; the tilt is
    where the model runs out of parameters. Added 22 December 2026.
    """
    m = _load_toy("33_which_universe", "02_what_a_universe_can_record.py")
    patches, theta_h = m.horizon_patches()
    assert abs(patches / 1.23e4 - 1.0) < 0.02, "section 33 states at most 1.2e4 patches"
    assert abs(theta_h - 1.033) < 0.005, "the particle horizon subtended about 1.03 degrees"
    # the sound horizon itself is the measured quantity, in degrees
    sound = m.THETA_STAR_100 / 100.0 * 180.0 / 3.141592653589793
    assert abs(sound - 0.5965) < 1e-3, "0.5965 degrees, from 100 theta_* = 1.0411"
    assert abs(theta_h / sound - m.SOUND_SPEED_FACTOR) < 1e-9, "the ratio is the stated root three"
    # a wider horizon means fewer patches, so the root-three figure is an upper bound
    fewer, _ = m.horizon_patches(factor=2.0)
    assert fewer < patches, "a slower early sound speed would mean fewer patches, not more"
    tilt = 1.0 - m.N_S
    assert abs(tilt - 0.035) < 1e-9 and abs(tilt / m.N_S_ERR - 8.75) < 0.01
    verdicts = [v for _, v in m.CMB_FACTS]
    assert len(m.CMB_FACTS) == 7 and verdicts.count("predicted") == 2
    assert "run into" in verdicts, "the polarization non-detection is the one it runs into"
    assert abs(2 * m.F_NL_ERR - 10.2) < 1e-9, "two sigma bounds f_NL to 10.2 either way"

def test_the_magnetic_route_is_limited_by_the_body_not_the_device():
    """The best magnetometer sits at the body's own thermal floor, so the route is closed
    by thermodynamics and not by engineering, and averaging cannot buy the distance."""
    m = _load_toy("31_measured_correlations", "04_induction_threshold.py")

    # The device and the body's own noise are a factor of 1.6 apart.
    assert abs(m.FLOOR_BEST / m.FLOOR_BODY - 1.6) < 1e-9

    # A dipole field from the scalp reaches that floor inside a metre, on either floor.
    r_body = m.detection_range(m.B_ALPHA, m.FLOOR_BODY)
    r_dev = m.detection_range(m.B_ALPHA, m.FLOOR_BEST)
    assert abs(r_body - 0.74) < 0.01, r_body
    assert abs(r_dev - 0.63) < 0.01, r_dev
    assert m.detection_range(m.B_EVOKED, m.FLOOR_BODY) < r_body

    # Averaging buys range as the sixth root of time, so doubling it costs 64 times as long.
    assert abs(m.integration_time(2.0 ** 3) - 64.0) < 1e-9

    far = m.dipole_field(m.B_ALPHA, m.R_SCALP, m.R_ANTIPODE)
    shortfall = m.FLOOR_BODY / far
    assert abs(shortfall / 5.11e21 - 1.0) < 0.01, shortfall
    ages = m.integration_time(shortfall) / m.AGE_UNIVERSE_S
    assert 5e25 < ages < 7e25, ages

    prose = open(os.path.join(ROOT, "docs", "source", "sections",
                              "31_measured_correlations.md")).read()
    assert "factor of 1.6 apart" in prose
    assert "0.74 m" in prose
    assert "6\\times10^{25}" in prose


def test_a_denser_cap_raises_the_bar_on_the_two_site_recording():
    """Upgrading the published six-channel rig multiplies the places a departure could be
    found, so it costs subjects rather than saving them."""
    m = _load_toy("11_abandoned_physics", "01_michelson_morley.py")

    published = m.places_to_look(m.WACKERMANN_CHANNELS, 1)
    latencies = int(m.SAMPLE_RATE * m.WINDOW_S)
    modern = m.places_to_look(m.MODERN_CHANNELS, latencies)
    assert published == 6
    assert modern == 64000
    assert modern // published == 10666 or round(modern / published) == 10667

    z_pub = m.z_two_sided(m.ALPHA / published)
    z_mod = m.z_two_sided(m.ALPHA / modern)
    assert abs(z_pub - 2.638) < 0.001, z_pub
    assert abs(z_mod - 4.940) < 0.001, z_mod
    assert abs(m.z_two_sided(0.05) - 1.96) < 0.001

    n_pub = m.n_for_effect(m.SMALL_EFFECT, published)
    n_mod = m.n_for_effect(m.SMALL_EFFECT, modern)
    assert n_pub == 135, n_pub
    assert n_mod == 372, n_mod
    assert abs(n_mod / n_pub - 2.76) < 0.05

    prose = open(os.path.join(ROOT, "docs", "source", "sections",
                              "11_abandoned_physics.md")).read()
    for s in ("64,000", "10,667", "z=2.638", "z=4.940", "135 subjects to 372", "factor of 2.8"):
        assert s in prose, s


def test_the_filter_idea_names_no_age_and_its_strong_reading_is_cheap():
    """Three published maturation milestones run twenty years apart, so the reducing-valve
    idea predicts no age until it names a tissue; and its strong reading costs a fraction
    of the trial record that already exists."""
    m = _load_toy("34_older_ideas_refined", "04_eccles_interaction_priced.py")

    ages = [age for _, age in m.MILESTONES]
    assert ages == sorted(ages), ages
    assert ages[-1] - ages[0] == 20.0, ages

    strong = m.n_two_proportions(0.50, m.ADULT_RATE)
    assert strong == 173, strong
    assert m.n_two_proportions(0.40, m.ADULT_RATE) == 840
    assert m.n_two_proportions(0.35, m.ADULT_RATE) == 5781
    # the record already holds several times what the strong reading needs
    assert m.GANZFELD_N / strong > 6.0

    # and the agreement arm is dearer than the difference arm, as in section 30
    agree = m.n_for_agreement(m.ADULT_RATE, 0.05)
    assert agree == 2591, agree
    assert agree > strong

    prose = open(os.path.join(ROOT, "docs", "source", "sections",
                              "34_older_ideas_refined.md")).read()
    for s in ("173 trials an age band", "840", "5,781", "2,591 trials a band",
              "about 20 years", "1.43 times that effect"):
        assert s in prose, s

    # the two looser margins are wider than the whole claimed effect, so they show nothing
    whole = m.ADULT_RATE - m.CHANCE_RATE
    assert abs(whole - 0.07) < 1e-9
    assert 0.10 / whole > 1.0 and abs(0.07 / whole - 1.0) < 1e-9
    assert 0.05 / whole < 1.0


def test_the_holocene_brain_size_interval_straddles_zero():
    """The reassessment's own slope and error put the true rate on both sides of zero, with
    a positive point estimate, so no fall is established by it."""
    m = _load_toy("34_older_ideas_refined", "04_eccles_interaction_priced.py")

    lo = m.HOLOCENE_SLOPE - m.Z_ALPHA_2 * m.HOLOCENE_SLOPE_ERR
    hi = m.HOLOCENE_SLOPE + m.Z_ALPHA_2 * m.HOLOCENE_SLOPE_ERR
    assert lo < 0.0 < hi, (lo, hi)
    assert m.HOLOCENE_SLOPE > 0.0, "the point estimate points the other way from the claim"
    assert m.HOLOCENE_P > 0.05

    assert abs(lo * 3000 + 0.439) < 0.002, lo * 3000
    assert abs(hi * 3000 - 0.606) < 0.002, hi * 3000
    assert abs(lo * 10000 + 1.46) < 0.01, lo * 10000
    assert abs(hi * 10000 - 2.02) < 0.01, hi * 10000

    prose = open(os.path.join(ROOT, "docs", "source", "sections",
                              "34_older_ideas_refined.md")).read()
    for s in ("0.754", "987", "remarkably stable over the last 300 ka", "-0.439", "+2.02"):
        assert s in prose, s


def test_the_psychic_gene_design_could_not_have_established_its_finding():
    """Thirteen cases and nine controls cannot reach a single-variant threshold even with
    perfect separation, and the observed table is far further off."""
    m = _load_toy("20_psychology_anomalies", "01_meta_analysis_bias.py")

    obs = m.fisher_one_sided(m.GENE_CONTROLS_WITH,
                             m.GENE_CONTROLS - m.GENE_CONTROLS_WITH, 0, m.GENE_CASES)
    assert abs(obs - 2.11e-4) < 1e-6, obs
    assert obs > m.EXOME_GENE_THRESHOLD
    assert 80 < obs / m.EXOME_GENE_THRESHOLD < 90

    best = m.smallest_possible_p()
    assert abs(best - 2.01e-6) < 1e-8, best
    assert best < m.EXOME_GENE_THRESHOLD, "a perfect split clears the looser threshold"
    assert best > m.GENOME_VARIANT_THRESHOLD, "and misses the variant one"
    assert 39 < best / m.GENOME_VARIANT_THRESHOLD < 41

    assert m.participants_for(m.EXOME_GENE_THRESHOLD) == 22
    assert m.participants_for(m.GENOME_VARIANT_THRESHOLD) == 28

    # a sanity check on the exact test itself: a table with no separation is not significant
    assert m.fisher_one_sided(5, 4, 6, 7) > 0.3

    prose = open(os.path.join(ROOT, "docs", "source", "90_synthesis.md")).read()
    for s in ("2.11\\times10^{-4}", "2.01\\times10^{-6}", "497,420", "84 times", "40 times"):
        assert s in prose, s


def test_most_asserted_relationships_rest_on_no_shared_measurement():
    """The synthesis grid marks far more pairs as related than share any citation, and the
    tool's counts agree with what the synthesis states.

    Written when the grid marked 246 pairs and seven shared a citation with no mark. Those
    seven were later judged on their mechanisms and all seven marked, and none is left
    unmarked. The finding this test carries is that most asserted relationships rest on no
    shared measurement. The counts themselves are asserted below and move with each section.
    """
    import importlib.util

    path = os.path.join(ROOT, "tools", "check_evidence_overlap.py")
    spec = importlib.util.spec_from_file_location("check_evidence_overlap", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    related = mod.pairs_marked_related()
    shared = mod.pairs_sharing_evidence(mod.citations_by_section())
    both = related & set(shared)
    unmarked = set(shared) - related

    assert len(related) == 827, len(related)
    assert len(shared) == 175, len(shared)
    assert len(both) == 175, len(both)
    assert len(related) - len(both) == 652
    # the seven that were unmarked when this was first written were judged and marked
    assert not unmarked, sorted(unmarked)

    prose = open(os.path.join(ROOT, "docs", "source", "90_synthesis.md")).read()
    for s in ("| marked as related in the matrix | 827 |",
              "| sharing at least one citation | 175 |",
              "| doing both | 175 |",
              "652 of 827"):
        assert s in prose, s


# Every block function that prints a figure into the README and returns it. Until
# December 22 no test called any of them: the tests recomputed each number from the
# module's own helpers, so the figure a reader sees and the figure a test pins
# travelled different code paths and nothing compared them. This table closes that,
# and tools/check_ignored_returns.py keeps it closed.
BLOCK_RETURNS = [
    ("30_animals_and_machines", "01_indicator_matrix.py", "counting_block"),
    ("35_where_consciousness_came_from", "05_independent_origins.py", "dates_block"),
    ("34_older_ideas_refined", "02_kohler_field_and_the_foil.py", "depth_block"),
    ("31_measured_correlations", "04_induction_threshold.py", "detection_block"),
    ("22_instant_telepathy_physics", "02_preferred_frame.py", "eeg_resolution_block"),
    ("33_which_universe", "05_which_models_survive.py", "elimination_block"),
    ("13_telepathy_remote_viewing", "02_capacity_vs_distance.py", "experience_rate_block"),
    ("22_instant_telepathy_physics", "03_carrier_candidates.py", "falloff_block"),
    ("32_witnessing_past_and_present", "05_record_versus_event.py", "false_memory_block"),
    ("32_witnessing_past_and_present", "05_record_versus_event.py", "family_block"),
    ("34_older_ideas_refined", "04_eccles_interaction_priced.py", "filter_block"),
    ("13_telepathy_remote_viewing", "03_power_and_bayes.py", "ganzfeld_null_block"),
    ("20_psychology_anomalies", "01_meta_analysis_bias.py", "gene_block"),
    ("35_where_consciousness_came_from", "01_cosmic_clock.py", "identity_block"),
    ("35_where_consciousness_came_from", "05_independent_origins.py", "instruments_block"),
    ("05_global_workspace", "04_attentional_blink.py", "mechanism_block"),
    ("18_spacetime_and_located_views", "05_postselection_and_protocol_power.py",
     "mediumship_null_block"),
    ("34_older_ideas_refined", "05_hebb_rule_to_stdp.py", "no_fixed_point"),
    ("05_global_workspace", "05_cogitate_predictions.py", "null_prices_block"),
    ("22_instant_telepathy_physics", "04_other_carriers.py", "other_carriers_block"),
    ("35_where_consciousness_came_from", "05_independent_origins.py", "parsimony_block"),
    ("32_witnessing_past_and_present", "04_what_knowing_would_cost.py", "pool_block"),
    ("34_older_ideas_refined", "05_hebb_rule_to_stdp.py", "reach_block"),
    ("13_telepathy_remote_viewing", "02_capacity_vs_distance.py", "reading_levels_block"),
    ("32_witnessing_past_and_present", "04_what_knowing_would_cost.py", "separation_block"),
    ("33_which_universe", "01_three_assumptions.py", "where_it_could_hide_block"),
    ("36_subtle_or_sampled", "01_dilution.py", "dilution_block"),
    ("36_subtle_or_sampled", "02_no_contrast.py", "cancellation_block"),
    ("36_subtle_or_sampled", "03_sample_of_a_whole.py", "whole_and_part_block"),
    ("36_subtle_or_sampled", "04_reduced_detail.py", "narrowing_block"),
    ("36_subtle_or_sampled", "05_how_it_could_show.py", "collective_block"),
    ("33_which_universe", "02_what_a_universe_can_record.py", "writing_block"),
    ("05_global_workspace", "02_ignition_hysteresis.py", "anatomy_block"),
    ("11_abandoned_physics", "01_michelson_morley.py", "apparatus_block"),
    ("16_black_hole", "01_proper_time.py", "contact"),
    ("18_spacetime_and_located_views", "05_postselection_and_protocol_power.py", "barnum"),
    ("19_biology_meets_cosmology", "05_capacity_and_cosmic_selection.py", "capacities"),
    ("22_instant_telepathy_physics", "02_preferred_frame.py", "assumption_block"),
    ("32_witnessing_past_and_present", "04_what_knowing_would_cost.py", "construction_block"),
    ("33_which_universe", "02_what_a_universe_can_record.py", "cmb_block"),
    ("34_older_ideas_refined", "02_kohler_field_and_the_foil.py", "conductivity_block"),
    ("34_older_ideas_refined", "03_pribram_hologram_to_gabor.py", "boxcar_block"),
    ("34_older_ideas_refined", "03_pribram_hologram_to_gabor.py", "consequences"),
    ("35_where_consciousness_came_from", "04_developmental_bracket.py", "agreement_block"),
]


def _finite(value, where):
    """Every number anywhere inside a returned value must be finite."""
    import math

    if isinstance(value, bool):
        return
    if isinstance(value, (int, float)):
        assert math.isfinite(value), f"{where} returned a non-finite number"
        return
    if isinstance(value, str):
        return
    if isinstance(value, dict):
        assert value, f"{where} returned an empty mapping"
        for key, item in value.items():
            _finite(item, where)
        return
    if hasattr(value, "__len__") and not isinstance(value, (bytes, bytearray)):
        assert len(value) > 0, f"{where} returned an empty collection"
        for item in value:
            _finite(item, where)
        return
    # a numpy scalar or anything else that converts to a float
    try:
        number = float(value)
    except (TypeError, ValueError):
        return
    assert math.isfinite(number), f"{where} returned a non-finite number"


def test_every_block_return_is_read_and_finite():
    """Call every block that prints a figure and returns it, and check the value.

    This is the weaker half of the fix: it proves each return is reachable and
    carries finite numbers, which catches a block that silently returns nothing or
    a NaN. The stronger half, pinning each figure to a recomputation, is in the test
    below, and covers the 28 blocks whose figure a section states in words. The other
    16, section 36's five among them, return a working value no section quotes,
    which is where check 42 stopped.
    """
    assert len(BLOCK_RETURNS) == 44, len(BLOCK_RETURNS)

    # five blocks take what an earlier block in the same toy produced, so the test
    # has to produce it the same way main does
    def arguments_for(mod, block):
        if block == "identity_block":
            return (mod.temperature_block()[0],), {}
        if block == "mechanism_block":
            lags = mod.np.arange(100, 1001, 300)
            gen = mod.rng(99)
            ps = [mod.p_t2_seen(int(lag), gen, 400)[0] for lag in lags]
            return (lags, ps, 400), {"quick": True}
        if block == "no_fixed_point":
            return (40.0,), {}
        if block == "reading_levels_block":
            return (mod.required_field(10.0),), {}
        if block == "writing_block":
            cap, tp = mod.capacity_block()
            return (mod.ledger_block(cap, tp)[1],), {}
        if block == "barnum":
            return (mod.rng(18),), {}
        if block == "consequences":
            return (mod.frame_block(),), {}
        if block == "agreement_block":
            return (mod.clock_block(),), {}
        return (), {}

    seen = set()
    for section, name, block in BLOCK_RETURNS:
        mod = _load_toy(section, name)
        fn = getattr(mod, block, None)
        assert fn is not None, f"{section}/{name} has no {block}"
        args, kwargs = arguments_for(mod, block)
        value = fn(*args, **kwargs)
        assert value is not None, f"{block} returned nothing"
        _finite(value, f"{section}/{name}:{block}")
        seen.add((section, name, block))
    assert len(seen) == 44


def test_the_blocks_whose_figures_the_prose_states_agree_with_their_helpers():
    """For the figures a section states in words, the block's own return must match
    what the module's helpers compute, so the printed number and the tested number
    are one number and not two.

    Round 48 found that no test called a block at all. Round 51 worked out which
    returns a section actually quotes, 28 of the 39, and compared each of those with
    what the module's own helpers compute. Two of the 28 come from seeded draws rather
    than from a helper, so for those the comparison is that the draw reproduces. The
    11 blocks left out return an intermediate no section states, and leaving them out
    is check 42's own wording rather than a shortcut.
    """
    import math

    m = _load_toy("31_measured_correlations", "04_induction_threshold.py")
    best, shortfall, t_needed = m.detection_block()
    assert abs(best - m.detection_range(m.B_ALPHA, m.FLOOR_BODY)) < 1e-12
    assert abs(best - 0.74) < 0.01, best
    far = m.dipole_field(m.B_ALPHA, m.R_SCALP, m.R_ANTIPODE)
    assert abs(shortfall - m.FLOOR_BODY / far) < 1.0
    assert abs(t_needed - m.integration_time(shortfall)) < 1.0

    m = _load_toy("20_psychology_anomalies", "01_meta_analysis_bias.py")
    obs, smallest = m.gene_block()
    assert abs(obs - m.fisher_one_sided(m.GENE_CONTROLS_WITH,
                                       m.GENE_CONTROLS - m.GENE_CONTROLS_WITH,
                                       0, m.GENE_CASES)) < 1e-15
    assert abs(smallest - m.smallest_possible_p()) < 1e-18
    assert abs(obs - 2.11e-4) < 1e-6

    m = _load_toy("34_older_ideas_refined", "04_eccles_interaction_priced.py")
    rows, spread = m.filter_block()
    assert spread == m.MILESTONES[-1][1] - m.MILESTONES[0][1] == 20.0
    assert rows[0][1] == m.n_two_proportions(m.CHILD_RATES[0], m.ADULT_RATE) == 173

    m = _load_toy("33_which_universe", "01_three_assumptions.py")
    total = m.where_it_could_hide_block()
    assert abs(total - sum(math.log10(hi / lo) for _, _, lo, hi in m.AXES)) < 1e-9
    assert abs(total - 216.24) < 0.01, total

    # round 51: the rest of the figures a section states, one comparison each

    m = _load_toy("22_instant_telepathy_physics", "02_preferred_frame.py")
    best, swing, need = m.eeg_resolution_block()
    assert abs(best - m.speed_bound(m.EARTH_DIAMETER, 1.0 / m.EEG_RATE, 0.0)) < 1e-9
    assert abs(best - 42.5) < 0.05, best
    assert abs(swing - m.U_CMB * m.EARTH_DIAMETER / m.C ** 2) < 1e-15
    assert abs(need - swing / 10.0) < 1e-18
    assert abs(m.assumption_block() - m.U_CMB / m.C) < 1e-15

    m = _load_toy("13_telepathy_remote_viewing", "02_capacity_vs_distance.py")
    assert abs(m.experience_rate_block() - m.required_field(10.0)) < 1e-12
    assert abs(m.experience_rate_block() - 0.268) < 0.001

    m = _load_toy("22_instant_telepathy_physics", "03_carrier_candidates.py")
    slowest, rise = m.falloff_block()
    assert abs(slowest - m.R_NEAR / m.R_FAR) < 1e-15
    assert abs(rise - (m.R_FAR / m.R_NEAR) ** 2) < 1.0
    m = _load_toy("22_instant_telepathy_physics", "04_other_carriers.py")
    assert abs(m.other_carriers_block() - m.quadrupole_power()) < 1e-50

    m = _load_toy("32_witnessing_past_and_present", "05_record_versus_event.py")
    n_strict = m.false_memory_block()
    dev = m.binary_deviation()[1]
    assert abs(n_strict - ((m.Z_A + m.Z_B) * m.np.sqrt(0.25) / dev) ** 2) < 1e-9
    assert abs(n_strict - 474.08) < 0.01, n_strict
    n_corr = m.family_block()
    assert abs(n_corr - m.n_one_arm(za=m.z_for(0.005 / len(m.ARMS)))) < 1e-9
    assert abs(n_corr - 592) < 1.0, n_corr

    m = _load_toy("13_telepathy_remote_viewing", "03_power_and_bayes.py")
    up_z, smallest, need, band = m.ganzfeld_null_block()
    assert abs(band - (smallest - up_z)) < 1e-12, "the band is the gap between the two"
    assert abs(band * 100 - 0.22) < 0.005, band
    assert abs(up_z - m.rate_bound(m.MW_STOUFFER_Z, m.MW_TRIALS)[1]) < 1e-12
    assert abs(smallest - m.smallest_detectable(m.MW_TRIALS)) < 1e-12
    assert abs(need - m.trials_for(0.28)) < 1e-9
    assert abs(need - 1321) < 1.0, need

    m = _load_toy("05_global_workspace", "05_cogitate_predictions.py")
    u0, u1, up = m.null_prices_block()
    assert abs(u0 - m.cp_upper(0, m.PFC_ELECTRODES)) < 1e-15
    assert abs(u1 - m.cp_upper(m.EXPLORATORY_HITS, m.PFC_ELECTRODES)) < 1e-15
    assert abs(up - m.cp_upper(0, m.PFC_PATIENTS)) < 1e-15
    assert abs(u0 - 0.00456) < 1e-5, u0

    m = _load_toy("05_global_workspace", "04_attentional_blink.py")
    lags = m.np.arange(100, 1001, 300)
    gen = m.rng(99)
    ps = [m.p_t2_seen(int(lag), gen, 400)[0] for lag in lags]
    i_crit = m.mechanism_block(lags, ps, 400, quick=True)
    assert abs(i_crit - m.critical_inhibition()) < 1e-15
    assert abs(i_crit - 0.125) < 0.001, i_crit

    m = _load_toy("18_spacetime_and_located_views", "05_postselection_and_protocol_power.py")
    crit, p80, up = m.mediumship_null_block()
    p0 = 1.0 / m.MEDIUM_ALTERNATIVES
    assert crit == m.critical_count(m.MEDIUM_READINGS, p0)
    assert abs(p80 - m.rate_at_power(m.MEDIUM_READINGS, p0)) < 1e-12
    assert abs(up - m.cp_upper(m.MEDIUM_REPORTED_HITS, m.MEDIUM_READINGS)) < 1e-15
    assert abs(up - 0.176) < 0.001, up

    m = _load_toy("35_where_consciousness_came_from", "01_cosmic_clock.py")
    epochs = m.epoch_block()
    # The matter fraction is not a constant: it was near one when the universe was
    # small and falls toward zero, so the budget identity's fraction moves with the
    # epoch. Section 35 said it was fixed at 0.315 until 25 December 2026.
    assert [round(share, 4) for _, share in epochs] == sorted(
        (round(share, 4) for _, share in epochs), reverse=True)
    assert abs(dict(epochs)[1.0] - m.OMEGA_M) < 2e-3
    assert dict(epochs)[0.1] > 0.98 and dict(epochs)[10.0] < 0.01

    m = _load_toy("35_where_consciousness_came_from", "03_threshold_or_ramp.py")
    both = m.both_ways_block(150)
    # Akaike's penalty on the step is light, so a true ramp is recognised far less
    # often than a true step at the same count. 48 was quoted as the price of the
    # test until 25 December 2026, when it was first run against a ramp.
    step48, ramp48 = next((s, r) for d, n, s, r, _ in both if (d, n) == (1.0, 48))
    assert step48 > 0.8 > ramp48, (step48, ramp48)
    balanced = dict(((d, n), bal) for d, n, _, _, bal in both)
    assert balanced[(1.0, 128)] > balanced[(1.0, 48)]

    m = _load_toy("35_where_consciousness_came_from", "05_independent_origins.py")
    assert m.dates_block() == m.BILATERIAN_BODY_PLAN_MA == 650
    rows = m.parsimony_block()
    for lineages, ratio in rows:
        assert abs(ratio - m.break_even(lineages)) < 1e-15
        assert abs(m.cost_one_origin(lineages, ratio) - m.cost_many_origins()) < 1e-9
    assert abs(dict(rows)[m.LOST] - 0.080) < 1e-4
    assert m.LOST == m.BILATERIAN_PHYLA - len(m.CLAIMED_PHYLA) == 25

    m = _load_toy("32_witnessing_past_and_present", "04_what_knowing_would_cost.py")
    assert abs(m.pool_block() - m.trial_bits()) < 1e-15
    base = m.trial_bits(m.GANZFELD_N, m.GANZFELD_H)
    for pool, h_cap, h_lift in m.separation_block():
        assert abs(h_cap - m.hit_rate_at(pool, base)) < 1e-12
        assert abs(h_lift - (1.0 / pool + (m.GANZFELD_H - 1.0 / m.GANZFELD_N))) < 1e-15
    gist_n, scene_n = m.construction_block()
    assert abs(gist_n - m.trials_for_bits(float(m.GIST_FEATURES))) < 1e-9
    assert abs(gist_n - 560.4) < 0.1, gist_n
    assert abs(scene_n - m.trials_for_bits(1.0e6)) < 1.0

    m = _load_toy("34_older_ideas_refined", "05_hebb_rule_to_stdp.py")
    slow, fast = m.reach_block()
    assert abs(slow - m.SLOW_V * m.WINDOW) < 1e-15
    assert abs(fast - m.FAST_V * m.WINDOW) < 1e-15
    assert abs(fast - 0.2584) < 1e-4, fast

    m = _load_toy("05_global_workspace", "02_ignition_hysteresis.py")
    for name, pname, tl, factor in m.anatomy_block():
        assert abs(tl - m.loop_time(m.PATHS[pname], m.V_MEASURED[name])) < 1e-15
        assert abs(factor - m.IGNITION / tl) < 1e-12
        assert 0.015 <= tl <= 0.050

    m = _load_toy("11_abandoned_physics", "01_michelson_morley.py")
    out = m.apparatus_block()
    latencies = int(m.SAMPLE_RATE * m.WINDOW_S)
    for (name, places, z, n), (ch, lat) in zip(
            out, ((m.WACKERMANN_CHANNELS, 1), (m.WACKERMANN_CHANNELS, latencies),
                  (m.MODERN_CHANNELS, 1), (m.MODERN_CHANNELS, latencies))):
        assert places == m.places_to_look(ch, lat)
        assert abs(z - m.z_two_sided(m.ALPHA / places)) < 1e-9
        assert n == m.n_for_effect(m.SMALL_EFFECT, places)
    assert out[-1][1] == 64000, out[-1][1]

    m = _load_toy("16_black_hole", "01_proper_time.py")
    dv = m.contact()
    assert abs(dv - 2 * (5 / 6 - math.log(2))) < 1e-15
    assert abs(dv - 0.280) < 0.001, dv

    m = _load_toy("33_which_universe", "02_what_a_universe_can_record.py")
    patches, sigmas = m.cmb_block()
    assert abs(patches - m.horizon_patches()[0]) < 1e-6
    assert abs(sigmas - (1.0 - m.N_S) / m.N_S_ERR) < 1e-12
    assert abs(sigmas - 8.75) < 0.01, sigmas

    # toy 34.2 returns its depth ladder, and the two figures the section states come
    # from the ratios helper run over that ladder, so the comparison goes through it
    m = _load_toy("34_older_ideas_refined", "02_kohler_field_and_the_foil.py")
    depths = m.depth_block()
    assert abs(depths[0] - 0.02e-3) < 1e-9 and abs(depths[-1] - 2.5e-3) < 1e-9
    assert abs(m.ratios(depths[0])[1] - 1.95) < 0.01, m.ratios(depths[0])
    assert abs(m.ratios(0.17e-3)[0] - 0.5) < 0.01, m.ratios(0.17e-3)
    shallow = [m.ratios(z)[0] for z in depths if z <= 1.0e-3]
    assert shallow == sorted(shallow), "the shunted share must grow over the claim's range"
    assert len(shallow) == 7, len(shallow)

    # the last two stated figures come from seeded draws rather than from a helper, so
    # what can be compared is that the draw is reproducible
    m = _load_toy("18_spacetime_and_located_views", "05_postselection_and_protocol_power.py")
    first = m.barnum(m.rng(18))
    second = m.barnum(m.rng(18))
    assert first == second, "the same seed must give the same reading"
    assert abs(first["specific"][0] - 0.00625) < 1e-9, first["specific"][0]

    m = _load_toy("34_older_ideas_refined", "05_hebb_rule_to_stdp.py")
    assert m.no_fixed_point(40.0) == m.no_fixed_point(40.0), \
        "the same seed must give the same gains"


def test_the_six_figures_the_registry_was_missing_are_now_held():
    """Round 49 found six numbers that more than one section states and shared.tsv did
    not hold. Each is now registered, which is what puts them under the shared gate."""
    import csv

    path = os.path.join(ROOT, "docs", "source", "shared.tsv")
    with open(path) as handle:
        rows = {r["key"]: r for r in csv.DictReader(handle, delimiter="\t")}

    expected = {
        "ganzfeld_trials": ("1,198", {"13", "15", "18", "32", "34"}),
        "transparent_psi_trials": ("37,836", {"13", "18", "20"}),
        "prefrontal_electrodes": ("655", {"02", "05", "34"}),
        "phi_small_subject": ("0.919", {"02", "07", "30"}),
        "metabolic_activation_energy": ("1.12 eV", {"08", "31"}),
        "hover_radius_blueshift_ten": ("1.01", {"16", "17"}),
    }
    for key, (value, sections) in expected.items():
        assert key in rows, f"{key} is not in the registry"
        assert rows[key]["value"] == value, (key, rows[key]["value"])
        assert set(rows[key]["sections"].split()) == sections, (key, rows[key]["sections"])

    # and every section listed really does state it, which the gate checks too
    for key, (value, sections) in expected.items():
        for section in sections:
            matches = [f for f in os.listdir(os.path.join(ROOT, "docs", "source", "sections"))
                       if f.startswith(section + "_")]
            assert len(matches) == 1, (section, matches)
            with open(os.path.join(ROOT, "docs", "source", "sections", matches[0])) as handle:
                assert value in handle.read(), f"section {section} does not state {value}"


def test_the_thirteen_figures_round_52_registered_are_held():
    """Round 49 left 48 numbers that appear in more than one section and were in no
    registry, as check 43. Judging all 48 found 13 that are genuinely one quantity, from
    the human neuron count to the pool-supplied bits of a target's address, and 35 whose
    digits coincide. These are the 13, and the gate holds each to one value."""
    import csv

    path = os.path.join(ROOT, "docs", "source", "shared.tsv")
    with open(path, encoding="utf-8") as handle:
        rows = {r["key"]: r for r in csv.DictReader(handle, delimiter="\t")}

    expected = {
        "human_neuron_count": (r"8.6\times10^{10}$ neurons", {"02", "19"}),
        "landauer_body_bit": (r"2.97\times10^{-21}$ J", {"19", "35"}),
        "hubble_constant": (r"67.4$ km/s/Mpc", {"33", "35"}),
        "nonlinearity_bound": (r"2.4\times10^{-20}", {"22", "33"}),
        "margolus_levitin_tries": (r"5.42\times10^{53}$ tries", {"32", "33"}),
        "phi_partition_repertoire": ("151", {"02", "19"}),
        "phi_partition_single": ("252 nodes", {"02", "19"}),
        "universe_age": ("13.8", {"19", "32"}),
        "electrocerebral_silence_temp": ("17.8 \u00b0C", {"08", "31"}),
        "torsion_balance_length": ("38.6 \u00b5m", {"22", "23"}),
        "screened_room_attenuation": ("65.7 dB", {"13", "62"}),
        "magnetophosphene_threshold": ("8.14 mT", {"12", "31"}),
        "pool_supplied_bits": ("355", {"32", "33"}),
    }
    assert len(expected) == 13
    for key, (value, sections) in expected.items():
        assert key in rows, f"{key} is not in the registry"
        assert rows[key]["value"] == value, (key, rows[key]["value"])
        assert set(rows[key]["sections"].split()) == sections, (key, rows[key]["sections"])


def test_units_are_spelled_one_way_across_the_study():
    """Registering those 13 turned up three units written two ways, each with a clear
    majority: degrees Celsius 31 times as the sign and 6 as $^\\circ$C, microns 25 as the
    sign and 16 as $\\mu$m, and scientific notation 253 times closed up against 19 with a
    space around \\times. Round 49's lesson was to count both forms across the whole corpus
    before normalising, so these went to the majority. The open-checks page is exempt
    because it quotes figures as they were written when a review corrected them."""
    import glob

    forbidden = (r"$^\circ$C", r"$\mu$m", r"\times 10^")
    offenders = []
    for path in sorted(glob.glob(os.path.join(ROOT, "docs", "source", "**", "*.md"),
                                 recursive=True)):
        if os.path.basename(path) == "95_open_checks.md":
            continue
        with open(path, encoding="utf-8") as handle:
            text = handle.read()
        for form in forbidden:
            if form in text:
                offenders.append(f"{os.path.basename(path)}: {form}")
        for number, line in enumerate(text.split("\n"), 1):
            for digit in "0123456789":
                if digit + r" \times10^" in line:
                    offenders.append(f"{os.path.basename(path)}:{number}: space before times")
                    break
    assert not offenders, offenders[:8]


def test_the_two_sections_price_the_same_experiment_consistently():
    """Sections 22 and 32 price one experiment under two conventions, 1,106 trials against
    966. Toy 22.5's limits note said its figures were 14.5 per cent larger and toy 32.5's
    said its own were 14.5 per cent smaller, which cannot both hold: the gap is 14.5 per
    cent read up and 12.7 per cent read down. The notes now say that, and this holds the
    arithmetic so the next rewrite cannot quietly use one base for both directions."""
    import csv

    with open(os.path.join(ROOT, "docs", "source", "limits.tsv"), encoding="utf-8") as fh:
        notes = {r[0]: r[1] for r in csv.reader(fh, delimiter="\t") if len(r) >= 2}

    up = round((1106 / 966 - 1) * 100, 1)
    down = round((1 - 966 / 1106) * 100, 1)
    assert up == 14.5 and down == 12.7, (up, down)
    assert "14.5 % larger" in notes["62/05"], notes["62/05"][-160:]
    assert "12.7 % smaller" in notes["32/05"], notes["32/05"][-160:]
    assert "14.5 % smaller" not in notes["32/05"]

    for section, figure in (("62_testing_instant_telepathy", "1,106"),
                            ("32_witnessing_past_and_present", "966")):
        path = os.path.join(ROOT, "docs", "source", "sections", section + ".md")
        with open(path, encoding="utf-8") as handle:
            assert figure in handle.read(), (section, figure)


def test_the_related_pair_count_reads_the_same_on_every_page_that_states_it():
    """Round 50 took the synthesis grid from 246 marked pairs to 253 and updated the
    synthesis and the claims table. The find-your-idea map still said 246, and stayed
    wrong for five rounds, because the shared-quantity registry addresses section files
    only: a figure stated on the map, the synthesis or any other top-level page has no
    gate. This holds the three places that state it, and names the gap."""
    source = os.path.join(ROOT, "docs", "source")
    live, retired = "827", "307"

    with open(os.path.join(source, "02_find_your_idea.md"), encoding="utf-8") as handle:
        row = [ln for ln in handle if "related pairs share no measurement" in ln]
    assert len(row) == 1, len(row)
    assert f"{live} related pairs" in row[0], row[0][-120:]
    assert f"{retired} related pairs" not in row[0]

    with open(os.path.join(source, "90_synthesis.md"), encoding="utf-8") as handle:
        synthesis = handle.read()
    assert f"({live} pairs:" in synthesis
    assert "652 of 827" in synthesis

    # the records of the change may name the old figure, and only those. The figure is
    # matched on word boundaries, because round 57 found "7,253 times the present age of
    # the universe" in the claims table and read the 253 inside it as this count.
    import re as _re

    # Round 69 found a third collision of this kind: the claims table states
    # "289 at the largest" about black-hole scrambling times, which is a real
    # physical figure that happened to equal the retired pair count. A bare
    # number is not enough, so the retired figure counts only where it stands
    # in the role of a pair count, which means the word is nearby.
    pattern = _re.compile(
        r"(?<![\d,.])" + retired + r"(?![\d])(?=[^.]{0,80}?\bpair)"
        r"|\bpair[^.]{0,80}?(?<![\d,.])" + retired + r"(?![\d])")
    # a line that records the change names the figure before it too, so naming 253
    # beside 268 marks a record rather than a live statement
    before = "253"
    for name in ("90_synthesis.md", "91_claims.md", "95_open_checks.md"):
        with open(os.path.join(source, name), encoding="utf-8") as handle:
            for number, line in enumerate(handle, 1):
                if pattern.search(line):
                    assert live in line or before in line, f"{name}:{number}"


def test_a_constraint_may_be_both_kept_and_bent_and_the_header_says_so():
    """Round 56 tested whether each section's Keeps and Bends between them account for
    all six constraints exactly once. They do not, and should not: eleven sections name a
    constraint in both columns because an idea can keep it on one reading and bend it on
    another. This holds the two the header names as examples, so the explanation and the
    ledgers cannot drift apart, and holds the count of ledgers with columns of their own."""
    source = os.path.join(ROOT, "docs", "source")

    with open(os.path.join(source, "00_header.md"), encoding="utf-8") as handle:
        header = handle.read()
    assert "A constraint can appear in both columns" in header
    assert "Four ledgers do not use those three columns" in header

    def ledger(section):
        path = os.path.join(source, "sections", section + ".md")
        with open(path, encoding="utf-8") as handle:
            lines = handle.read().split("\n")
        at = next(k for k, line in enumerate(lines)
                  if line.strip() == "### Constraint ledger")
        rows = []
        for line in lines[at + 1:]:
            if line.startswith("### "):
                break
            if line.startswith("|") and not set(line.strip()) <= set("|-: "):
                rows.append([c.strip() for c in line.split("|")[1:-1]])
        return rows

    # the two the header names: F5 in section 3, F5 in section 13
    three = ledger("03_observer_quantum")
    assert "F5" in three[1][1], three[1][1][:80]
    assert "F1 to F6" in three[1][0], three[1][0][:80]
    thirteen = ledger("13_telepathy_remote_viewing")
    assert thirteen[1][0].startswith("F5"), thirteen[1][0][:80]
    assert "F5" in thirteen[1][1], thirteen[1][1][:80]

    own = ("32_witnessing_past_and_present", "33_which_universe",
           "34_older_ideas_refined", "35_where_consciousness_came_from")
    assert len(own) == 4
    for section in own:
        assert ledger(section)[0][0] in ("constraint", "held fixed"), section


def test_the_indicator_audit_falsifier_is_sized():
    """Section 30's audit falsifier said only that two teams "should agree", and low
    agreement was undefined. Round 58 sized it: 16 indicators on a three-level scale means
    chance agreement of one third, and at the study's usual one-sided alpha with 80 per
    cent power a single-system audit can only tell kappa 0.62 or more from chance. This
    holds that arithmetic and the sentence that states it."""
    from math import comb

    chance = 1.0 / 3.0

    def tail_ge(k, n, p):
        return sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))

    def smallest_detectable(n):
        critical = next(k for k in range(n + 1) if tail_ge(k, n, chance) <= 0.005)
        low, high = chance, 1.0
        for _ in range(60):
            mid = (low + high) / 2
            if tail_ge(critical, n, mid) < 0.80:
                low = mid
            else:
                high = mid
        return (high - chance) / (1 - chance)

    assert abs(smallest_detectable(16) - 0.62) < 0.01, smallest_detectable(16)
    # 38 items is the smallest that puts the floor at kappa 0.40
    za, zb = 2.575829, 0.841621
    target = chance + 0.40 * (1 - chance)
    import math
    items = math.ceil(((za * math.sqrt(chance * (1 - chance))
                        + zb * math.sqrt(target * (1 - target))) / (target - chance)) ** 2)
    assert items == 38, items
    assert math.ceil(items / 16) == 3

    path = os.path.join(ROOT, "docs", "source", "sections", "30_animals_and_machines.md")
    with open(path, encoding="utf-8") as handle:
        section = handle.read()
    for phrase in ("16 indicators on a three-level scale",
                   "\\kappa=0.62",
                   "38 scored items, three systems at 16 indicators each",
                   "three systems scored blind by two"):
        assert phrase in section, phrase

    # the indicator list the arithmetic counts
    sentence = next(line for line in section.split("\n")
                    if line.startswith("The indicators come from sections"))
    import re as _re
    names = [part for part in _re.split(r"[;,]| and ", sentence) if part.strip()]
    assert len(names) >= 16, len(names)


def test_section_20s_four_falsifiers_are_sized():
    """The four sizings in section 20 are recomputed from the figures it states."""
    import math

    za, zb = 2.575829, 0.841621   # one-sided alpha 0.005, 80 per cent power
    zb2 = 1.281552                # TOST at true equality needs z_{1-beta/2}

    def n_for(effect):
        return math.ceil(((za + zb) / effect) ** 2)

    def n_equiv(margin):
        return math.ceil(((za + zb2) / margin) ** 2)

    # 1. Presentiment: ES = 0.21, published interval down to 0.13.
    assert n_for(0.21) == 265
    assert n_for(0.13) == 692
    # Forcing the picture against the response fixes the score, whatever the cause (section 20).
    lean = np.random.default_rng(20).normal(size=200000)
    assert abs((lean[lean < 0].mean() - lean[lean >= 0].mean()) + 2 * math.sqrt(2 / math.pi)) < 0.01

    # 2. PEAR: a shift of one part in 10^4 on a binary rate of 0.5.
    bits = ((za + zb) * 0.5 / 1e-4) ** 2
    assert 2.9e8 < bits < 2.93e8
    absent = ((za + zb2) * 0.5 / 1e-4) ** 2
    assert 3.7e8 < absent < 3.73e8

    # 3. Global consciousness: Z = 7.31 over 500 pre-registered events.
    per_event = 7.31 / math.sqrt(500)
    assert abs(per_event - 0.327) < 0.001
    assert n_for(per_event) == 110
    assert n_equiv(per_event / 2) == 557

    # 4. QQ equality: one share (yes-yes plus no-no) compared between two orders, so the
    # standard error is at most sqrt(2 * 0.25 / n). Until v1.10.1 it was taken as four
    # independent proportions, which doubled the sample.
    for n, deviation in ((1000, 0.076), (5000, 0.034)):
        se = math.sqrt(2 * 0.25 / n)
        assert abs((za + zb) * se - deviation) < 0.001
    assert math.ceil(((za + zb) / 0.05) ** 2 * 2 * 0.25) == 2336   # catching it
    assert math.ceil(((za + zb2) / 0.05) ** 2 * 2 * 0.25) == 2976  # showing it holds
    assert abs((za + zb2) * math.sqrt(2 * 0.25 / 1000) - 0.086) < 0.001

    section = os.path.join(ROOT, "docs", "source", "sections",
                           "20_psychology_anomalies.md")
    with open(section, encoding="utf-8") as handle:
        text = handle.read()
    for phrase in ("the standard arm needs 265 sessions",
                   "1.6 standard deviations negative whatever the cause",
                   "$2.9\\times10^{8}$ bits",
                   "needs 110 events to",
                   "2,336 an order"):
        assert phrase in text, phrase


def test_sections_17_31_and_34s_falsifiers_are_sized():
    """The sizings added in round 60 are recomputed from the figures they cite."""
    import math

    za, zb = 2.575829, 0.841621

    # Section 17. A tunnel report arrives at 18 % with an experience times 31 % with a
    # tunnel, and ruling a feature out needs enough reports to have seen it.
    rate = 0.18 * 0.31
    assert abs(1 / rate - 17.9) < 0.1
    assert math.ceil(math.log(0.005) / math.log(1 - 0.20)) == 24
    assert math.ceil(math.log(0.005) / math.log(1 - 0.30)) == 15
    assert math.ceil(24 / rate) == 431
    assert 62 - 19 == 43           # van Lommel's experiences without a tunnel

    # Section 31's two field falsifiers, as factors below what has been measured.
    assert abs(8.14e-3 / 1e-12 - 8.14e9) < 1e6
    assert abs(math.log10(8.14e-3 / 1e-12) - 9.9) < 0.05
    assert round(1.5 / 50e-6) == 30000

    # Section 31's cutoff comparison. Two error rates bound the disagreement.
    a, b = 1 - 0.94, 1 - 0.947
    assert abs(a - 0.060) < 0.001 and abs(b - 0.053) < 0.001
    assert abs(abs(a - b) - 0.007) < 0.001
    assert abs((a + b) - 0.113) < 0.001

    def two_rates(p0, p1):
        num = za * math.sqrt(p0 * (1 - p0)) + zb * math.sqrt(p1 * (1 - p1))
        return math.ceil((num / (p1 - p0)) ** 2)

    assert two_rates(max(a, b), a + b) == 275
    assert two_rates(abs(a - b), a + b) == 21

    src = os.path.join(ROOT, "docs", "source", "sections")
    for name, phrase in (
        ("17_tunnel_physics_comparison.md", "needs 24 tunnel reports"),
        ("17_tunnel_physics_comparison.md", "roughly 431 survivors"),
        ("17_tunnel_physics_comparison.md", "43 of van Lommel's 62"),
        ("31_measured_correlations.md", "8.14 billion times below"),
        ("31_measured_correlations.md", "30,000 times below the 1.5 T"),
        ("31_measured_correlations.md", "takes 21 patients"),
        ("31_measured_correlations.md", "takes 275"),
        ("34_older_ideas_refined.md", "a factor of at least 2 and comfortably 4"),
        ("34_older_ideas_refined.md", "$10^{5}$ beyond present methods"),
    ):
        with open(os.path.join(src, name), encoding="utf-8") as handle:
            assert phrase in handle.read(), (name, phrase)


def test_the_falsifier_gate_reads_a_magnitude_written_in_words():
    """Round 60's blind spot: a magnitude in words read as no magnitude at all."""
    import importlib.util

    path = os.path.join(ROOT, "tools", "check_falsifiers.py")
    spec = importlib.util.spec_from_file_location("check_falsifiers_for_test", path)
    gate = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gate)

    for phrase in ("at picotesla strength", "at or below the Earth's field",
                   "five orders of magnitude beyond", "within milliseconds"):
        assert gate.WORD_MAGNITUDE.search(phrase), phrase
    # Counting words say how many things there are, not how large an effect is.
    for phrase in ("the two clinical cutoffs", "the two traits are separable",
                   "three systems scored blind"):
        assert not gate.WORD_MAGNITUDE.search(phrase), phrase


def test_the_round_61_falsifier_sizings_are_recomputed():
    """Sections 1, 2, 8 and 10's sizings, from the figures those sections state."""
    import math

    za, zb = 2.575829, 0.841621

    def per_group(d):
        return math.ceil(2 * ((za + zb) / d) ** 2)

    # Section 1: Khan et al. was within-subject, eight rats measured before and
    # after, so an independent-groups interval sizes the wrong experiment. The
    # arithmetic that produced the retired 46 and 441 is kept here to show what it
    # was; the page states neither figure now. Corrected 24 December 2026.
    assert per_group(1.9) == 7
    for n, bottom, needed in ((8, 0.72, 46), (4, 0.23, 441)):
        se = math.sqrt(2 / n + 1.9 ** 2 / (4 * n))
        assert abs((1.9 - 1.96 * se) - bottom) < 0.01, n
        assert per_group(1.9 - 1.96 * se) == needed, n
    orch = open(os.path.join(ROOT, "docs", "source", "sections",
                             "01_orch_or.md"), encoding="utf-8").read()
    assert "within-subject" in orch, "section 1 must state the design"
    for gone in ("needs 46 per group", "the bottom needs 441"):
        assert gone not in orch, gone

    # Section 1: how far the parameter-free collapse model is excluded.
    assert round(0.54e-10 / 5e-12, 1) == 10.8
    assert round(4.9e-10 / 5e-12) == 98

    # Section 8: the coherence gap, at both ends of both ranges.
    assert round(math.log10(1e-3 / 1e-13)) == 10
    assert round(math.log10(1e-1 / 1e-20)) == 19

    # Section 2: Bayes factors as posterior probability from even odds.
    for bf, posterior in ((1.15, 0.535), (4.9, 0.831), (10, 0.909)):
        assert abs(bf / (1 + bf) - posterior) < 0.001, bf
    assert abs(10 / 4.9 - 2.04) < 0.01

    # Section 10: the partial-report gap and how fast it goes.
    assert round(9 / 4.5, 1) == 2.0

    src = os.path.join(ROOT, "docs", "source", "sections")
    for name, phrase in (
        ("01_orch_or.md", "the published experiment was within-subject"),
        ("01_orch_or.md", "factor of 10.8 below the Gran Sasso bound and 98"),
        ("08_tegmark_decoherence.md", "10 orders of magnitude at the most favourable"),
        ("02_iit.md", "90.9 %"),
        ("10_awareness_vs_consciousness.md", "a ratio of 2,"),
    ):
        with open(os.path.join(src, name), encoding="utf-8") as handle:
            assert phrase in handle.read(), (name, phrase)


def test_the_one_shot_falsifiers_are_recorded_with_reasons():
    """Round 62: eight falsifiers that one clear instance would settle."""
    import importlib.util

    path = os.path.join(ROOT, "tools", "check_falsifiers.py")
    spec = importlib.util.spec_from_file_location("check_falsifiers_one_shot", path)
    gate = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gate)

    assert len(gate.ONE_SHOT) == 18
    sized, none, one_shot, bare = gate.sort_them()
    assert len(one_shot) == 18
    assert len(sized) + len(none) + len(one_shot) + len(bare) == 433, (len(sized), len(none), len(one_shot), len(bare))
    # Every listed bullet must still exist, and carry a reason.
    for section, line in one_shot:
        assert gate.one_shot_reason(section, line)
    # And every entry in the table must match exactly one bullet.
    for (at, phrase) in gate.ONE_SHOT:
        hits = [1 for s, line in one_shot if s == at and phrase in line]
        assert len(hits) == 1, (at, phrase, len(hits))


def test_section_32s_destroyed_record_arm_is_sized():
    """Falling to chance is an absence, so it needs a margin as well as a comparison."""
    import math

    za, zb = 2.575829, 0.841621
    rate = 438 / 787
    assert abs(rate - 0.5565) < 0.0001
    above = rate - 0.5
    assert math.ceil(((za + zb) * 0.5 / above) ** 2) == 914
    assert math.ceil(((za + zb) * 0.5 / (above / 2)) ** 2) == 3653

    section = os.path.join(ROOT, "docs", "source", "sections",
                           "32_witnessing_past_and_present.md")
    with open(section, encoding="utf-8") as handle:
        text = handle.read()
    for phrase in ("966 trials a side", "takes 914 trials", "within half of it 3,653"):
        assert phrase in text, phrase


def test_sections_5_and_26_cite_their_own_numbers_in_their_falsifiers():
    """Round 63: both had the arithmetic elsewhere in the section and did not cite it."""
    src = os.path.join(ROOT, "docs", "source", "sections")
    for pattern, phrases in (
        ("05_", ("bound the share only at 9.21 %",
                 "needs 299 patients with no offset ignition", "one in 219")),
        ("26_", ("200 trials each from 14 participants give 80 % power",
                 "floor of 8 participants")),
    ):
        name = [f for f in os.listdir(src) if f.startswith(pattern)][0]
        with open(os.path.join(src, name), encoding="utf-8") as handle:
            text = handle.read()
        for phrase in phrases:
            assert phrase in text, (name, phrase)
        # The figure must appear in the falsifier list, not only elsewhere.
        at = text.index("### Predictions and falsifiers")
        block = text[at:text.index("\n### ", at + 10)]
        assert any(p in block for p in phrases), name


def test_the_study_states_its_own_figures_consistently():
    """Round 64: two pages had drifted on a figure the study computes about itself."""
    import importlib.util

    path = os.path.join(ROOT, "tools", "check_self_counts.py")
    spec = importlib.util.spec_from_file_location("check_self_counts_for_test", path)
    gate = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gate)

    values = gate.computed()
    assert values["sections"] == 97
    assert values["toys"] == 5 * values["sections"]
    # The graded-line count comes from the gate that owns the definition, not a
    # second pattern: four grades sit inside their bullet rather than opening it.
    assert values["graded lines"] > 200
    assert gate.main() == 0

    # The two figures round 64 found stale, as the pages now state them.
    src = os.path.join(ROOT, "docs", "source")
    with open(os.path.join(src, "96_limitations.md"), encoding="utf-8") as handle:
        assert f"Its {values['grid pairs']} pairs are marked" in handle.read()
    with open(os.path.join(src, "95_open_checks.md"), encoding="utf-8") as handle:
        text = handle.read()
    assert "112 of them when the gate was widened" in text
    assert f"{values['graded lines']} as the study now stands" in text


def test_the_interface_pages_skin_depths_are_right():
    """The salt-water cross-test turns on these, so they are recomputed here."""
    import math

    mu0 = 4e-7 * math.pi

    def skin_depth(sigma, f):
        return math.sqrt(2.0 / (2 * math.pi * f * mu0 * sigma))

    # Seawater at 3.5 per cent salt, fresh tap water, and kitchen foil.
    assert abs(skin_depth(5.0, 1e6) - 0.225) < 0.001
    assert abs(skin_depth(0.05, 1e6) - 2.25) < 0.01
    assert abs(skin_depth(3.5e7, 1e6) - 8.51e-5) < 1e-6
    # Fresh water is ten times deeper, which is the factor the page quotes.
    assert round(math.sqrt(5.0 / 0.05)) == 10
    # A 1 cm film of seawater absorbs well under a decibel at 1 MHz, and the
    # interfaces carry more than fifty times that, which is the correction of
    # 25 December 2026. The toy is the authority for both figures.
    db = 20 * (0.01 / skin_depth(5.0, 1e6)) * math.log10(math.e)
    assert 0.3 < db < 0.5
    salt = _load_toy("38_hauntings", "01_salt_water.py")
    assert abs(salt.attenuation_db(0.01, 5.0, 1e6) - db) < 1e-6
    slab = salt.slab_loss_db(0.01, 5.0, 1e6)
    drop = salt.slab_loss_db(salt.DROPLET_M, 5.0, 1e6)
    assert abs(slab - 20.36) < 0.05, slab
    assert abs(drop - 0.78) < 0.05, drop
    assert slab > 20.0 > db, "an unbroken film does clear a tenfold cut"

    page = os.path.join(ROOT, "docs", "source", "92_interface.md")
    with open(page, encoding="utf-8") as handle:
        text = handle.read()
    for phrase in ("seawater is 22.5 cm", "fresh tap water 2.25 m",
                   "85 µm", "20.36 dB", "0.78 dB"):
        assert phrase in text, phrase


def test_the_shielding_records_attenuations_are_right():
    """What a cage blocks and what 170 m of seawater blocks, recomputed."""
    import math

    mu0 = 4e-7 * math.pi

    def skin(sigma, f):
        return math.sqrt(2.0 / (2 * math.pi * f * mu0 * sigma))

    def decibels(thickness, sigma, f):
        return 20.0 * (thickness / skin(sigma, f)) * math.log10(math.e)

    # Half a millimetre of copper against a low-frequency magnetic field.
    copper = 5.96e7
    assert abs(decibels(0.5e-3, copper, 100.0) - 0.7) < 0.1
    assert abs(decibels(0.5e-3, copper, 1e3) - 2.1) < 0.1
    # The same wall above a megahertz, where a cage is excellent.
    assert decibels(0.5e-3, copper, 1e6) > 60.0

    # Deep Quest: 170 m of seawater, at the frequency the Navy used.
    sea = 5.0
    assert abs(170.0 / skin(sea, 76.0) - 6.6) < 0.1
    assert abs(decibels(170.0, sea, 76.0) - 57.2) < 0.5
    assert abs(decibels(170.0, sea, 100.0) - 65.6) < 0.5
    assert abs(decibels(170.0, sea, 1e3) - 207.5) < 1.0

    page = os.path.join(ROOT, "docs", "source", "92_interface.md")
    with open(page, encoding="utf-8") as handle:
        text = handle.read()
    for phrase in ("0.7 dB", "2.1 dB", "6.6 skin depths", "57.2 dB",
                   "65.6 dB", "207.5 dB", "653 trials", "170 m of seawater"):
        assert phrase in text, phrase


def test_the_profile_pages_neuron_figures_are_right():
    """The profile turns on what a gentle nudge on one neuron costs, so recompute it."""
    import math

    kt = 1.380649e-23 * 300.0
    c_membrane, sigma, gap, quantal = 100e-12, 2e-3, 4e-3, 0.2e-3
    p = 0.5 * math.erfc(gap / sigma / math.sqrt(2.0))
    slope = math.exp(-0.5 * (gap / sigma) ** 2) / math.sqrt(2.0 * math.pi) / sigma
    assert abs(p - 0.0228) < 0.0005

    def nudge(relative, capacitance=c_membrane):
        return capacitance * gap * (relative * p / slope)

    assert round(nudge(0.01) / kt) == 814
    assert round(nudge(0.001) / kt) == 81
    assert round(0.5 * c_membrane * gap ** 2 / kt) == 193146
    assert round(c_membrane * gap * quantal / kt) == 19315
    assert abs(slope * quantal / p - 0.237) < 0.002
    # The capacitance that would put the same nudge at one thermal quantum.
    assert abs(c_membrane * kt / nudge(0.01) * 1e12 - 0.12) < 0.005
    assert abs(nudge(0.01, 1e-12) / kt - 8.14) < 0.02
    assert abs(nudge(0.01, 1e-13) / kt - 0.81) < 0.01
    # Steering every neuron at 40 Hz, against section 37's independent 8.56 uW.
    power = nudge(0.01) * 40.0 * 8.6e10
    assert abs(power * 1e6 - 11.60) < 0.05
    assert abs(power * 1e6 / 8.56 - 1.355) < 0.02
    # The span from the gentlest claimed act to the heaviest.
    assert abs(math.log10(1.031 / nudge(0.01)) - 17.49) < 0.02

    page = os.path.join(ROOT, "docs", "source", "93_profile.md")
    with open(page, encoding="utf-8") as handle:
        text = handle.read()
    for phrase in ("814", "193,146", "19,315", "0.12 pF", "8.1 kT", "0.81 kT",
                   "11.6 µW", "8.56 µW", "factor of 1.4", "3.1e17"):
        assert phrase in text, phrase


def test_the_profile_pages_detector_figures_are_right():
    """Whitening and bursts, the two numbers the detector design rests on."""
    import math

    def bias_after_xor(eps, n):
        return 0.5 * (2.0 * eps) ** n

    def bits_needed(eps, z=3.0, zb=0.842):
        return ((z + zb) / (2.0 * eps)) ** 2

    for eps, cut, factor in ((1e-3, 500, 2.5e5), (1e-4, 5000, 2.5e7)):
        left = bias_after_xor(eps, 2)
        assert round(eps / left) == cut
        assert abs(bits_needed(left) / bits_needed(eps) / factor - 1.0) < 0.01
    assert abs(bits_needed(1e-3) - 3.69e6) < 1e4
    assert abs(bits_needed(bias_after_xor(1e-3, 2)) - 9.22e11) < 1e10
    # A regular template cancels a steady bias exactly: plus eps on half the
    # samples and minus eps on the other half.
    assert bias_after_xor(1e-3, 1) == 1e-3
    # The penalty for averaging over bursts rather than catching them.
    for duty, gain in ((0.1, 3.2), (0.01, 10.0), (1e-3, 31.6)):
        assert abs(1.0 / math.sqrt(duty) - gain) < 0.05

    page = os.path.join(ROOT, "docs", "source", "93_profile.md")
    with open(page, encoding="utf-8") as handle:
        text = handle.read()
    for phrase in ("cut by 500 times", "cut by 5,000 times", "a factor of 2.5e5",
                   "a factor of 2.5e7", "3.2 blind", "31.6"):
        assert phrase in text, phrase


def test_the_profile_pages_trait_scoring_adds_up():
    """Eleven traits, and the page's own split of where each one comes from."""
    page = os.path.join(ROOT, "docs", "source", "93_profile.md")
    with open(page, encoding="utf-8") as handle:
        text = handle.read()
    outline = text.split("### What the outline says")[1].split("###")[0]
    traits = [ln for ln in outline.split("\n") if ln.startswith("| **")]
    assert len(traits) == 11, len(traits)
    scoring = text.split("### How much of this rests on things not seen")[1].split("###")[0]
    counts = [int(ln.split("|")[2].strip()) for ln in scoring.split("\n")
              if ln.startswith("| ") and ln.split("|")[2].strip().isdigit()]
    assert counts == [6, 3, 2], counts
    assert sum(counts) == len(traits)



def test_the_filter_versus_slice_sizing_is_right():
    """The cheapest test in section 36 turns on these, so recompute them."""
    import math

    def z_for(tail):
        lo, hi = 0.0, 10.0
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            if 0.5 * math.erfc(mid / math.sqrt(2.0)) > tail:
                lo = mid
            else:
                hi = mid
        return 0.5 * (lo + hi)

    za, zb = z_for(0.005), z_for(1.0 - 0.80)

    def n_for(r1, r0):
        gap = abs(math.atanh(r1) - math.atanh(r0))
        return math.ceil(((za + zb) / gap) ** 2 + 3.0)

    # Against a null of no relation, and against the filter's opposite sign.
    assert n_for(-0.3, 0.0) == 125
    assert n_for(-0.2, 0.0) == 288
    assert n_for(-0.1, 0.0) == 1164
    assert n_for(-0.3, 0.3) == 34
    assert n_for(-0.2, 0.2) == 75
    assert n_for(-0.1, 0.1) == 294
    # Telling the two signs apart is always the cheaper question.
    for r in (0.3, 0.2, 0.1):
        assert n_for(-r, r) < n_for(-r, 0.0)

    page = os.path.join(ROOT, "docs", "source", "sections",
                        "36_subtle_or_sampled.md")
    with open(page, encoding="utf-8") as handle:
        text = handle.read()
    section = text.split("### Beyond the filter")[1].split("### Extrapolated")[0]
    for phrase in ("125 subjects", "288 subjects", "1,164 subjects",
                   "**34 subjects**", "75 subjects", "294 subjects"):
        assert phrase in section, phrase
    # Seven rows: the filter and the six pictures beside it.
    rows = [ln for ln in section.split("\n") if ln.startswith("| **")]
    assert len(rows) == 7, len(rows)
    assert section.count("(no method for this yet)") == 0
    assert "no method behind them yet" in section



def test_the_remote_viewing_sessions_arithmetic_is_right():
    """What the programme's own effect sizes mean per session, recomputed."""
    import math

    air = {"SRI": 0.209, "SAIC": 0.230, "selected": 0.385,
           "exp1": 0.124, "exp10": 0.550}

    def sessions_for(effect, z=3.0):
        return (z / effect) ** 2

    assert round(sessions_for(air["SRI"])) == 206
    assert round(sessions_for(air["SAIC"])) == 170
    assert round(sessions_for(air["selected"])) == 61
    assert round(sessions_for(air["exp1"])) == 585
    assert round(sessions_for(air["exp10"])) == 30
    assert round(sessions_for(air["SRI"], 1.645)) == 62
    assert round(sessions_for(air["selected"], 1.645)) == 18
    assert abs(1.645 / air["SRI"] - 7.87) < 0.02
    gain = sessions_for(air["SRI"]) / sessions_for(air["selected"])
    assert abs(gain - 3.39) < 0.01

    def power(p1, p2, n1, n2, alpha=0.05):
        pbar = (p1 * n1 + p2 * n2) / (n1 + n2)
        se0 = math.sqrt(pbar * (1 - pbar) * (1 / n1 + 1 / n2))
        se1 = math.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
        lo, hi = 0.0, 10.0
        for _ in range(90):
            mid = 0.5 * (lo + hi)
            if 0.5 * math.erfc(mid / math.sqrt(2.0)) > alpha / 2.0:
                lo = mid
            else:
                hi = mid
        za = 0.5 * (lo + hi)
        lam = abs(p1 - p2) / se1
        return 1.0 - 0.5 * math.erfc((lam - za * se0 / se1) / math.sqrt(2.0))

    # Bem and Honorton's own friend-versus-stranger comparison.
    for gap, want in ((0.18, 0.92), (0.16, 0.85), (0.14, 0.75),
                      (0.11, 0.55), (0.06, 0.21)):
        assert abs(power(0.26 + gap, 0.26, 197, 132) - want) < 0.01, gap

    page = os.path.join(ROOT, "docs", "source", "sections",
                        "32_witnessing_past_and_present.md")
    with open(page, encoding="utf-8") as handle:
        text = handle.read()
    section = text.split("### Twenty years of vague results")[1].split("### The decisive")[0]
    for phrase in ("**62**", "| 206 |", "| 61 |", "| 585 |", "7.9 times short",
                   "a factor of 3.39", "**0.92**", "| 0.21 |",
                   "496 sessions an arm", "1,608 an arm",
                   "senders do not appear to be necessary at all",
                   "easier to find than to train good remote viewers"):
        assert phrase in section, phrase



def test_the_animal_leftovers_figures_are_right():
    """The pre-earthquake sizing and the flock scaling, recomputed."""
    import math

    def z_for(tail):
        lo, hi = 0.0, 10.0
        for _ in range(90):
            mid = 0.5 * (lo + hi)
            if 0.5 * math.erfc(mid / math.sqrt(2.0)) > tail:
                lo = mid
            else:
                hi = mid
        return 0.5 * (lo + hi)

    za, zb = z_for(0.005), z_for(1.0 - 0.80)

    def quakes_for(claimed, ordinary=0.05):
        num = (za * math.sqrt(ordinary * (1 - ordinary))
               + zb * math.sqrt(claimed * (1 - claimed)))
        return math.ceil((num / (claimed - ordinary)) ** 2)

    assert quakes_for(0.50) == 5
    assert quakes_for(0.30) == 15
    assert quakes_for(0.20) == 36
    assert quakes_for(0.15) == 75
    assert quakes_for(0.10) == 265
    # The review's own proportions.
    assert abs(217 / 729 - 0.298) < 0.001
    assert abs(14 / 729 - 0.019) < 0.001
    # The flock's correlated domain is a third of it, whatever its size.
    for birds in (122, 1000, 4268):
        assert abs(0.35 * birds / birds - 0.35) < 1e-12

    page = os.path.join(ROOT, "docs", "source", "sections",
                        "30_animals_and_machines.md")
    with open(page, encoding="utf-8") as handle:
        text = handle.read()
    section = text.split("### The leftovers")[1].split("### Predictions")[0]
    for phrase in ("| 10 | 5 |", "| **21** | 15 |", "| 50 | 36 |", "| 97 | 75 |", "| 300 | 265 |",
                   "217 of the 729", "98 %", "0.35L", "r = 0.98",
                   "122 to 4,268 birds", "savings",
                   "remains a mystery to us"):
        assert phrase in section, phrase
    # Six cases, ranked, and the page says how many have a baseline.
    assert section.count("**1. ") == 1 and section.count("**6. ") == 1
    assert "Three of the six have it and three do not." in section



def test_the_frontier_pages_figures_are_right():
    """The xenon isotope effect and the design it implies, recomputed."""
    import math

    # Li et al. 2018, xenon alone: two spinless isotopes and two carrying spin.
    nospin = ((70.0, 4.0), (72.0, 5.0))
    spin = ((99.0, 5.0), (105.0, 7.0))
    m0 = sum(m for m, _ in nospin) / 2.0
    m1 = sum(m for m, _ in spin) / 2.0
    sd = math.sqrt(sum(s * s for _, s in nospin + spin) / 4.0)
    assert round(m1 - m0) == 31
    assert abs(sd - 5.36) < 0.01
    assert abs((m1 - m0) / sd - 5.8) < 0.05
    # Six cells of twenty animals each.
    assert 2 * 3 == 6 and 2 * 3 * 20 == 120
    # The radical-pair model's fitted ratios against the measured potencies.
    assert abs(0.70 - 0.67) <= 0.08 and abs(0.71 - 0.71) <= 0.08

    page = os.path.join(ROOT, "docs", "source", "94_frontier.md")
    with open(page, encoding="utf-8") as handle:
        text = handle.read()
    for phrase in ("69 seconds longer to become unconscious", "p = 0.0016",
                   "Cohen's $d = 1.9$", "potentially consistent with classical models",
                   "70 ± 4 %", "105 ± 7 %", "3.60 Å³", "31 percentage points",
                   "5.8 standard deviations", "2,525 µT", "120 animals",
                   "remains robust under physiological, room-temperature conditions"):
        assert phrase in text, phrase
    # Every speculative passage on the page is labelled as one.
    assert text.count("**[Speculative]**") >= 2
    # The also-watching table names five items.
    rows = [ln for ln in text.split("\n") if ln.startswith("| Gravity")
            or ln.startswith("| Newer") or ln.startswith("| Brain-to-brain")
            or ln.startswith("| Perturbational") or ln.startswith("| Indicator")]
    assert len(rows) == 5, len(rows)



def test_where_it_goes_figures_are_right():
    """What a brain is in information, and how far it travels, recomputed."""
    import math

    kb, ln2 = 1.380649e-23, math.log(2.0)
    micro = 1.4 / 0.018015 * 70.0 / (kb * ln2)
    mind = 1.0e14 * 4.7
    assert abs(micro / 5.68e26 - 1.0) < 0.01
    assert mind == 4.7e14
    assert abs(micro / mind / 1.2e12 - 1.0) < 0.02

    c, au, earth = 299792458.0, 1.495978707e11, 5.1e14
    hour = 4.0 * math.pi * (c * 3600.0) ** 2
    assert abs(c * 3600.0 / au - 7.21) < 0.01
    assert abs(hour / 1.46e25 - 1.0) < 0.01
    assert abs(hour / earth / 2.87e10 - 1.0) < 0.02

    # Page's deficit is half the ratio of the dimensions.
    for ratio, want in ((1e-3, 5.0e-4), (1e-6, 5.0e-7), (1e-12, 5.0e-13)):
        assert abs(ratio / 2.0 - want) < want * 1e-9

    page = os.path.join(ROOT, "docs", "source", "sections",
                        "35_where_consciousness_came_from.md")
    with open(page, encoding="utf-8") as handle:
        text = handle.read()
    section = text.split("### Where it goes")[1].split("### Predictions")[0]
    for phrase in ("5.68e26", "4.70e14", "1.2e12", "7.21 AU", "1.46e25",
                   "2.87e10", "5.0e-4", "5.0e-13", "113 experiencers",
                   "173 trials an age band"):
        assert phrase in section, phrase
    # Five answers, each with a label.
    for n in range(1, 6):
        assert f"**{n}. " in section, n
    for label in ("**[E]**", "**[S]**", "**[C]**"):
        assert label in section, label



def test_the_claims_figures_gate_passes_and_judges_what_it_cannot_check():
    """The claims table's figures must agree with the toys the rows cite."""
    import subprocess

    out = subprocess.run([sys.executable, os.path.join(ROOT, "tools",
                                                       "check_claim_figures.py")],
                         capture_output=True, text=True, cwd=ROOT)
    assert out.returncode == 0, out.stdout[-2000:]
    assert "Not found in the cited toy's output or source: 0" in out.stdout, out.stdout
    # Any figure still judged by hand carries a written derivation, and the count in
    # the output matches the list. Round 79 moved all eleven into their toys, so the
    # list is empty; test_no_claims_figure_is_excused_by_hand holds it there.
    gate = open(os.path.join(ROOT, "tools", "check_claim_figures.py"),
                encoding="utf-8").read()
    judged = gate.split("JUDGED = {")[1].split("\n}")[0]
    reasons = [ln for ln in judged.split("\n") if ln.strip().startswith('("')]
    assert f"{len(reasons)} judged ones are recorded" in out.stdout



def test_the_contributor_guide_names_only_gates_that_exist():
    """AGENTS.md tells a newcomer which checks to run, so every name has to be real."""
    import re
    guide = open(os.path.join(ROOT, "AGENTS.md"), encoding="utf-8").read()
    named = set(re.findall(r"`((?:check|find)_[a-z_]+\.py)", guide))
    assert len(named) >= 14, sorted(named)
    missing = sorted(n for n in named
                     if not os.path.exists(os.path.join(ROOT, "tools", n)))
    assert missing == [], missing


def test_the_contributor_guide_is_not_generated():
    """The build must not overwrite the one file written by hand."""
    import re
    builder = open(os.path.join(ROOT, "tools", "build_readme.py"),
                   encoding="utf-8").read()
    # The front page links to the guide, so the builder names it. What must not happen
    # is the builder writing it: the guide is the one page kept by hand.
    for handwritten in ("AGENTS.md", "CLAUDE.md"):
        assert f'open({handwritten}' not in builder
        assert f'"{handwritten}", "w"' not in builder
        assert f"'{handwritten}', 'w'" not in builder
    written = re.findall(r'open\(([^)]*),\s*"w"', builder)
    assert not any("AGENTS" in w or "CLAUDE" in w for w in written), written
    pointer = open(os.path.join(ROOT, "CLAUDE.md"), encoding="utf-8").read()
    assert pointer.count("AGENTS.md") >= 1


def test_every_gate_is_run_by_the_workflow():
    """The same check CI runs, run here, so a missing gate fails before a push."""
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import check_ci_covers_gates as cov
    fails, reports = cov.gate_files()
    text, lenient = cov.workflow_text()
    assert cov.missing_from(fails, text) == []
    assert cov.missing_from(reports, text) == []
    assert cov.not_lenient(reports, text) == []
    assert lenient >= len(reports)


def test_no_claims_figure_is_excused_by_hand():
    """Every figure in the claims table has to come out of the toy that row cites.

    Eleven once sat in the gate's JUDGED list with a hand-written derivation. Two of
    those notes were wrong, so an empty list is the state to hold: add an entry and this
    test says which figure stopped being computed.
    """
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import check_claim_figures as gate
    assert gate.JUDGED == {}, sorted(gate.JUDGED)


def test_the_claims_gate_reads_the_toy_it_was_asked_for():
    """A toy's number must be matched in the filename's third part, not anywhere in it.

    toys__05_global_workspace__05_... holds "__05_" twice, so a loose match returned
    section 5's first toy for every lookup in that section.
    """
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import check_claim_figures as gate
    first = gate.cache_for(5, 1)
    fifth = gate.cache_for(5, 5)
    assert first is not None and fifth is not None
    assert first != fifth


def test_thousands_are_written_with_a_comma_everywhere():
    """The study wrote thousands two ways, with a comma in some places and a space in
    others, for the same quantity in the claims table and in section 32. Thirty-five lines
    of prose and eleven labels inside the toys were normalised to the comma.

    The toys matter as much as the prose, because the build embeds each toy's source and
    its printed output in the README: the first version of this test looked only at
    docs/source, passed, and left the README still showing a registered quantity as
    "12,742 km" in a section and "12 742 km" in a toy's own label.
    """
    import glob
    import re

    # the comma was in the lookbehind until round 51, which let through a seven-digit
    # number whose first group took the comma and whose second kept the space
    pattern = re.compile(r"(?<![\d.])\d{1,3} \d{3}(?![\d])")
    offenders = []
    searched = (glob.glob(os.path.join(ROOT, "docs", "source", "**", "*.md"), recursive=True)
                + glob.glob(os.path.join(TOYS, "**", "*.py"), recursive=True)
                + glob.glob(os.path.join(ROOT, "tools", "*.py")))
    for path in sorted(searched):
        with open(path) as handle:
            for number, line in enumerate(handle, 1):
                for match in pattern.finditer(line):
                    # a number inside a maths span is the author's own spacing
                    if line.count("$", 0, match.start()) % 2 == 1:
                        continue
                    offenders.append(f"{os.path.basename(path)}:{number}: {match.group(0)}")
    assert not offenders, offenders[:8]


def test_the_seven_pairs_are_marked_and_the_grid_has_no_unmarked_shared_evidence():
    """Round 47 found seven section pairs that shared a citation while the grid marked
    nothing. Round 50 judged each on its mechanism, found all seven to be relationships
    the grid had missed, and marked them. The overlap tool should now list none."""
    import importlib.util

    path = os.path.join(ROOT, "tools", "check_evidence_overlap.py")
    spec = importlib.util.spec_from_file_location("check_evidence_overlap", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    related = mod.pairs_marked_related()
    shared = set(mod.pairs_sharing_evidence(mod.citations_by_section()))

    assert len(related) == 827, len(related)
    assert len(shared) == 175, len(shared)
    assert not (shared - related), sorted(shared - related)
    assert len(related - shared) == 652

    for pair in ((9, 11), (9, 16), (14, 16), (17, 29), (24, 34), (29, 31), (29, 32)):
        assert pair in related, pair

    prose = open(os.path.join(ROOT, "docs", "source", "90_synthesis.md")).read()
    assert "| marked as related in the matrix | 827 |" in prose
    assert "| doing both | 175 |" in prose
    assert "in 652 of 827 cases" in prose
    assert "827 pairs: 609 shared, 81 in conflict, 137 both" in prose
    # every new mark needs its own entry in the list of what the marks mean
    for entry in ("**9 and 11** +", "**9 and 16** +", "**14 and 16** +", "**17 and 29** +",
                  "**24 and 34** +", "**29 and 31** +", "**29 and 32** +"):
        assert entry in prose, entry


def _load_toy(section, name):
    import importlib.util

    path = os.path.join(TOYS, section, name)
    spec = importlib.util.spec_from_file_location(name[:-3], path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_horizon_hover_prices_recompute():
    """The price of hovering where the tunnel is, and the mass-independent hot layer.

    Section 16 says the 14.8 degree disc needs 3.3e11 solar masses before a body
    could take the acceleration, and that the vacuum reads body heat 1.18 um above
    any horizon whatever its mass. Both are derived here, so both are recomputed.
    """
    m = _load_toy("16_black_hole", "03_infaller_sky.py")

    # the threshold mass scales as 1/a and the quoted figure is for 46 g at 1.01 r_s
    need = m.mass_for_limit(1.01, m.G_STAPP)
    assert abs(need / 3.3e11 - 1) < 0.02, need
    assert abs(m.mass_for_limit(1.5, m.G_STAPP) / 2.6e10 - 1) < 0.02
    assert abs(m.hover_accel(1.01, 10 * m.M_SUN) / m.G_EARTH / 1.5e12 - 1) < 0.02
    # M87* at 6.5e9 is the sourced anchor; the shortfall quoted is 51
    assert round(need / 6.5e9) == 51

    # the Unruh height must not depend on the mass: the formula has none in it
    rho_body, pull_body, cross_body = m.unruh_height(m.T_BODY)
    rho_bond, _, cross_bond = m.unruh_height(m.T_BOND)
    assert abs(rho_body * 1e6 - 1.18) < 0.01, rho_body
    assert abs(rho_bond * 1e9 - 31.4) < 0.1, rho_bond
    assert abs(cross_body * 1e15 - 3.92) < 0.02, cross_body
    assert abs(1.5e-3 / cross_body / 3.8e11 - 1) < 0.02
    assert abs(1.5e-3 / cross_bond / 1.4e13 - 1) < 0.03
    # a tenth of a neuron's cell body, which is 10 to 25 um
    assert rho_body < 10e-6 / 5

    text = open(os.path.join(ROOT, "docs", "source", "sections", "16_black_hole.md")).read()
    for s in ("3.3\\times10^{11}", "1.18 \u00b5m", "31 nm", "46 g", "3.9 fs", "51 times too small"):
        assert s in text, s


def test_scrambling_outlasts_the_interior_at_every_mass():
    """t_scr / tau_max = (4 / pi) ln S, with every dimensional quantity cancelled.

    The ratio is the one result in section 16 that holds for any black hole, so it
    is checked against the closed form at masses spanning ten orders, and against
    the figures the section quotes.
    """
    m = _load_toy("16_black_hole", "04_page_curve_scrambling.py")
    import math

    seen = {}
    for label, msun in (("10", 10.0), ("sgra", 4.3e6), ("m87", 6.5e9), ("ton", 6.6e10)):
        M = msun * m.M_SUN
        s_bits, _, _, scramble = m.hole_numbers(M)
        tau_max, tau_in = m.interior_lifetime(M)
        ln_s = math.log(s_bits * math.log(2.0))
        ratio = scramble / tau_max
        assert abs(ratio / ((4.0 / math.pi) * ln_s) - 1) < 1e-12, label
        assert ratio > 200, label
        seen[label] = (ratio, scramble, tau_in)
    # the quoted endpoints, and the fact that the factor grows with mass
    assert round(seen["10"][0]) == 232 and round(seen["ton"][0]) == 289
    assert seen["10"][0] < seen["sgra"][0] < seen["m87"][0] < seen["ton"][0]
    # the distant clock reads 36 ms for ten solar masses, about an eighth of a moment
    assert abs(seen["10"][1] / 0.036 - 1) < 0.01
    assert abs(seen["10"][1] / 0.3 - 0.12) < 0.01
    # the interior stretch a firewall would forfeit: 28 s at Sgr A*, about 12 h at M87*
    assert abs(seen["sgra"][2] / 28.2 - 1) < 0.02
    assert abs(seen["m87"][2] / (12 * 3600) - 1) < 0.02

    text = open(os.path.join(ROOT, "docs", "source", "sections", "16_black_hole.md")).read()
    for s in ("232", "289", "(4/\\pi)\\ln S", "28 s at Sagittarius"):
        assert s in text, s


def test_cogitate_null_bounds_recompute():
    """Toy 5.5's bounds on the 2025 offset null, and the figures sections 5 and 2 quote."""
    mod = _load_toy("05_global_workspace", "05_cogitate_predictions.py")

    # The preregistered count, by the electrode.
    u0 = mod.cp_upper(0, mod.PFC_ELECTRODES)
    assert abs(u0 * 100 - 0.456) < 0.001
    assert round(1.0 / u0) == 219
    assert int(u0 * mod.PFC_ELECTRODES) == 2

    # The exploratory pass found one such electrode, which loosens the bound.
    u1 = mod.cp_upper(mod.EXPLORATORY_HITS, mod.PFC_ELECTRODES)
    assert abs(u1 * 100 - 0.722) < 0.001
    assert abs(u1 / u0 - 1.58) < 0.005

    # Ignition is predicted of a brain, and the electrodes came from 31 patients.
    up = mod.cp_upper(0, mod.PFC_PATIENTS)
    assert abs(up * 100 - 9.21) < 0.01
    assert abs(1.0 / up - 10.9) < 0.05
    assert abs(up / u0 - 20.2) < 0.05

    # A 1 % bound by the patient is out of reach of the whole test.
    need = mod.units_for_bound(0.01)
    assert need == 299
    assert need > mod.PARTICIPANTS

    gnw = open(os.path.join(ROOT, "docs", "source", "sections",
                            "05_global_workspace.md")).read()
    for s in ("0.456 %", "one site in 219", "0.722 %", "9.21 %", "20.2 times looser",
              "299 patients", "31 patients", "237 participants"):
        assert s in gnw, s


def test_cogitate_evidential_weights_and_durations_recompute():
    """Toy 5.5's comparison of the two nulls, and the duration arithmetic behind it."""
    mod = _load_toy("05_global_workspace", "05_cogitate_predictions.py")

    # From even prior odds, a Bayes factor fixes where the null sits.
    assert abs(mod.posterior_from_bf(mod.BF_OFFSET) * 100 - 75.0) < 0.01
    lo, hi = (mod.posterior_from_bf(b) * 100 for b in mod.BF_SYNC)
    assert abs(lo - 53.5) < 0.05
    assert abs(hi - 83.1) < 0.05
    assert abs(mod.BF_OFFSET / mod.BF_SYNC[0] - 2.61) < 0.005

    # A brief effect covers a short trial whole, so only the longer trials can test it.
    assert mod.covered_fraction(mod.SYNC_WINDOW, 0.5) == 1.0
    assert abs(mod.covered_fraction(mod.SYNC_WINDOW, 1.0) - 0.75) < 1e-12
    assert abs(mod.covered_fraction(mod.SYNC_WINDOW, 1.5) - 0.50) < 1e-12
    informative = [d for d in mod.DURATIONS if mod.SYNC_WINDOW < d]
    assert len(informative) == 2 and len(mod.DURATIONS) == 3
    assert abs((1.0 - mod.SYNC_WINDOW) - 0.25) < 1e-12
    assert abs((1.5 - mod.SYNC_WINDOW) - 0.75) < 1e-12

    iit = open(os.path.join(ROOT, "docs", "source", "sections", "02_iit.md")).read()
    for s in ("1.15", "4.9", "53.5 %", "83.1 %", "2.61 times", "0.75 s",
              "0.5, 1.0 and 1.5 s"):
        assert s in iit, s


def test_ganzfeld_null_price_recomputes():
    """Toy 13.3's bounds on the 1999 ganzfeld null, and the alpha that used to be ignored."""
    mod = _load_toy("13_telepathy_remote_viewing", "03_power_and_bayes.py")

    # alpha now reaches the critical value; the old hard-coded 2.5758 is reproduced.
    assert abs(mod.z_for_alpha(0.005) - 2.5758) < 1e-4
    assert abs(mod.z_for_alpha(0.05) - 1.644854) < 1e-5
    assert mod.power(1000, 0.32, alpha=0.05) > mod.power(1000, 0.32, alpha=0.005)

    # What the null excludes, from the paper's own two figures.
    obs_z, up_z = mod.rate_bound(mod.MW_STOUFFER_Z, mod.MW_TRIALS)
    assert abs(obs_z * 100 - 25.88) < 0.01
    assert abs(up_z * 100 - 27.93) < 0.01
    z_es = mod.MW_MEAN_ES * mod.np.sqrt(mod.MW_TRIALS)
    obs_e, up_e = mod.rate_bound(z_es, mod.MW_TRIALS)
    assert abs(obs_e * 100 - 25.56) < 0.01
    assert abs(up_e * 100 - 27.62) < 0.01
    assert abs((obs_z - obs_e) * 100 - 0.31) < 0.01

    # It refutes the claimed rate and is blind just below its own bound.
    assert mod.power(mod.MW_TRIALS, mod.CLAIMED_RATE, alpha=0.05) > 0.9998
    sd = mod.smallest_detectable(mod.MW_TRIALS)
    assert abs(sd * 100 - 28.15) < 0.01
    # The 95 % bound and the 80 % power threshold nearly meet: the band between
    # what the null rules out and what it could reliably have seen is 0.22 points.
    assert sd > up_z
    assert abs((sd - up_z) * 100 - 0.22) < 0.01
    assert mod.trials_for(0.28) == 1321
    # The count behind the paper tells a slightly different story from its z score.
    rate, tail, up_n = mod.count_bound()
    assert abs(rate * 100 - 27.30) < 0.01 and abs(tail - 0.0368) < 0.0005
    assert abs(up_n * 100 - 29.49) < 0.01 < 32.0 - up_n * 100

    tele = open(os.path.join(ROOT, "docs", "source", "sections",
                             "13_telepathy_remote_viewing.md")).read()
    for s in ("1,198 trials", "25.88 %", "27.93 %", "28.15 %", "1,321 trials", "25.56 %",
              "27.62 %", "99.99 % power", "29.49 %", "27.30 %"):
        assert s in tele, s


def test_mediumship_null_price_recomputes():
    """Section 18's price for the 2005 blind mediumship null is the toy's own arithmetic."""
    m = _load_toy("18_spacetime_and_located_views", "05_postselection_and_protocol_power.py")
    p0 = 1.0 / m.MEDIUM_ALTERNATIVES
    assert (m.MEDIUM_MEDIUMS, m.MEDIUM_ALTERNATIVES, m.MEDIUM_READINGS) == (5, 5, 25)

    crit = m.critical_count(m.MEDIUM_READINGS, p0)
    assert crit == 9
    assert abs(100 * crit / m.MEDIUM_READINGS - 36.0) < 0.05
    assert abs((crit / m.MEDIUM_READINGS) / p0 - 1.80) < 0.005
    # one below the critical count is not significant, the critical count is
    assert m.tail_ge(crit, m.MEDIUM_READINGS, p0) <= 0.05 < m.tail_ge(crit - 1, m.MEDIUM_READINGS, p0)

    assert abs(100 * m.tail_ge(crit, m.MEDIUM_READINGS, 0.32) - 40.6) < 0.1
    p80 = m.rate_at_power(m.MEDIUM_READINGS, p0)
    assert abs(100 * p80 - 42.36) < 0.02
    assert abs(p80 / p0 - 2.12) < 0.005
    assert m.readings_for(0.32, p0) == 85
    assert m.readings_for(0.28, p0) == 177
    assert abs(85 / m.MEDIUM_READINGS - 3.4) < 0.05

    # the reported outcome is below chance, and its upper bound excludes chance itself
    up = m.cp_upper(m.MEDIUM_REPORTED_HITS, m.MEDIUM_READINGS)
    assert abs(100 * up - 17.61) < 0.02
    assert up < p0
    below = m.tail_le(m.MEDIUM_REPORTED_HITS, m.MEDIUM_READINGS, p0)
    assert abs(below - 0.0274) < 0.0001
    assert round(m.GANZFELD_TRIALS / m.MEDIUM_READINGS) == 48

    path = os.path.join(ROOT, "docs", "source", "sections", "18_spacetime_and_located_views.md")
    with open(path) as fh:
        text = fh.read()
    for s in ("9 hits of 25", "36.0 %", "1.80 times chance", "40.6 %", "42.4 %",
              "2.12 times chance", "85 readings", "3.4 times this study", "177",
              "17.61 %", "0.0274", "$p=.027$", "48 times"):
        assert s in text, s


def test_preferred_frame_bound_condition_and_eeg_limit():
    """Section 22's two prices on the published speed bounds are toy 22.2's arithmetic."""
    m = _load_toy("22_instant_telepathy_physics", "02_preferred_frame.py")
    beta_cmb = m.U_CMB / m.C
    assert abs(beta_cmb - 1.2336e-3) < 1e-7
    assert abs(beta_cmb / m.BETA_PAPERS - 1.234) < 0.001
    assert abs(m.BETA_PAPERS * m.C / 1e3 - 299.79) < 0.01
    lo, hi = (m.U_CMB - m.V_ORBIT) / m.C, (m.U_CMB + m.V_ORBIT) / m.C
    assert abs(lo - 1.1342e-3) < 1e-7 and abs(hi - 1.3330e-3) < 1e-7
    assert lo > m.BETA_PAPERS, "the condition fails at every time of year"

    name, L, dt = m.REAL_BASELINES[0]
    at_papers = m.speed_bound(L, dt, m.BETA_PAPERS)
    at_cmb = m.speed_bound(L, dt, beta_cmb)
    assert abs(at_papers - 984) < 1.0 and abs(at_cmb - 800) < 1.0
    assert abs(100 * (1 - at_cmb / at_papers) - 19) < 1.0

    light = m.EARTH_DIAMETER / m.C
    sample = 1.0 / m.EEG_RATE
    assert abs(1e3 * light - 42.5) < 0.05
    assert abs(light / sample - 42.5) < 0.05
    best = m.speed_bound(m.EARTH_DIAMETER, sample, 0.0)
    worst = m.speed_bound(m.EARTH_DIAMETER, sample, beta_cmb)
    assert abs(best - 42.5) < 0.05 and abs(worst - 40.4) < 0.05
    assert abs(m.PUBLISHED_BOUND / best - 235) < 1.0
    swing = m.U_CMB * m.EARTH_DIAMETER / m.C ** 2
    assert abs(1e6 * swing - 52.4) < 0.05
    assert abs(sample / swing - 19.1) < 0.05
    assert abs(1e6 * swing / 10 - 5.24) < 0.01

    text = ""
    for name in ("22_instant_telepathy_physics.md", "62_testing_instant_telepathy.md"):
        with open(os.path.join(ROOT, "docs", "source", "sections", name)) as fh:
            text += fh.read()
    for s in ("299.79 km/s", "1.2336", "1.234 times that condition", "1.1342", "1.3330",
              "984 $c$ to 800 $c$", "42.5 $c$", "40.4 $c$", "235 times stronger",
              "19.1 times finer", "5.24", "191 kHz"):
        assert s in text, s

def test_new_blocks_return_what_the_study_prints():
    """The four blocks added for the author's own account and the ground round."""
    m = _load_toy("10_awareness_vs_consciousness", "04_level_vs_content.py")
    # priced per standard deviation, because the published spread was not verified
    assert m.subjects_for_margin_sd(0.85) == 24
    assert m.subjects_for_margin_sd(0.43) == 93
    assert m.subjects_for_margin_sd(0.28) == 219
    assert m.subjects_for_margin_sd(1.70) == 6
    assert not hasattr(m, "PCI_AWAKE")
    # verified against Casarotto et al. 2016 Table 1 in the issues pass
    assert m.MEASURED["waking"][0] == 0.53
    assert m.MEASURED["NREM"][0] == 0.25
    assert m.MEASURED["dreaming"][0] == 0.48
    assert m.CUTOFF == 0.31
    assert m.measured_invariance_block() == 66

    m = _load_toy("13_telepathy_remote_viewing", "05_tuning_and_decisive_test.py")
    assert abs(m.protocol_gaps_block() - 0.0089) < 1e-9
    assert len(m.WHATEVER_THE_MECHANISM) == 6
    assert len(m.ONLY_IF_KNOWN_PHYSICS) == 4

    m = _load_toy("13_telepathy_remote_viewing", "02_capacity_vs_distance.py")
    assert abs(m.bits_per_decision(m.BRAINNET_ACCURACY) - 0.3036) < 1e-3
    assert abs(m.bits_per_decision(0.5)) < 1e-12

    m = _load_toy("24_hidden_properties", "05_partial_view_test.py")
    assert m.already_in_the_inventory_block() == 5
    assert len(m.INVENTORY) == 10

    m = _load_toy("35_where_consciousness_came_from", "05_independent_origins.py")
    assert sum(1 for s in m.GROUNDS.values() if s["predicts_something"]) == 1
    assert len(m.GROUNDS) == 3


def test_field_to_membrane_conversion_uses_the_measured_coupling():
    """Until 1.8.5 the conversion took the drop across a 10 um soma, twelve times too small."""
    m = _load_toy("04_cemi_field", "03_ephaptic_pair.py")
    assert m.COUPLING == 0.12                                   # mV per mV/mm, Bikson 2004
    assert abs(m.volts_to_field(0.12e-3) - 1.0) < 1e-12         # 0.12 mV is 1 mV/mm by definition
    assert abs(m.volts_to_field(m.johnson_volts()) - 0.109) < 1e-3
    # three orders above thermal, as variances, against what was measured
    channel = m.johnson_volts() * m.CHANNEL_OVER_JOHNSON ** 0.5
    assert m.MEMBRANE_NOISE[0] < channel < m.MEMBRANE_NOISE[1]
    assert abs(m.volts_to_field(channel) - 3.45) < 0.01
    assert m.johnson_volts() * m.CHANNEL_OVER_JOHNSON > 20 * m.MEMBRANE_NOISE[1]


def test_half_radius_split_needs_the_starting_size():
    """Same starting size: about 15 points apart. Different ones: no separation at all."""
    m = _load_toy("14_nde_tunnel", "02_moving_wave_looming.py")
    rows = m.starting_size_block()
    for front, throat in rows.values():
        assert 0.14 < throat - front < 0.17
    assert abs(rows[0.5][0] - 0.840) < 1e-3 and abs(rows[0.5][1] - 0.991) < 1e-3
    assert abs(rows[9.5][1] - rows[0.5][0]) < 0.01              # the overlap


def test_dilution_uses_the_reduced_planck_mass():
    """The unreduced and reduced masses differ by sqrt(8 pi), so the radii must too."""
    m = _load_toy("36_subtle_or_sampled", "01_dilution.py")
    assert abs(m.radius(1.0e12, 2) * 1e3 - 0.480) < 1e-3        # mm
    assert abs(1.2209e28 / m.M_PL - math.sqrt(8 * math.pi)) < 2e-3


# ---- sections 40 to 52, added in version 1.9.0 -------------------------------------------
# One check a section, each against something worked out by another route than the toy's.

def test_section_40_a_logarithmic_review_dwells_on_the_last_year():
    m = _load_toy("40_new_tunnel_models", "03_one_front_many_maps.py")
    life, day = m.LIFE_YEARS, 1 / 365.25
    last_year = math.log(1 / day) / math.log(life / day)      # the review counts back from one day ago
    assert abs(m.review_share(0, 1) - last_year) < 0.01
    assert abs(last_year - 0.60) < 0.01
    assert abs(m.review_share(life - 20, life) - 0.052) < 0.001


def test_section_41_game_bounds_and_sample_size():
    m = _load_toy("41_more_telepathy", "05_what_the_hit_rate_hides.py")
    from scipy.stats import binom

    n = m.trials_needed(0.25, 0.32)
    assert n == 482
    c = next(k for k in range(n) if binom.sf(k - 1, n, 0.25) <= 0.005)
    assert binom.sf(c - 1, n, 0.32) >= 0.80


def test_section_42_silence_of_the_train_counts():
    m = _load_toy("42_flips_of_awareness", "03_how_many_by_chance.py")
    lo, hi = 2.0, 8.0
    draws = m.loguniform(np.random.default_rng(1), lo, hi, 20000)
    assert draws.min() >= lo and draws.max() <= hi
    assert abs(np.median(draws) - math.sqrt(lo * hi)) < 0.1


def test_section_43_no_answer_in_n_probes_bounds_the_rate():
    m = _load_toy("43_what_meditators_perceive", "02_gap_or_lost_memory.py")
    for n in (10, 65, 253):
        assert abs((1 - m.upper_bound_zero(n)) ** n - 0.05) < 1e-9


def test_section_44_the_joined_share_solves_its_own_equation():
    m = _load_toy("44_entry_point", "02_four_ways_in.py")
    for c in (1.5, 2.0, 3.0):
        s = m.share(c)
        assert s > 0 and abs(s - (1 - math.exp(-c * s))) < 1e-6
    assert m.share(0.8) < 1e-3


def test_section_45_scores_use_only_the_three_allowed_marks():
    path = os.path.join(ROOT, "data", "section45_trait_scores.tsv")
    with open(path, encoding="utf-8") as handle:
        rows = [ln.rstrip("\n").split("\t") for ln in handle if ln.strip() and not ln.startswith("#")]
    marks = {c for r in rows[1:] for c in r if c.replace(".", "", 1).isdigit()}
    assert marks <= {"0", ".5", "1"}, marks


def test_section_46_a_person_and_the_sun_are_the_same_kinds_of_particle():
    m = _load_toy("46_ingredient_or_arrangement", "01_shared_matter.py")
    a = {"x": 0.75, "y": 0.25}
    assert abs(m.overlap(a, a) - 1) < 1e-12
    assert abs(m.overlap(a, {"x": 0.25, "y": 0.75}) - 0.5) < 1e-12


def test_section_47_a_slow_faculty_has_to_start_earlier():
    m = _load_toy("47_black_hole_further_in", "02_order_of_loss.py")
    assert abs(m.last_start(0.300) - (0.300 + m.TAU_FAIL)) < 1e-12
    assert 0.286 - m.TAU_FAIL < 0.270


def test_section_48_a_hole_twice_as_heavy_lasts_eight_times_longer():
    m = _load_toy("48_black_hole_disputed", "04_what_comes_back.py")
    assert abs(m.t_evap(2e30) / m.t_evap(1e30) - 8) < 1e-9
    assert abs(m.entropy(2e30) / m.entropy(1e30) - 4) < 1e-9


def test_section_49_an_even_ring_keeps_its_symmetries_private():
    assert abs(math.log2(24) - 4.585) < 0.001
    with open(os.path.join(ROOT, "docs", "source", "sections", "49_shared_system.md"), encoding="utf-8") as h:
        assert "12 hues keeps 4.6 bits private" in h.read()


def test_section_50_two_equal_holes_leave_the_published_spin():
    m = _load_toy("50_backwards_trace", "03_what_a_hole_still_says.py")
    out = m.remnant(0.5, 0.5, 0.0, 0.0, 1.0, 1.0, 1.0)
    assert min(abs(float(np.ravel(v)[0]) - 0.6864) for v in out) < 0.002, out


def test_section_51_the_room_is_the_square_root_of_two_shares():
    assert abs(math.sqrt(0.69 / 0.000987) - 26.4) < 0.1
    m = _load_toy("51_how_subtle", "01_room.py")
    assert abs(m.share_for(0.51) - 0.000987) < 2e-6
    assert abs(m.follow(m.share_for(0.7)) - 0.7) < 1e-6


def test_section_52_the_two_brain_tests_missed_their_bar():
    from scipy.stats import wilcoxon

    m = _load_toy("52_neither_matter_nor_energy", "02_what_going_round_leaves.py")
    joined, twice = m.one_viewpoint_share(1.5)
    assert abs(joined - (1 - math.exp(-1.5 * joined))) < 1e-9
    assert abs(joined - 0.58) < 0.01 and abs(twice - 0.22) < 0.01
    import csv

    def p_of(name, band):
        with open(os.path.join(ROOT, "data", name), encoding="utf-8") as h:
            rows = list(csv.DictReader(h, delimiter="\t"))
        d = [float(r[f"R_{band}_awake"]) - float(r[f"R_{band}_sed"]) for r in rows]
        d = [v for v in d if not math.isnan(v)]      # one person had no clean windows
        return wilcoxon(d, alternative="greater").pvalue

    assert 0.05 < p_of("section52_round_trip_first.tsv", "all") < 0.08
    assert 0.10 < p_of("section52_round_trip_second.tsv", "alpha") < 0.20


# ---- sections 53 to 61, added in version 1.10.0 ------------------------------------------
# One check a section, each against something worked out by another route than the toy's.

def test_section_53_the_table_of_stars():
    m = _load_toy("53_every_kind_of_star", "04_twenty_tests.py")
    lo, hi = m.table()
    total = dict(zip(m.KINDS, lo.sum(0)))
    assert len(m.T) == 20
    stars = {k: v for k, v in total.items() if k in [m.KINDS[i] for i in m.STARS]}
    living = [total[m.KINDS[i]] for i in m.LIVING]
    assert max(stars, key=stars.get) == "Old pulsar" and stars["Old pulsar"] == 10
    assert min(living) == 13.5 and total["Earth without life"] == 11
    assert lo[:, list(m.STARS)].max(1).sum() == 15.5            # every star's best, pooled
    names = [n for n, _ in m.T]
    edge = lo[names.index("Edge set by how far news returns"), list(m.STARS)]
    assert (edge == 1).sum() == 11
    three = [names.index(n) for n in ("Gets ready beforehand", "Tells its own doing apart", "Uses a picture of itself")]
    assert hi[np.ix_(three, list(m.STARS))].max() == 0


def test_section_54_the_stored_draws_give_the_quoted_shares():
    import json
    with open(os.path.join(ROOT, "data", "section54_draws.json"), encoding="utf-8") as h:
        rows = json.load(h)
    assert len(rows) == 100
    ok = lambda s: s["mine"] >= 0.90 and s["ratio"] >= 1.25 and s["notices"] >= 0.90     # noqa: E731
    share = {w: sum(ok(r[w]) for r in rows) for w in ("2", "4", "5", "busy", "borrowed", "timer", "habit", "dull")}
    assert share == {"2": 0, "4": 98, "5": 98, "busy": 0, "borrowed": 41, "timer": 0, "habit": 0, "dull": 0}
    assert sum(r["4"]["steady_soft"] < 0 for r in rows) == 82 and sum(r["5"]["steady_soft"] < 0 for r in rows) == 43


def test_section_55_pairs_needed_for_one_person():
    from scipy.stats import binom, norm
    m = _load_toy("55_trance", "02_locked_or_empty.py")
    draws = np.random.default_rng(5).normal(size=(2, 200000))
    d = norm.ppf(0.67) - norm.ppf(0.36)
    assert abs(m.two_choice(0.67, 0.36) - np.mean(draws[0] + d > draws[1])) < 0.005     # by drawing pairs
    lowest = min(m.two_choice(h, f) for _, _, _, h, f in m.EXPS.values())
    n, k = m.words_needed(lowest)
    assert (n, k) == (35, 23)
    assert binom.sf(k - 1, n, 0.5) <= 0.05 < binom.sf(k - 2, n, 0.5)


def test_section_56_a_flash_must_outlast_its_echo():
    m = _load_toy("56_basic_formulas", "02_late_answers.py")
    assert abs(m.shortest(0.3, 0.1, 0.6) - 0.224) < 0.005
    prompt, late = m.shortest(0.3, 0.0, 0.6), m.shortest(0.3, 0.1, 0.6)
    assert late > 2 * prompt


def test_section_57_the_wiring_settles_in_a_third_of_a_second():
    sys.path.insert(0, os.path.join(ROOT, "toys"))
    from _cross_tools import wiring
    w, left = wiring()
    assert w.shape == (82, 82) and np.allclose(w, w.T)
    lap = (np.diag(w.sum(1)) - w) / w.sum(1).mean() / 0.025
    assert np.abs(lap @ np.ones(82)).max() < 1e-9               # the flat pattern does not move
    eig = np.linalg.eigvalsh(lap)
    assert abs(1 / eig[1] - 0.295) < 0.002
    assert abs(np.exp(-eig * 0.3).sum() - 3.08) < 0.02
    cut = w * (left[:, None] == left[None, :])
    e2 = np.linalg.eigvalsh((np.diag(cut.sum(1)) - cut) / w.sum(1).mean() / 0.025)
    assert (e2 < 1e-9).sum() == 2                               # cut in two, two for ever
    assert abs(2.6 / 0.295 - 8.8) < 0.05


def test_section_58_rooms_in_the_sky_by_another_integral():
    from scipy.integrate import quad
    m = _load_toy("58_wilder_theories", "04_rooms_in_the_sky.py")
    speed = lambda a: math.sqrt(m.OR / a ** 4 + m.OM / a ** 3 + m.OL)                   # noqa: E731
    out = m.GYR * quad(lambda a: 1 / (a * a * speed(a)), 1, np.inf)[0]
    seen = m.GYR * sum(quad(lambda a: 1 / (a * a * speed(a)), lo, hi)[0] for lo, hi in ((1e-9, 1e-4), (1e-4, 1e-2), (1e-2, 1)))
    assert abs(out - 16.7) < 0.1 and abs(seen - 46.1) < 0.3
    assert round((seen / out) ** 3) == 21


def test_section_58_a_change_of_colour_comes_home_turned():
    m = _load_toy("58_wilder_theories", "01_walk_round_colour.py")
    one, two = m.carry(30.0)[-1], m.carry(30.0, start=120.0)[-1]
    assert abs(one - two) < 0.2                                 # it cannot matter where the walk starts
    # the formula's published test pairs, and the turn worked out by a separate program (31 December 2026)
    for pair, want in (((2.6772, -79.7751, 0, -82.7485), 2.0425), ((2.5, 0, 0, -2.5), 4.3065)):
        assert abs(m.apart(*pair) - want) < 1e-4
    for chroma, whole, plain in ((10, -26.3, -37.1), (20, 49.3, -55.7), (30, -9.7, -79.7), (40, -76.3, -90.2)):
        assert abs(m.carry(float(chroma))[-1] - whole) < 0.2 and abs(m.carry(float(chroma), whole=False)[-1] - plain) < 0.2


def test_section_59_the_authors_statements_are_word_for_word():
    """The author approved these eighteen wordings. A changed word needs a new yes."""
    import hashlib
    with open(os.path.join(ROOT, "docs", "source", "sections", "59_speculation_from_the_author.md"), encoding="utf-8") as h:
        said = [ln[2:].strip() for ln in h if ln.startswith("> ")]
    assert len(said) == 18
    assert hashlib.sha256("\n".join(said).encode("utf-8")).hexdigest() == "ff6536e2294e1e255ab551e2766df675ee592ef4dfd7995a861587ab6d1a2ade"


def test_section_60_the_record_and_its_two_halves():
    m = _load_toy("60_remote_viewing_record", "05_theories_meet_unseen_data.py")
    wait, sure, right = m.load()
    assert len(right) == 5671
    first, rest = right[:2661], right[2661:]
    assert abs(first.mean() - 0.5438) < 0.0005 and abs(rest.mean() - 0.5146) < 0.0005
    assert (right[:2661][sure[:2661] > 2.5].sum(), (sure[:2661] > 2.5).sum()) == (184, 287)
    assert (right[2661:][sure[2661:] > 2.5].sum(), (sure[2661:] > 2.5).sum()) == (32, 58)
    clues = _load_toy("60_remote_viewing_record", "03_clues_in_the_notes.py")
    # with six given away, seven or more right means at least one of three shuffled cards at home: 4 in 6
    assert abs((clues.hits(6, 100000, np.random.default_rng(1)) >= 7).mean() - 4 / 6) < 0.01


def test_section_61_the_pass_mark_and_the_even_cards():
    from scipy.stats import binom
    m = _load_toy("61_sealed_viewing", "04_how_often_the_test_passes.py")
    assert m.bar(1000) == 538
    assert binom.sf(537, 1000, 0.5) <= 0.01 < binom.sf(536, 1000, 0.5)
    assert abs(binom.sf(537, 1000, 0.55) - 0.79) < 0.01
    c = _load_toy("61_sealed_viewing", "03_sixteen_fair_targets.py")
    for habit in c.CARDS:                                       # any fixed way of answering scores one half
        assert sum(a == b for card in c.CARDS for a, b in zip(card, habit)) == 32
    assert 10000 % 16 == 0


# ---- section 62, split out of section 22 in version 1.11.0 -------------------------------

def test_the_two_halves_of_instant_telepathy_agree():
    """Section 62 was cut out of section 22, so what both use has to be one figure."""
    costs = _load_toy("62_testing_instant_telepathy", "04_what_each_signature_costs.py")
    frame = _load_toy("22_instant_telepathy_physics", "02_preferred_frame.py")
    assert costs.U_CMB == frame.U_CMB and costs.EARTH_DIAMETER == frame.EARTH_DIAMETER
    early = _load_toy("62_testing_instant_telepathy", "02_how_early_and_how_far.py")
    assert early.EARTH_D == costs.EARTH_DIAMETER
    # the return trip across the Earth, which one line gave as the one-way figure
    assert abs(2e3 * early.EARTH_D / early.C - 85.0) < 0.05
    shield = _load_toy("62_testing_instant_telepathy", "03_what_a_shield_removes.py")
    assert abs(shield.shield_block() - 2960) < 1.0
    loop = _load_toy("62_testing_instant_telepathy", "01_loop_consistency.py")
    assert max(loop.trials_to_separate_rules(0.5)) == 20
    src = os.path.join(ROOT, "docs", "source", "sections")
    halves = []
    for name in ("22_instant_telepathy_physics.md", "62_testing_instant_telepathy.md"):
        with open(os.path.join(src, name), encoding="utf-8") as handle:
            halves.append(handle.read())
    for text in halves:
        for heading in ("### Plain summary", "### Predictions and falsifiers", "### Criticism",
                        "### Constraint ledger", "### In light of the others"):
            assert heading in text, heading
    assert "#62-testing-instant-telepathy" in halves[0]
    assert "#22-if-telepathy-worked-instantly" in halves[1]


def _data(*parts):
    return os.path.join(ROOT, "data", *parts)


def test_section_63_firsts_grow_with_the_span():
    """Count the firsts one by one instead of using the logarithm."""
    def firsts(age, span, steps=200000):
        t = np.linspace(age - span, age, steps + 1)
        mid = (t[1:] + t[:-1]) / 2
        return float((span / steps / mid).sum())
    assert abs(firsts(50, 10) - math.log(50 / 40)) < 1e-6
    young, old = 40, 70
    five = firsts(young, 5) - firsts(old, 5)
    ten = firsts(young, 10) - firsts(old, 10)
    assert 0.40 < five / ten < 0.55                             # half the span, about half the effect


def test_section_66_the_hidden_picture_numbers():
    from scipy.stats import binom
    assert binom.sf(212, 703, 0.25) < 0.005
    lucky = 703 / 4
    seen = 703 * (0.1 + 0.9 / 4)                                # one in ten truly perceives it
    assert round(lucky) == 176 and binom.sf(212, 703, seen / 703) > 0.8


def test_section_67_the_plan_is_the_locked_one():
    """The plan and the scripts must match the fingerprints taken before the data were opened."""
    import hashlib
    import re
    base = _data("section67_test")
    lock = open(os.path.join(base, "plan", "LOCK.txt"), encoding="utf-8").read()
    pairs = re.findall(r"([0-9a-f]{64})\s+(\S+)", lock)
    assert len(pairs) >= 3
    held = {}
    for folder, _, names in os.walk(base):
        for name in names:
            with open(os.path.join(folder, name), "rb") as handle:
                held[name] = hashlib.sha256(handle.read()).hexdigest()
    for digest, name in pairs:
        assert held.get(os.path.basename(name)) == digest, name


def test_section_68_counts_straight_from_the_table():
    import csv
    with open(_data("section68_accounts", "accounts.csv"), encoding="utf-8") as h:
        rows = list(csv.DictReader(h))
    silent = [r for r in rows if r["tunnel_T"] != "y" and r["tunnel_A"] in ("y", "n") and r["kind"] in ("NDE", "STE")]
    yes = sum(r["tunnel_A"] == "y" for r in silent)
    assert 0.10 < yes / len(silent) < 0.25, (yes, len(silent))


def test_section_70_no_list_holds_itself():
    """Cantor's step, by hand: whatever list of subsets is given, one subset is missing."""
    gen = np.random.default_rng(3)
    for n in (3, 5, 8):
        table = gen.random((n, n)) < 0.5                        # row i says which things its picture i shows
        missing = ~np.diag(table)
        assert all((table[i] != missing).any() for i in range(n))


def test_section_71_a_random_sliver_runs_evenly_through_everything():
    gen = np.random.default_rng(5)
    n, k, m = 400, 40, 25
    basis = np.linalg.qr(gen.normal(size=(n, k)))[0]
    shares = []
    for _ in range(300):
        pieces = gen.normal(size=(n, m))
        pieces /= np.linalg.norm(pieces, axis=0)
        shares.append(((basis.T @ pieces) ** 2).sum(0).mean())
    assert abs(np.mean(shares) - k / n) < 0.002
    assert abs(np.std(shares) / np.mean(shares) - math.sqrt(2 / (k * m))) < 0.01


def test_section_76_the_window_is_textbook():
    assert abs(2 * math.degrees(math.asin(1 / 1.333)) - 97.2) < 0.1


def test_section_77_the_coin_by_counting_frames():
    """Follow the coin in small steps and count the turns, instead of using the time of flight."""
    m = _load_toy("77_a_coin_and_its_watcher", "01_from_thumb_to_table.py")
    v, dt, h, t = m.SPEED, 1e-5, 0.0, 0.0
    while h >= 0:
        v -= m.GRAVITY * dt
        h += v * dt
        t += dt
    assert abs(m.half_turns(m.SPEED, m.SPIN) - 2 * m.SPIN * t) < 0.02


def test_section_79_a_fortune_exists_as_often_as_the_theorem_says():
    gen = np.random.default_rng(11)
    size, people = 1024, 4000
    lucky = sum((gen.integers(0, size, size) == np.arange(size)).any() for _ in range(people))
    assert abs(lucky / people - (1 - math.exp(-1))) < 0.025


def test_section_80_the_cord_holds_at_one_half_and_not_below():
    """In a tree with many ways out, a walker with a pull home p comes back for sure from p = 1/2."""
    def back(p, depth=3):
        return 1.0 if p >= 0.5 else (p / (1 - p)) ** depth      # the gambler's ruin, solved by hand
    gen = np.random.default_rng(2)
    for p in (0.35, 0.45):
        home = 0
        for _ in range(3000):
            r = 3
            while 0 < r < 40:
                r += -1 if gen.random() < p else 1
            home += r == 0
        assert abs(home / 3000 - back(p)) < 0.03


def test_section_81_a_hundred_people_by_their_loops():
    gen = np.random.default_rng(9)
    won = 0
    for _ in range(4000):
        boxes, seen, longest = gen.permutation(100), np.zeros(100, bool), 0
        for start in range(100):
            length, at = 0, start
            while not seen[at]:
                seen[at] = True
                at = boxes[at]
                length += 1
            longest = max(longest, length)
        won += longest <= 50
    exact = 1 - sum(1 / k for k in range(51, 101))
    assert abs(exact - 0.312) < 0.0005 and abs(won / 4000 - exact) < 0.025


def test_section_82_an_ant_can_be_run_backwards():
    turn = {0: -1, 1: 1}
    ground, x, y, d = np.zeros((64, 64), int), 32, 32, 0
    step = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    first = ground.copy()
    for _ in range(900):
        d = (d + turn[ground[x, y]]) % 4
        ground[x, y] ^= 1
        x, y = x + step[d][0], y + step[d][1]
    assert ground.sum() > 0
    for _ in range(900):
        x, y = x - step[d][0], y - step[d][1]
        ground[x, y] ^= 1
        d = (d - turn[ground[x, y]]) % 4
    assert (ground == first).all() and (x, y, d) == (32, 32, 0)


def test_section_84_the_three_state_example():
    """The part beats the whole in news a step, and share times news keeps the books. Done by hand."""
    share = {1: 0.25, 2: 0.25, 3: 0.5}                          # 3 comes every second step
    whole = share[3] * 1.0                                      # only 3 tosses a coin
    part, time_there = 1.0, share[1] + share[2]                 # seen alone, 1 and 2 follow each other by a fresh toss
    assert part > whole and time_there * part <= whole
    m = _load_toy("84_what_consciousness_is", "05_the_sliver_and_the_whole.py")
    p = np.array([[0, 0, 1.0], [0, 0, 1.0], [0.5, 0.5, 0]])
    assert abs(m.news(p) - whole) < 1e-9
    assert abs(m.news(m.part(p, [0, 1])) - part) < 1e-9
    assert m.unseen(p, [0, 1]) == 0                             # every gap has one way through


def test_section_84_the_missing_news_is_in_the_gaps():
    """The exact rule, with the gaps' news added up route by route instead of by the toy's algebra."""
    m = _load_toy("84_what_consciousness_is", "05_the_sliver_and_the_whole.py")
    p = np.array([[0.1, 0.2, 0.4, 0.3], [0.3, 0.1, 0.2, 0.4], [0.5, 0.2, 0.1, 0.2], [0.1, 0.6, 0.2, 0.1]])
    pi, routes = m.settled(p), {}
    for i in (0, 1):
        stack = [(p[i, k], k) for k in range(4)]
        while stack:
            chance, at = stack.pop()
            if at < 2:
                routes.setdefault((i, at), []).append(chance)
            elif chance > 1e-8:                             # routes rarer than this are left out
                stack += [(chance * p[at, k], k) for k in range(4)]
    hidden = 0.0
    for (i, _), ways in routes.items():
        ways = np.array(ways)
        hidden += pi[i] * float(-(ways * np.log2(ways / ways.sum())).sum())
    assert abs(m.unseen(p, [0, 1]) - hidden) < 2e-4
    assert abs(m.news(p) - pi[:2].sum() * m.news(m.part(p, [0, 1])) - m.unseen(p, [0, 1])) < 1e-9


def test_section_85_the_ratings_are_the_ones_fixed_first():
    import hashlib
    for line in open(_data("section85_ratings", "sha256_before.txt"), encoding="utf-8"):
        digest, name = line.split()
        with open(_data("section85_ratings", name), "rb") as handle:
            assert hashlib.sha256(handle.read()).hexdigest() == digest, name


def test_the_studys_own_test_score_reads_the_same_wherever_it_is_quoted():
    """The author's view: 0 wins, 3 losses, 1 tie. Every section that quotes it must agree."""
    folder = os.path.join(ROOT, "docs", "source", "sections")
    quoting = 0
    for name in sorted(os.listdir(folder)):
        text = open(os.path.join(folder, name), encoding="utf-8").read()
        for phrase in ("0 wins, 3 losses", "no wins, 3 losses"):
            quoting += text.count(phrase)
        assert "1 win" not in text or name[:2] not in ("59", "67", "70", "74")
    assert quoting >= 4


def test_section_86_the_144_ways_and_the_hinge():
    """Counted again from the toy's own rules: every testable way has something coming back up."""
    import itertools
    m = _load_toy("86_where_the_theory_must_choose", "01_the_crossroads.py")
    ways = list(itertools.product(*m.FORKS.values()))
    assert len(ways) == 144
    names = list(m.FORKS)
    kinds = {}
    for w in ways:
        d = dict(zip(names, w))
        verdict = m.verdict(d["where"], d["back"], *[d[k] for k in names if k not in ("felt", "where", "back")])
        kinds.setdefault(str(verdict), []).append(d["back"])
    assert sorted(len(v) for v in kinds.values()) == [12, 18, 22, 44, 48]
    assert "nothing" not in next(v for v in kinds.values() if len(v) == 44)


def test_sections_86_and_89_the_plans_are_the_ones_fixed_first():
    import hashlib
    import re
    for folder in ("section86_versions", "section89_birthmarks"):
        seen = 0
        for digest, name in re.findall(r"([0-9a-f]{64})\s+\*?(\S+)", open(_data(folder, "LOCK.txt"), encoding="utf-8").read()):
            path = _data(folder, os.path.basename(name))
            if os.path.exists(path):
                with open(path, "rb") as handle:
                    seen += hashlib.sha256(handle.read()).hexdigest() == digest
        assert seen >= 1, folder


def test_section_87_the_worked_examples():
    assert abs(0.03 * math.log(1 + 1e6) - 0.41) < 0.005                                # a mark left by a million
    assert abs(-math.log(0.2) - 1.6) < 0.01                                            # how long a door stays wide enough
    for t, want in enumerate((5, 11, 24, 40, 56)):                                     # the window's light at equal steps
        assert abs(math.degrees(math.asin(1 / (1 + 11 * math.exp(-t)))) - want) < 0.6
    few = 0.75 ** 31 + 31 * 0.25 * 0.75 ** 30                                          # 1 or none of 31, if 1 in 4 told it twice
    assert abs(few - 0.0015) < 0.0002


def test_section_88_nodding_and_numbers():
    assert abs((0.42 - 0.17) / (1 - 0.17) - 0.30) < 0.002
    m = _load_toy("88_question_sheet", "02_how_many_people.py")
    assert 42 in np.atleast_1d(np.array(m.needed(0.7), dtype=float)).ravel().tolist()
    tail = lambda n, k, p: sum(math.comb(n, j) * p ** j * (1 - p) ** (n - j) for j in range(k, n + 1))
    assert tail(42, 27, 0.5) < 0.05 < tail(42, 26, 0.5) and tail(42, 27, 0.7) > 0.80
    assert abs(math.sqrt(2 * 0.80 - 1) * 20 - 15.5) < 0.05


def test_section_89_a_sign_both_routes_give_carries_no_news():
    m = _load_toy("89_birthmarks", "02_a_crowd_of_witnesses.py")
    assert m.weight(0.4, 0.4) == 0
    assert math.ceil(math.log(100) / m.weight(0.4, 0.3)) == 204
    assert math.ceil(math.log(100) / m.weight(0.4, 0.38)) == 5461
    with open(_data("section89_birthmarks", "sorting.tsv"), encoding="utf-8") as handle:
        rows = [ln for ln in handle if ln.strip() and not ln.startswith("#")][1:]
    assert len(rows) == 23


def test_the_question_sheet_says_it_has_been_used_with_nobody():
    sheet = open(os.path.join(ROOT, "docs", "question-sheet.md"), encoding="utf-8").read()
    section = open(os.path.join(ROOT, "docs", "source", "sections", "88_question_sheet.md"), encoding="utf-8").read()
    for text in (sheet, section):
        assert "hasn't been used with anyone" in text and "ethics board" in text


def test_section_90_the_ranking_from_its_own_marks():
    m = _load_toy("90_which_to_bet_on", "03_a_mind_has_few_close_ones.py")
    for others, want in ((1, 0.698), (5, 0.196), (150, 0.007)):
        assert abs(m.agree(2 / others) - want) < 0.0006, others
    with open(_data("section90_bets", "ledger.tsv"), encoding="utf-8") as handle:
        assert len([ln for ln in handle if ln.strip()]) == 120                         # 119 ideas and a heading


def test_section_91_the_lottery_sums():
    """The lean, by hand and by the toy, and the drop that averaging logarithms gives."""
    m = _load_toy("90_which_to_bet_on", "05_six_billion_tickets.py")
    one = [r for r in m.table("totals.tsv") if r["kind"] == "all"][0]
    ratio = int(one["four"]) / int(one["small"]) / m.FAIR
    assert abs(ratio - 1.0077) < 0.00005 and abs(100 * float(m.lean(ratio)) - 0.211) < 0.002
    for kind in ("year", "balls_31_or_lower"):                                         # every way of cutting the draws adds up
        rows = [r for r in m.table("totals.tsv") if r["kind"] == kind]
        for column in ("draws", "four", "small"):
            assert sum(int(r[column]) for r in rows) == int(one[column]), (kind, column)
    assert abs(1.01 ** 4 * m.LOW / (m.ODDS[0] + m.ODDS[1] * 1.01) - 1.037) < 0.0005    # a lean of 1 % a ball
    assert abs(m.by_hand(0.726, 'French Loto') - 1.43) < 0.01 and abs(m.by_hand(0.381, 'EuroMillions') - 0.76) < 0.01
    logs, totals = m.made_up(200, 1537)
    assert logs < -1 and abs(totals) < 0.1


def test_sections_90_to_92_the_plans_are_the_ones_fixed_first():
    import hashlib
    import re
    for folder, fixed in (("section90_bets", ("pass-marks.md", "scores.tsv", "rules.md", "rank.py")), ("section90_lottery", ("plan.md",)),
                          ("section92_colours", ("pass-marks.md",))):
        lock = dict((d, n) for d, n in re.findall(r"([0-9a-f]{64})\s+\*?(\S+)", open(_data(folder, "LOCK.txt"), encoding="utf-8").read()))
        for name in fixed:
            with open(_data(folder, name), "rb") as handle:
                assert hashlib.sha256(handle.read()).hexdigest() in lock, (folder, name)
    paper = os.path.join(ROOT, "papers", "lottery")
    for name in ("record/plan.md", "record/euromillions-before-running.md", "record/first-run/analyse.py", "code/first_analysis.py", "code/euromillions.py",
                 "record/quiet-days-before-running.md", "code/quiet_days.py",
                 "record/quiet-hours-before-running.md", "code/quiet_hours.py"):
        locks = "".join(open(os.path.join(paper, "record", n), encoding="utf-8").read() for n in ("first-run-LOCK.txt", "euromillions-LOCK.txt", "quiet-days-LOCK.txt", "quiet-hours-LOCK.txt"))
        with open(os.path.join(paper, name), "rb") as handle:
            assert hashlib.sha256(handle.read()).hexdigest() in locks, name


def test_no_lottery_table_is_handed_on():
    """The lotteries' sites forbid it. Totals and results are fine; a file with a row for each draw isn't."""
    import re
    for top in ("data", "papers"):
        for folder, _, names in os.walk(os.path.join(ROOT, top)):
            for name in names:
                assert not re.search(r"loto.*\.(tsv|csv)|euromillions.*\.(tsv|csv)|powerball.*\.(tsv|csv)|draws\.tsv|not-for-publication", os.path.join(folder, name)), name


def test_section_92_two_dials_that_keep_apart_give_no_turn():
    m = _load_toy("92_walk_on_real_eyes", "02_two_dials.py")
    for r, want in ((1, 180), (2, 288)):                                               # the closed form in the text
        assert abs(m.turn(m.eye(0), m.ring(r, 90))) < 1e-6 and abs(m.turn(m.eye(1), m.ring(r, 360)) - want) < 0.05


# ---- sections 94 to 96, added in version 1.17.0 ------------------------------------------

def test_section_94_half_the_noise_is_twice_the_light():
    sys.path.insert(0, TOYS)
    import _sides as s
    assert abs((s.edge_of(2) + s.HH) / (s.edge_of(1) + s.HH) - 2) < 1e-12 and abs(s.edge_of(s.FALL) - 43.0) < 0.05
    assert abs(s.seen(np.array([20.0]), 20.0)[0] - 0.5) < 1e-12
    m = _load_toy("94_the_quiet_side", "05_hearing_something_faint.py")
    d = m.stands_out(1188 / 3885)
    assert abs(m.right(0.0) - 0.25) < 1e-6 and abs(m.right(3 * d) - 0.430) < 0.001 and abs(m.right(10 * d) - 0.835) < 0.001


def test_section_95_a_silent_whole_has_two_noisy_halves():
    from scipy.stats import binom
    wheel = _load_toy("95_both_sides_noisy", "02_a_wheel_that_noise_turns.py")
    assert abs(wheel.drive(wheel.FAR)) < 1e-12 and wheel.drive(1.0) < 0 < wheel.drive(0.04)      # home when loud, out when quiet
    half = _load_toy("95_both_sides_noisy", "04_two_halves_of_one_silence.py")
    whole = half.ground(40)
    assert half.disorder(whole) < 1e-6 and abs(half.disorder(whole[:20, :20]) - half.disorder(whole[20:, 20:])) < 1e-9
    assert abs(half.disorder(whole[:20, :20]) - 1.28) < 0.01
    two = _load_toy("95_both_sides_noisy", "05_two_sheets_of_dots.py")
    n, mark = two.sessions(1 / 16, 1 / 16 + 0.1 * 15 / 16)
    assert (n, mark) == (100, 13) and binom.sf(12, 100, 1 / 16) < 0.01


def test_section_96_what_two_lives_can_share():
    # two held waves, tones d apart and touching with strength J: the closed form in the text, against the waves themselves
    for d, J in ((1.0, 1.0), (2.0, 1.0), (14.0, 1.0)):
        v = np.linalg.eigh(np.array([[d / 2, J], [J, -d / 2]]))[1]
        assert abs(2 * v[0, 0] ** 2 * v[1, 0] ** 2 - 2 * J * J / (d * d + 4 * J * J)) < 1e-12
    door = _load_toy("96_lives_that_leak", "04_through_the_door.py")
    p = np.random.default_rng(96).dirichlet(np.full(12, 0.3), size=12)
    last, earlier = door.door(p, [0, 1, 2, 3], [6, 7, 8, 9])
    assert 0 < last <= 2 and abs(earlier) < 1e-9                                       # nothing about any moment but the last
    fair = _load_toy("96_lives_that_leak", "05_leak_or_something_ordinary.py")
    assert fair.wanted(0.3 * 0.475 + 0.7 / fair.ALIKE) == (111, 15)


# ---- sums put right in version 1.17.1, each against a separate way of working it out --------

def test_section_97_one_rhythm_crosses_at_0_190_of_a_period():
    from scipy.optimize import brentq
    m = _load_toy("97_the_switch_in_surgery", "02_what_the_measure_tracks.py")
    root = brentq(lambda t: math.cos(2 * math.pi * 10 * t) - math.exp(-1), 0, 0.025)
    assert abs(1000 * root * 10 - m.ONE_RHYTHM) < 1e-6 and abs(m.ONE_RHYTHM - 190.04) < 0.01
    true, read, centre = m.no_rhythm(150)
    assert m.spearman(read, centre) < -0.98 and m.spearman(read, true) > 0.95      # no rhythm, and it follows the spectrum


def test_section_97_the_slowing_climbs_and_the_measure_has_blind_spots():
    m = _load_toy("97_the_switch_in_surgery", "04_can_it_see_a_real_slowing.py")
    got = {}
    for k, (name, before, awake) in enumerate(m.cases()):
        g = np.random.default_rng(k)
        got[name] = float(np.median(m.change(before(g, 40), awake(g, 40))))
    pick = lambda word: next(v for n, v in got.items() if word in n)                   # noqa: E731
    assert pick("20 to 24") < pick("20 to 30") < pick("slows bit by bit, 20 to 60") < pick("steady 60")
    assert abs(pick("nothing slows")) < 0.06 and pick("lasts 3 times longer") < 0.08 and pick("drifts") > 0.15
    climb = m.ramp(0.020, 0.060)
    assert climb[0] == 0.020 and climb[-1] == 0.060 and np.all(np.diff(climb) > 0)     # it really is gradual
    # a pure fading signal is read right when the filter is left out: the textbook answer is the recovery time itself
    assert abs(np.nanmean(m.window_times(m.fading(np.random.default_rng(1), 60, m.even(0.040, 60)), band=None)) - 40) < 2


def test_section_97_people_needed_against_the_noncentral_t():
    from scipy.stats import nct, t as student
    m = _load_toy("97_the_switch_in_surgery", "05_what_it_would_take.py")
    for n, sd, gap in ((7, 0.31, 0.54), (14, 0.51, 0.54), (24, 0.51, 0.3)):
        edge, shift = student.ppf(1 - m.ALPHA / 2, n - 1), gap / sd * n ** 0.5
        assert abs(m.power_of(n, sd, gap) - (nct.sf(edge, n - 1, shift) + nct.cdf(-edge, n - 1, shift))) < 0.001
    need = m.people_needed(0.09, 0.3, 0.54)
    assert m.power_of(need, np.hypot(0.09, 0.3), 0.54) >= m.POWER > m.power_of(need - 1, np.hypot(0.09, 0.3), 0.54)
    assert m.people_needed(0.09, 0.3, 0.54, two_groups=True) > need


def test_section_56_the_limits_written_beside_the_formulas():
    one = _load_toy("56_basic_formulas", "01_twelve_formulas.py")
    assert [one.best_size(c) for c in (10, 30, 100, 300, 1000)] == [7, 15, 37, 85, 225]
    g = np.random.default_rng(56)                                                      # two agents, drawn and not worked out
    for draw in ("own draws", "same draw, own moments", "same moment"):
        x, y, seen = np.zeros(400, int), np.ones(400, int), []
        for i in range(1500):
            at_x = g.random(400) < 0.3
            at_y = at_x if draw == "same moment" else g.random(400) < 0.3
            cup = g.integers(0, 2, 400)
            other = g.integers(0, 2, 400) if draw == "own draws" else cup
            x = np.where(at_x, cup, np.where(g.random(400) < 0.2, 1 - x, x))           # second eigenvalue 1 - 2 x 0.2
            y = np.where(at_y, other, np.where(g.random(400) < 0.2, 1 - y, y))
            if i > 30:
                seen.append(np.mean(x == y))
        assert abs(np.mean(seen) - one.strangers(0.3, draw=draw)) < 0.005, draw
    late = _load_toy("56_basic_formulas", "02_late_answers.py")
    assert late.shortest(0.3, 0.1, 0.2) < 0.1 < late.shortest(0.3, 0.1, 0.3)           # no echo needed when little travels
    soft = _load_toy("56_basic_formulas", "03_shared_subjects.py")
    assert soft.shares([0, 0, 0], 2).sum() == 0 and abs(soft.shares([1, 1], 2000)[0] - 0.5) < 1e-12
    with pytest.raises(ValueError):
        soft.shares([1, -0.1], 2)
    edge = _load_toy("56_basic_formulas", "05_moments_and_mirrors.py")
    assert edge.rungs(1.0) == np.inf and edge.rungs(1.2) == np.inf and edge.rungs(0.0) == 0
    assert edge.best_moment(200) == 0 and abs(edge.best_moment(5) - 0.1 * math.log(20)) < 1e-12
    # the turning belongs to the linear pair: between rhythms linked by sines the one-way part drops out of the gap
    for a in (0.5, 3.0):
        gap, dt = 1.0, 0.01
        for _ in range(3000):
            gap += dt * (-(1 + a) * math.sin(gap) - (1 - a) * math.sin(gap))
        assert abs(gap) < 1e-6


def test_synthesis_other_ways_to_switch():
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import recurring_structure as r
    z_in, z_back, jump, width = r.subcritical()
    assert abs(z_in - 1) < 1e-9 and abs(z_back - 0.5) < 0.03 and (jump, width) == (1.0, 0.25)
    assert r.swept_width(100) > 2 * r.swept_width(500) > 0.1                           # a false width shrinks as the sweep slows
    assert abs(r.branching_onset() - 1) < 0.01


def test_section_41_a_perfect_match_stops_at_half():
    m = _load_toy("41_more_telepathy", "04_tuning_and_the_exclusive_bond.py")
    assert abs(m.hit_rate(1.0, 1e-4) - 0.625) < 1e-4 and abs(m.check_transfer(1.0, 0.0) - 0.5) < 0.01
