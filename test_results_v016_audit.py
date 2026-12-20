# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
from pathlib import Path

from build_results_v016_audit import build

ROOT = Path(__file__).resolve().parent


def test_every_headline_delta_has_ci_and_n():
    d = build()
    assert set(d["paired_contrasts_n64"]) == {
        "C2_dose_matched", "C3_permuted_target", "A1_no_carrier_iso",
        "A2_no_inertia", "A3_no_portals", "A4_uniform_sched"}
    for c in d["paired_contrasts_n64"].values():
        assert c["n_paired"] == 64
        lo, hi = c["ci95_bootstrap_median"]
        assert lo <= c["delta_median"] <= hi and lo > 0


def test_caveat_and_gate():
    d = build()
    assert d["specification_caveat"]["registered_preregistration_claimed"] is False
    assert d["audit_gate"]["verdict"] == "PASS"
    assert d["audit_gate"]["seeds_per_arm"] == 192
    assert d["horizon_t30_t60"]["classification"] == "bounded_fluctuation"


def test_committed_json_matches_builder():
    committed = json.loads((ROOT / "results_v0.16_audit.json").read_text())
    assert committed == build()
