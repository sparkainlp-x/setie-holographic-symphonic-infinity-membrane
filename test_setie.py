# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""SETIE tests. Toy/metaphor only."""
import numpy as np
from setie import (arm, crystallize_event, distribution_stats, melody,
                   run, shape_metrics, level_pattern)


def test_observer_exact_null():
    a, b = run(11), run(11, observer=True)
    assert a["crystallized"] == b["crystallized"]
    assert b["observed_steps"] == 30


def test_no_carriers_no_event():
    r = run(12, f=0)
    assert r["event"] is False and r["crystallized"] < 0.05


def test_event_definition():
    assert crystallize_event([0.1, 0.6, 0.6, 0.1]) == (True, 2)
    assert crystallize_event([0.6, 0.1, 0.6]) == (False, None)


def test_knowing_matters():
    s = range(3000, 3016)
    assert arm(s)["crystallized"] > arm(s, knowing=False)["crystallized"] + 0.2


def test_gated_beats_open():
    s = range(3000, 3016)
    assert arm(s)["crystallized"] > arm(s, portal_mode="open")["crystallized"] + 0.1


def test_shared_beats_proxy_ordered_wrong():
    s = range(3000, 3016)
    full, proxy = arm(s), arm(s, reward="proxy")
    assert full["crystallized"] > proxy["crystallized"] + 0.2
    assert proxy["order"] > full["order"]


def test_static_beats_schedule_scaffold():
    s = range(3000, 3016)
    assert arm(s, schedule="static")["crystallized"] >= arm(s)["crystallized"]


def test_geometry_scale_matched():
    s = range(3000, 3032)
    assert arm(s, level="insect")["crystallized"] > \
        arm(s, level="insect", geometry="euclid")["crystallized"]
    assert arm(s, geometry="euclid")["crystallized"] >= arm(s)["crystallized"]


def test_avatar_lock_holds():
    s = range(3000, 3016)
    locked = arm(s, remove_after=True)
    unlocked = arm(s, avatar_lock=False, remove_after=True)
    assert locked["post_final"] > unlocked["post_final"] + 0.05


def test_levels_shape():
    assert shape_metrics(level_pattern("insect"))["boundary"] > \
        shape_metrics(level_pattern("rock"))["boundary"]
    assert shape_metrics(level_pattern("plant"))["reflection_corr"] == -1.0


def test_melody_and_band():
    m = melody([0.0, 0.3, 0.6, 0.9])
    assert m["unique_notes"] >= 3 and m["final_note"] >= 9
    d = distribution_stats([0.45, 0.46, 0.47, 0.48])
    assert d["sd"] < 0.02 and np.isfinite(d["bimodality_coefficient"])


def test_reproducible():
    assert run(99)["crystallized"] == run(99)["crystallized"]
    assert np.isfinite(run(99)["x"]).all()


def test_edge_guards_outside_review():
    from setie import entropy_metrics, gene_fitness
    # sign tie: zeros neither source nor wrong
    e = entropy_metrics(np.zeros((2, 2)), np.ones((2, 2)))
    assert e["sign_tie_frac"] == 1.0 and e["wrong_overlap"] == 0.0
    # zero dose guard: fitness finite
    fit, _ = gene_fitness((0.0, 0.0, 0.0, 0.0), range(4000, 4004))
    assert np.isfinite(fit)
    # observer external: non-carriers still move (not strict freeze)
    r = run(21, observer=True)
    assert r["crystallized"] > 0.3
    # carrier-only self-knowing + bounded broadcast norm
    assert 0.0 <= r["self_knowing_carriers"] <= 1.0
    assert r["broadcast_norm"] <= 1.5


def test_vibration_higher_state():
    s = range(3000, 3016)
    base, vib = arm(s), arm(s, inertia=2.0)
    assert vib["crystallized"] > base["crystallized"] + 0.05
    assert vib["higher_state"] > base["higher_state"] + 0.1
    assert vib["censored_latency"] < base["censored_latency"] - 5


def test_vibration_inverted_u_and_flood():
    s = range(3000, 3016)
    assert arm(s, inertia=2.0)["crystallized"] > \
        arm(s, inertia=4.0)["crystallized"] + 0.05
    assert arm(s, vib_amp=1.5, vib_freq=0.03,
               vib_damping=0.2)["crystallized"] > \
        arm(s, vib_amp=1.5, vib_freq=0.03)["crystallized"] + 0.1


