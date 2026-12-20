# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""SETIE audit gate G1-G5 for reproduce_v08.py reports.

Classical toy simulation / metaphor ONLY. Gates check software
invariants of the v0.8 reproduction report, not nature, quantum
mechanics, consciousness, DNA, or SETI.

Config field mapping (names kept from the proposed workflow):
- min_seeds: G1 seeds_per_arm >= min_seeds.
- min_ood_score: G2 out-of-distribution margin, defined here as
  junction - clustered crystallized >= min_ood_score. The pasted
  workflow used 0.0, which is vacuous; the corrected workflow
  uses 0.30 (measured margin ~0.49).
- min_plateau_fraction: G3 junction crystallized >= this fraction
  (measured ~0.835; workflow bar 0.5).
G4: observer_max_state_diff_first8 == 0.0 exactly.
G5: CHSH classical ceiling: S_exact == 2.0 and |S| <= 2 + 3*se_mc
    (finite-sample excess flagged as MC noise, never a violation).
Missing/malformed fields FAIL closed, never pass.
"""
from dataclasses import dataclass


@dataclass
class AuditConfig:
    min_seeds: int = 30
    min_ood_score: float = 0.30
    min_plateau_fraction: float = 0.5


def _num(report, *path):
    cur = report
    for key in path:
        if not isinstance(cur, dict) or key not in cur:
            return None
        cur = cur[key]
    return cur if isinstance(cur, (int, float)) and not isinstance(cur, bool) else None


def evaluate_audit(report, cfg=None):
    cfg = cfg or AuditConfig()
    if not isinstance(report, dict):
        report = {}
    seeds = _num(report, "seeds_per_arm")
    junction = _num(report, "crystallized_means", "junction")
    scattered = _num(report, "crystallized_means", "scattered")
    clustered = _num(report, "crystallized_means", "clustered")
    observer = _num(report, "observer_max_state_diff_first8")
    s_val = _num(report, "chsh", "S")
    s_exact = _num(report, "chsh", "S_exact")
    se_mc = _num(report, "chsh", "se_mc")
    margin = (junction - clustered
              if junction is not None and clustered is not None else None)
    gates = {
        "G1_min_seeds": {
            "pass": seeds is not None and seeds >= cfg.min_seeds,
            "measured": seeds, "bar": f">= {cfg.min_seeds}"},
        "G2_ood_margin_junction_minus_clustered": {
            "pass": margin is not None and margin >= cfg.min_ood_score
                    and scattered is not None and clustered is not None
                    and junction > scattered > clustered,
            "measured": margin, "bar": f">= {cfg.min_ood_score} and junction>scattered>clustered"},
        "G3_plateau_junction_crystallized": {
            "pass": junction is not None
                    and junction >= cfg.min_plateau_fraction,
            "measured": junction, "bar": f">= {cfg.min_plateau_fraction}"},
        "G4_observer_exact_null": {
            "pass": observer == 0.0,
            "measured": observer, "bar": "== 0.0 exactly"},
        "G5_chsh_classical_ceiling": {
            "pass": (s_val is not None and s_exact == 2.0
                     and se_mc is not None and se_mc >= 0
                     and abs(s_val) <= 2.0 + 3.0 * se_mc),
            "measured": s_val, "bar": "|S| <= 2 + 3*se_mc and S_exact == 2.0"},
    }
    verdict = "PASS" if all(g["pass"] for g in gates.values()) else "FAIL"
    return {"verdict": verdict, "gates": gates,
            "scope": "classical toy software invariants only"}
