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
