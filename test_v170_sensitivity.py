# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Guard tests: v0.17 sensitivity results vs frozen prereg bars.

Recomputes S1-S8 from results_v0.17.0.json cell medians/event
rates/observer diffs and checks the recorded claims match, FAILs
included. Classical toy only.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).parent
DOC = json.loads((ROOT / "results_v0.17.0.json").read_text(encoding="utf-8"))
PREREG = (ROOT / "prereg_v0.17.0.md").read_text(encoding="utf-8")


def cell(split, sigma=0.03, rho=0.50, c_res=0.050):
    return DOC["cells"][split][
        f"sigma={sigma:.2f}|rho={rho:.2f}|c_res={c_res:.3f}"]


def med(split, **kw):
    return cell(split, **kw)["median_cryst"]


def test_grid_and_seeds_frozen():
    assert DOC["grid"]["cells"] == 210
    assert DOC["grid"]["sigma"] == [0.0, 0.01, 0.03, 0.06, 0.10, 0.20, 0.30]
    assert DOC["grid"]["rho"] == [0.0, 0.25, 0.5, 0.75, 0.9, 1.0]
    assert DOC["grid"]["c_res"] == [0.0, 0.025, 0.05, 0.1, 0.2]
    assert DOC["grid"]["baseline"] == {"geometry": "hex", "inertia": 2.0}
    assert DOC["seeds"]["n_per_split"] == 96
    assert "8100000" in PREREG and "8200000" in PREREG
    for split in ("primary", "robustness"):
        assert len(DOC["cells"][split]) == 210
        assert all(c["n"] == 96 and len(c["cryst_per_seed"]) == 96
                   for c in DOC["cells"][split].values())


def test_claims_recompute_from_cells():
    splits = ("primary", "robustness")
    s4 = {}
    for sp in splits:
        m = [med(sp, c_res=0.000), med(sp), med(sp, c_res=0.200)]
        inv = [m[i + 1] - m[i] for i in range(2) if m[i + 1] - m[i] > 0]
        s4[sp] = len(inv) <= 1 and all(v <= 0.01 for v in inv)
    expect = {
        "S1_noise_degradation": all(
            med(sp, sigma=0.30) <= med(sp) - 0.25 for sp in splits),
        "S2_noise_plateau": all(
            abs(med(sp, sigma=0.01) - med(sp)) <= 0.05 for sp in splits),
        "S3_correlation_erosion": all(
            med(sp, rho=1.00) <= med(sp, rho=0.00) - 0.03 for sp in splits),
        "S4_resistance_erosion": all(s4.values()),
        "S5_interaction": all(
            DOC["detail"][sp]["s5_drop_rho100_medians"]
            >= DOC["detail"][sp]["s5_drop_rho000_medians"] - 0.02
            for sp in splits),
        "S6_event_survival": all(
            cell(sp)["event_rate"] >= 0.90
            and cell(sp, sigma=0.30)["event_rate"] <= 0.10 for sp in splits),
        "S7_observer_invariant": all(
            DOC["detail"][sp]["observer_global_max_abs_diff"] == 0.0
            for sp in splits),
        "S8_horizon": all(
            abs(DOC["detail"][sp]["s8_median_drift"]) <= 0.05
            for sp in splits),
    }
    assert DOC["claims"] == expect
    assert DOC["passed"] == sum(expect.values())
    assert DOC["total"] == 8


def test_observer_invariant_every_cell():
    for split in ("primary", "robustness"):
        assert all(c["observer_max_abs_diff"] == 0.0
                   for c in DOC["cells"][split].values())


def test_headline_deltas_have_ci_and_n():
    for split in ("primary", "robustness"):
        for name, con in DOC["contrasts"][split].items():
            if "median_paired_delta" in con:
                assert con["n"] == 96, name
                lo, hi = con["median_paired_delta_ci95"]
                assert lo <= con["median_paired_delta"] <= hi, name