def test_vibration_controls():
    a = run(31, inertia=2.0, vib_amp=1.5, vib_freq=0.25)
    b = run(31, inertia=2.0, vib_amp=1.5, vib_freq=0.25,
            observer=True)
    assert a["crystallized"] == b["crystallized"]
    assert run(32, f=0, inertia=2.0, vib_amp=1.5,
               vib_freq=0.25)["event"] is False


def test_entanglement_classical_bound_no_signaling():
    from entanglement import entanglement_arm
    a = entanglement_arm(range(8000, 8016))
    assert a["corr_same"] <= -0.98
    assert abs(a["corr_independent"]) <= 0.05
    assert 1.9 <= abs(a["chsh"]) <= 2.05
    assert -0.56 <= a["corr_45"] <= -0.44
    assert a["marginal_shift"] <= 0.02


def test_entanglement_loopholes_and_projection():
    from entanglement import entanglement_arm
    a = entanglement_arm(range(8000, 8016))
    assert abs(a["chsh_postselected"]) >= 3.5
    assert a["postselect_keep"] <= 0.35
    assert abs(a["chsh_setting_dependent"]) >= 3.5
    assert a["fidelity_f22"] >= 0.58 and a["fidelity_f0"] <= 0.52
    assert a["latent_unchanged"] == 1.0
    assert abs(a["corr_swap_no_comm"]) <= 0.05
    assert abs(a["corr_swap_comm"]) >= 0.9


def test_hexagon_geometry_and_junctions():
    from setie import JUNCTION_DEGREE, arm
    assert JUNCTION_DEGREE == {"cross": 4, "hex": 6, "euclid": 12}
    s = range(3000, 3016)
    assert abs(arm(s, geometry="hex")["crystallized"]
               - arm(s)["crystallized"]) <= 0.03
    assert arm(s, geometry="hex", layout="junction")["crystallized"] \
        > arm(s, geometry="hex")["crystallized"] + 0.03


def test_superposition_and_junction_pairs():
    from hexagons import superposition_metrics
    m = superposition_metrics(42)
    assert m["overlap_dominant"] >= 0.95
    assert m["tie_fraction_equal"] >= 0.4
    assert abs(m["sample_freq_w08"] - 0.8) <= 0.03
    assert m["junction_pair_corr"] <= -0.98
    assert abs(m["nonjunction_corr"]) <= 0.05
    assert m["junction_marginal_shift"] <= 0.02


def test_v080_observer_bit_identical():
    for s in range(3100000, 3100008):
        a = run(s, geometry="hex", inertia=2.0)
        b = run(s, geometry="hex", inertia=2.0, observer=True)
        assert np.array_equal(a["x"], b["x"])
    assert run(3100000, f=0, observer=True)["event"] is False


def test_v080_dose_matched_and_permutation_guards():
    from setie import SCHEDULES
    assert sum(SCHEDULES["champion"][1]) == sum(SCHEDULES["dose_null"][1])
    r = run(3100001, geometry="hex", inertia=2.0, permute_target=True)
    assert r["target_marginals_preserved"] is True
    assert r["crystallized"] <= 0.60
    s = range(3100000, 3100016)
    base = arm(s, geometry="hex", inertia=2.0)
    assert base["crystallized"] > arm(
        s, geometry="hex", inertia=2.0,
        schedule="dose_null")["crystallized"] + 0.1
    assert base["crystallized"] > arm(
        s, geometry="hex", inertia=2.0,
        layout="clustered")["crystallized"] + 0.15


def test_v080_chsh_exact_guard():
    from entanglement import entanglement_arm
    a = entanglement_arm(range(3100000, 3100032))
    assert a["chsh_exact"] == 2.0
    assert a["chsh_se_mc"] > 0
    assert a["chsh_excess_over_exact"] <= 3.0 * a["chsh_se_mc"]
    assert a["chsh_excess_is_mc_noise"] is True


