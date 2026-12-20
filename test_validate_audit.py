# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Audit-gate tests. Toy/metaphor only; gates are software invariants."""
import copy

from validate_audit import AuditConfig, evaluate_audit

GOOD = {
    "seeds_per_arm": 192,
    "crystallized_means": {"junction": 0.8352766927083334,
                           "scattered": 0.7971061197916667,
                           "clustered": 0.34522135416666666},
    "observer_max_state_diff_first8": 0.0,
    "chsh": {"S": -2.0000221354166663, "S_exact": 2.0,
             "se_mc": 0.0013761122982469632},
}
CFG = AuditConfig(min_seeds=30, min_ood_score=0.30,
                  min_plateau_fraction=0.5)


def test_good_report_passes_all_gates():
    r = evaluate_audit(copy.deepcopy(GOOD), CFG)
    assert r["verdict"] == "PASS"
    assert all(g["pass"] for g in r["gates"].values())


def test_each_gate_fails_closed():
    cases = []
    r = copy.deepcopy(GOOD); r["seeds_per_arm"] = 8; cases.append(r)
    r = copy.deepcopy(GOOD)
    r["crystallized_means"]["clustered"] = 0.80; cases.append(r)
    r = copy.deepcopy(GOOD)
    r["crystallized_means"] = {"junction": 0.4, "scattered": 0.3,
                               "clustered": 0.1}; cases.append(r)
    r = copy.deepcopy(GOOD)
    r["observer_max_state_diff_first8"] = 1e-9; cases.append(r)
    r = copy.deepcopy(GOOD); r["chsh"]["S"] = -2.5; cases.append(r)
    r = copy.deepcopy(GOOD); r["chsh"]["S_exact"] = 2.5; cases.append(r)
    for report in cases:
        assert evaluate_audit(report, CFG)["verdict"] == "FAIL"


def test_missing_or_malformed_fails_closed():
    for report in ({}, None, {"seeds_per_arm": "192"},
                   {"seeds_per_arm": True}):
        assert evaluate_audit(report, CFG)["verdict"] == "FAIL"


def test_vacuous_ood_bar_is_not_default():
    # Pasted workflow min_ood_score=0.0 would pass almost anything;
    # the shipped default must stay a real bar.
    assert AuditConfig().min_ood_score >= 0.30
