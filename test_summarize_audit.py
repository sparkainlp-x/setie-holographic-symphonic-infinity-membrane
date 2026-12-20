# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Tests for summarize_audit: pairing, fail-closed, claim ceiling."""
import json
import math

from summarize_audit import emit_records, summarize_records


def rec(seed, full=0.8, **kw):
    r = {"seed": seed, "full_cryst": full, "c1_observer_diff": 0.0,
         "c2_cryst": 0.4, "c3_cryst": 0.4,
         "ablations": {"A1_no_carrier_iso": 0.1, "A2_no_inertia": 0.7,
                       "A3_no_portals": 0.7, "A4_uniform_sched": 0.6},
         "ood_score": 0.3, "noise_plateau_frac": 0.5,
         "post_t30_drift": 0.01}
    r.update(kw)
    return r


def test_pairing_misalignment_bug_fixed():
    # Ablation missing from record 0 only: the pasted draft paired
    # full[0] with record 1's ablation. Correct pairs: seeds 1,2.
    rs = [rec(0, full=0.0), rec(1, full=1.0), rec(2, full=1.0)]
    del rs[0]["ablations"]["A4_uniform_sched"]
    for r in rs[1:]:
        r["ablations"]["A4_uniform_sched"] = 0.0
    out = summarize_records(rs, n_boot=200)
    a4 = [a for a in out["ablations"]
          if a["id"] == "A4_uniform_sched"][0]
    assert a4["n"] == 2
    assert a4["full_minus_ablation"]["delta_median"] == 1.0
    assert not out["valid"]  # missing field still fails closed


def test_missing_keys_fail_closed_no_nan():
    out = summarize_records([{"seed": 1}, {"seed": 1},
                             {"full_cryst": float("nan")}, "junk"],
                            n_boot=50)
    assert not out["valid"] and out["errors"]
    assert out["controls"]["C1_observer_diff_measured_max"] is None
    assert not out["controls"]["C1_exact_null_claim_allowed"]
    json.dumps(out, allow_nan=False)  # valid JSON, no NaN


def test_c1_measured_not_asserted():
    rs = [rec(i) for i in range(40)]
    rs[3]["c1_observer_diff"] = 0.25
    out = summarize_records(rs, n_boot=200)
    assert out["controls"]["C1_observer_diff_measured_max"] == 0.25
    assert not out["controls"]["C1_exact_null_claim_allowed"]


def test_claim_ceiling_n_and_ci():
    small = summarize_records([rec(i) for i in range(10)], n_boot=200)
    assert not small["controls"]["C2_dose_matched"][
        "superiority_claim_allowed"]  # n < 30 despite big delta
    big = summarize_records([rec(i) for i in range(40)], n_boot=200)
    assert big["controls"]["C2_dose_matched"][
        "superiority_claim_allowed"]
    null = summarize_records([rec(i, c2_cryst=0.8) for i in range(40)],
                             n_boot=200)
    c2 = null["controls"]["C2_dose_matched"]
    assert not c2["superiority_claim_allowed"]
    assert c2["published_as"] == "null_or_equivalence_not_superiority"


def test_horizon_classification():
    bounded = summarize_records([rec(i) for i in range(5)], n_boot=50)
    assert bounded["full_trajectory"]["horizon_t30_t60"][
        "classification"] == "bounded_fluctuation"
    drift = summarize_records(
        [rec(i, post_t30_drift=0.4) for i in range(5)], n_boot=50)
    assert drift["full_trajectory"]["horizon_t30_t60"][
        "classification"] == "drift"


def test_emit_real_paired_records():
    rs = emit_records(6200000, 3)
    assert len(rs) == 3
    for r in rs:
        assert r["c1_observer_diff"] == 0.0  # measured, exact
        assert set(r["ablations"]) == {
            "A1_no_carrier_iso", "A2_no_inertia",
            "A3_no_portals", "A4_uniform_sched"}
        assert math.isfinite(r["post_t30_drift"])
    out = summarize_records(rs, n_boot=100)
    assert out["valid"], out["errors"]