def test_rev4_wrong_overlap_sign_guard():
    """Rev3 critique: wrong_overlap guard is signs != 0, not != 6.

    Hand-computed case with source, wrong and exact-zero sites:
    zeros are neither source nor wrong, and the three fractions
    partition the sites exactly.
    """
    from setie import entropy_metrics
    x = np.array([[1.0, -1.0, 0.0], [-2.0, 3.0, 0.0]])
    h = np.array([[1.0, 1.0, 1.0], [-1.0, -1.0, -1.0]])
    e = entropy_metrics(x, h)
    # signs [[+,-,0],[-,+,0]] vs h [[+,+,+],[-,-,-]]:
    # source at (0,0),(1,0); wrong at (0,1),(1,1); ties (0,2),(1,2)
    assert e["source_overlap"] == 2 / 6
    assert e["wrong_overlap"] == 2 / 6
    assert e["sign_tie_frac"] == 2 / 6
    assert e["source_overlap"] + e["wrong_overlap"] \
        + e["sign_tie_frac"] == 1.0


def test_rev4_common_mode_sign_no_divergence():
    """Field term is -4*c_res*h: resistance pushes against target.

    Executes the excerpt's field sign end to end: raising c_res
    must move the state away from h (lower crystallized, lower
    source overlap), and the deprecated c= alias must match c_res=.
    """
    from setie import common_mode_term
    h = np.array([[1.0, -1.0]])
    assert np.array_equal(common_mode_term(0.05, h),
                          np.array([[-0.2, 0.2]]))
    lo = run(123, c_res=0.0)
    hi = run(123, c_res=0.20)
    assert hi["crystallized"] < lo["crystallized"]
    assert hi["source_overlap"] < lo["source_overlap"]
    assert run(123, c=0.20)["crystallized"] == hi["crystallized"]


def test_rev4_u_age_indexing():
    """age=0 is current buffer, age=1 previous, age>t zero prehistory."""
    from setie import aged_broadcast
    # u_hist[0]=zero prehistory, then u(0), u(1), u(2) appended
    hist = [np.zeros(1), np.array([10.0]), np.array([11.0]),
            np.array([12.0])]  # current step t=2, len = t+2
    assert aged_broadcast(hist, 0)[0] == 12.0   # u(t)
    assert aged_broadcast(hist, 1)[0] == 11.0   # u(t-1)
    assert aged_broadcast(hist, 2)[0] == 10.0   # u(t-2)
    assert aged_broadcast(hist, 3)[0] == 0.0    # prehistory
    assert aged_broadcast(hist, 99)[0] == 0.0   # clamped
    # end to end: aged broadcast still runs and differs from age=0
    assert run(123, age=8)["crystallized"] != run(123)["crystallized"]


def test_rev4_excerpt_matches_source():
    """Appendix B excerpt lines exist verbatim in setie.py (no drift).

    Guards the exact lines the Rev3 critique flagged via PDF OCR:
    signs != 0 (not 6), common_mode_term(c_res, h) with its
    negative sign, and aged_broadcast(u_hist, age).
    """
    import pathlib
    src = pathlib.Path(__file__).with_name("setie.py").read_text()
    assert "(signs == -np.sign(h)) & (signs != 0)" in src
    assert "signs != 6" not in src
    assert "return -4.0 * c_res * h" in src
    assert "u_age = aged_broadcast(u_hist, age)" in src


def test_v090_collision_observer_and_carriers():
    from collision import collision_arm, collision_run
    diff = max(float(np.max(np.abs(
        collision_run(s)["x"]
        - collision_run(s, observer=True)["x"])))
        for s in range(4300000, 4300016))
    assert diff == 0.0
    a = collision_arm(range(4300000, 4300032))
    f0 = collision_arm(range(4300000, 4300032), f=0.0)
    assert a["pre_cold"] - a["pre_hot"] >= 0.30
    assert f0["event"] == 0 and f0["crystallized"] <= 0.15


def test_v100_spin_resonance_cancellation():
    from collision import collision_arm, collision_run
    seeds = range(4300000, 4300048)
    match = collision_arm(seeds, spin_cold=0.3, spin_hot=0.3)
    opp = collision_arm(seeds, spin_cold=0.3, spin_hot=-0.3)
    assert match["spin_factor_mean"] == 1.0
    assert abs(opp["spin_factor_mean"]) <= 0.10
    assert match["crystallized"] >= opp["crystallized"] + 0.02
    assert match["interface_debris"] <= opp["interface_debris"] - 0.03
    sym = max(float(np.max(np.abs(
        collision_run(s, spin_cold=0.3, spin_hot=-0.3)["x"]
        - collision_run(s, spin_cold=-0.3, spin_hot=0.3)["x"])))
        for s in range(4300000, 4300016))
    assert sym == 0.0


def test_v100_cooling_and_proxy_trap():
    from collision import collision_arm
    seeds = range(4300000, 4300048)
    base = collision_arm(seeds)
    cool = collision_arm(seeds, cooling=True)
    proxy = collision_arm(seeds, reward="proxy")
    assert cool["cryst_hot"] >= base["cryst_hot"] + 0.30
    assert base["balanced"] >= proxy["balanced"] + 0.08
    assert proxy["cryst_cold"] >= 0.95


def test_v110_ledger_exact_not_conserved():
    from collision import collision_arm
    a = collision_arm(range(4500000, 4500032),
                      spin_cold=0.3, spin_hot=-0.3)
    # exact accounting, machine-precision residual, periodic
    # boundary leak ~0, but energy explicitly NOT conserved
    assert a["ledger_energy_residual_max"] <= 1e-12
    assert a["ledger_momentum_residual_max"] <= 1e-12
    assert a["boundary_leak_max"] <= 1e-12
    assert abs(a["energy_delta"]) >= 0.03
    assert a["noise_work"] >= 0.30 and a["det_work"] <= -0.30
    # HF probe injection is ledgered too
    p = collision_arm(range(4500000, 4500032), cooling=True,
                      hf_probe_amp=0.8)
    assert p["ledger_energy_residual_max"] <= 1e-12
    assert p["checker_amp_hot"] >= 0.08


def test_v110_grid_dt_gap_persists():
    from collision import collision_arm
    seeds = range(4500000, 4500048)
    for kw in ({"n": 30, "layout": "junction_dose"},
               {"substeps": 2},
               {"substeps": 2, "inertia_dt_scale": False}):
        m = collision_arm(seeds, spin_cold=0.3, spin_hot=0.3, **kw)
        o = collision_arm(seeds, spin_cold=0.3, spin_hot=-0.3, **kw)
        assert m["crystallized"] >= o["crystallized"] + 0.01
        assert o["interface_debris"] >= m["interface_debris"] + 0.03


def test_v110_latency_vs_coupling_and_spin_controls():
    from collision import collision_arm, collision_run
    # observer telemetry latency: state bit-identical at any lag
    for lat in (1, 3, 10):
        diff = max(float(np.max(np.abs(
            collision_run(s, observer=True, observer_latency=lat)["x"]
            - collision_run(s)["x"]))) for s in range(4500000, 4500016))
        assert diff == 0.0
    seeds = range(4500000, 4500048)
    opp = collision_arm(seeds, spin_cold=0.3, spin_hot=-0.3)
    const_mean = collision_arm(seeds, spin_cold=0.3, spin_hot=-0.3,
                               spin_mode="constant_mean")
    # debris mostly weak mean coupling; shear oscillation-specific
    assert const_mean["interface_debris"] >= opp["interface_debris"] - 0.01
    assert const_mean["shear_grad"] <= opp["shear_grad"] - 0.03
    # coupling gain moves debris more than coupling delay
    g75 = collision_arm(seeds, spin_cold=0.3, spin_hot=0.3,
                        portal_gain=0.75)
    g300 = collision_arm(seeds, spin_cold=0.3, spin_hot=0.3,
                         portal_gain=3.0)
    match = collision_arm(seeds, spin_cold=0.3, spin_hot=0.3)
    delay5 = collision_arm(seeds, spin_cold=0.3, spin_hot=0.3,
                           portal_delay=5)
    assert (g75["interface_debris"] - g300["interface_debris"]
            > abs(delay5["interface_debris"]
                  - match["interface_debris"]))


def test_v120_network_beats_isolated_observer():
    from network import network_arm, network_run
    seeds = range(4700000, 4700048)
    ring = network_arm(seeds, topology="ring", portals=0.30)
    iso = network_arm(seeds, topology="isolated", portals=0.30)
    assert ring["crystallized"] >= iso["crystallized"] + 0.04
    diff = max(float(np.max(np.abs(
        network_run(s, observer=True, portals=0.30)["x"]
        - network_run(s, portals=0.30)["x"])))
        for s in range(4700000, 4700016))
    assert diff == 0.0
    assert network_arm(seeds, topology="ring", layout="none",
                       portals=0.30)["event"] == 0.0


def test_v120_smalltown_inclusion_and_resilience():
    from network import network_arm
    seeds = range(4700000, 4700048)
    incl = network_arm(seeds, topology="ring", smalltown_sigma=0.20,
                       portals=0.30)
    excl = network_arm(seeds, topology="smalltown_excluded",
                       smalltown_sigma=0.20, portals=0.30)
    boost = network_arm(seeds, topology="ring", smalltown_sigma=0.20,
                        carrier_boost_node=5, portals=0.30)
    assert incl["smalltown"] >= excl["smalltown"] + 0.02
    assert boost["smalltown"] >= incl["smalltown"] + 0.04
    star_fail = network_arm(seeds, topology="star", fail_node=0,
                            fail_step=5, portals=0.30)
    mesh_fail = network_arm(seeds, topology="mesh", fail_node=0,
                            fail_step=5, portals=0.30)
    assert mesh_fail["crystallized"] >= star_fail["crystallized"] + 0.03


def test_v130_locality_and_bigger_single_honest():
    from network import network_arm
    seeds = range(4900000, 4900048)
    ring = network_arm(seeds, topology="ring", portals=0.30)
    glob = network_arm(seeds, topology="ring", routing="global",
                       portals=0.30)
    mesh = network_arm(seeds, topology="mesh", portals=0.30)
    big = network_arm(seeds, topology="isolated", k=1, n=49)
    # locality sufficient; bigger single wins simple pattern (FAIL kept)
    assert abs(glob["crystallized"] - ring["crystallized"]) <= 0.01
    assert abs(glob["crystallized"] - mesh["crystallized"]) <= 0.01
    assert big["crystallized"] >= ring["crystallized"] + 0.10


def test_v140_periodic_degree_normalization():
    """Contract: cross/hex/euclid degrees 4/6/12, periodic wrap."""
    from setie import cross_mean, euclid_mean, hex_mean
    rng = np.random.default_rng(20261219)
    x = rng.standard_normal((4, 20, 20))
    for fn, deg in [(cross_mean, 4), (hex_mean, 6),
                    (euclid_mean, 12)]:
        assert np.allclose(fn(np.full((4, 20, 20), 0.37)), 0.37)
        assert abs(fn(x).sum() - x.sum()) < 1e-9  # mass preserved
        imp = np.zeros((1, 20, 20)); imp[0, 10, 10] = 1.0
        out = fn(imp)
        assert np.allclose(sorted(out[out > 0].ravel()),
                           [1.0 / deg] * deg)
        corner = np.zeros((1, 20, 20)); corner[0, 0, 0] = 1.0
        cout = fn(corner)  # wraps: still deg neighbours, mass 1
        assert int((cout > 0).sum()) == deg
        assert abs(cout.sum() - 1.0) < 1e-12


def test_v140_aged_broadcast_contract():
    from setie import aged_broadcast
    hist = [np.zeros(1), np.array([10.0]), np.array([11.0])]
    assert aged_broadcast(hist, 0) is hist[2]   # current u(t)
    assert aged_broadcast(hist, 1) is hist[1]   # previous u(t-1)
    assert aged_broadcast(hist, 99) is hist[0]  # zero prehistory


def test_v140_knowing_false_zeroes_broadcast():
    """Invariant: knowing=False -> g(t) exactly 0, G/vib-proof."""
    from setie import broadcast_term
    u = np.random.default_rng(1).standard_normal((4, 20, 20))
    assert broadcast_term(u, 0.11, knowing=False, G=100.0,
                          vib_gain=10.0) == 0.0
    assert np.allclose(broadcast_term(u, 0.11, G=3.0), 0.33 * u)
    base = dict(geometry="hex", inertia=2.0, knowing=False)
    assert np.array_equal(
        run(5100000, G=100.0, vib_amp=10.0, **base)["x"],
        run(5100000, G=0.0, **base)["x"])


def test_v140_c_res_sign_and_cryst_proximity():
    from setie import city_patterns, common_mode_term, cryst_of
    h = city_patterns()
    assert np.dot(common_mode_term(0.05, h).ravel(), h.ravel()) < 0
    s = range(5100000, 5100016)
    assert arm(s, geometry="hex", inertia=2.0,
               c_res=0.30)["crystallized"] < \
        arm(s, geometry="hex", inertia=2.0)["crystallized"]
    # proximity, not sign: far sign-agreeing site does not count
    assert cryst_of(np.array([0.81, 0.10, -0.85, 0.79]),
                    np.ones(4)) == 0.25
    r = run(5100000, geometry="hex", inertia=2.0)
    assert abs(r["crystallized"] - cryst_of(r["x"], h)) < 1e-15


def test_v140_regression_locks_m8000_v08_schema():
    """Regression lock: M=8000, v0.8 results schema, event gate."""
    import json
    import pathlib
    from entanglement import M, entanglement_arm
    from setie import EVENT_THETA
    assert M == 8000 and EVENT_THETA == 0.55
    e = entanglement_arm(range(5100000, 5100008))
    assert e["n_seeds"] == 8 and e["chsh_exact"] == 2.0
    assert len(e["chsh_terms"]) == 4
    doc = json.loads(pathlib.Path(__file__).with_name(
        "results_v0.8.0.json").read_text())
    assert set(doc) == {"primary", "robustness"}
    for split in doc.values():
        assert split["passed"] == split["total"] == 13
        assert len(split["claims"]) == 13
        assert all(split["claims"].values())
        assert split["observer_maxdiff"] == 0.0
        assert split["chsh"]["chsh_exact"] == 2.0
        assert split["chsh"]["chsh_excess_is_mc_noise"] is True
        assert split["chsh"]["n_seeds"] == 192
        assert len(split["arms"]) == 16
        assert len(split["contrasts"]) == 9
    # latency = 1-indexed step where the sustained run started
    assert crystallize_event([0.55, 0.55]) == (True, 1)
    assert crystallize_event([0.54, 0.55, 0.54, 0.55]) == (False, None)


def test_v140_broadcast_diffusion_vs_geometry_sensitivity():
    """Cross diffusion is the default; sensitivity is bounded."""
    s = range(5100000, 5100048)
    assert np.array_equal(
        run(5100000, geometry="hex", inertia=2.0)["x"],
        run(5100000, geometry="hex", inertia=2.0,
            broadcast_geometry="cross")["x"])
    for local in ("locality", "hex", "euclid"):
        vals = [arm(s, geometry=local, inertia=2.0,
                    broadcast_geometry=b)["crystallized"]
                for b in ("cross", "hex", "euclid")]
        assert max(vals) - min(vals) <= 0.15
    cross = [arm(s, geometry=local, inertia=2.0)["crystallized"]
             for local in ("locality", "hex", "euclid")]
    assert max(cross) - min(cross) <= 0.15


def test_v140_post_tanh_noise_invariant():
    """Noise after tanh: |x| can exceed 1; pre-tanh cannot."""
    base = dict(geometry="hex", inertia=2.0)
    assert np.array_equal(
        run(5100000, **base)["x"],
        run(5100000, noise_placement="post_tanh", **base)["x"])
    post = [run(s, sigma=0.30, **base) for s in range(5100000, 5100016)]
    pre = [run(s, sigma=0.30, noise_placement="pre_tanh", **base)
           for s in range(5100000, 5100016)]
    assert np.mean([np.mean(np.abs(r["x"]) > 1.0)
                    for r in post]) > 0.01
    assert all(np.max(np.abs(r["x"])) <= 1.0 for r in pre)
    assert np.max(np.abs(run(5100000, sigma=0.0, **base)["x"])) <= 1.0
    # placement is a small effect at canonical sigma, huge at flood
    s = range(5100000, 5100048)
    assert abs(arm(s, sigma=0.03, **base)["crystallized"]
               - arm(s, sigma=0.03, noise_placement="pre_tanh",
                     **base)["crystallized"]) <= 0.03


def test_v140_invalid_audit_parameters_raise():
    import pytest
    with pytest.raises(ValueError):
        run(1, broadcast_geometry="triangle")
    with pytest.raises(ValueError):
        run(1, noise_placement="sideways")
