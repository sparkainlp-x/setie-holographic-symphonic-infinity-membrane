# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Build results_v0.16_audit.json from verified source JSONs.

Companion summary only: every headline delta carries CI95 and n.
Classical toy software invariants only.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def contrast(c):
    return {
        "n_paired": c["n_paired"],
        "delta_median": c["delta_median"],
        "ci95_bootstrap_median": c["ci95_bootstrap_median"],
        "delta_mean": c["delta_mean"],
        "ci95_bootstrap_mean": c["ci95_bootstrap_mean"],
        "frac_positive": c["frac_positive"],
        "sign_test_p_holm": c["sign_test_p_holm"],
        "superiority_claim_allowed": c["superiority_claim_allowed"],
        "claim_rule": "paired median CI lower > 0 and n >= 30",
    }


def build():
    base = load("results_v0.15_audit.json")
    verdict = load("audit_verdict.json")
    stats = load("stats_rigor_v0.16.json")
    paired = load("paired_audit_summary.json")["paired_audit_summary"]
    horizon = paired["full_trajectory"]["horizon_t30_t60"]
    return {
        "release": "v0.16.0",
        "scope": "classical toy software invariants only; no claim about "
                 "consciousness, life, DNA, quantum mechanics, SETI, or "
                 "any living system",
        "specification_caveat": {
            "section": "PAPER.md 5.1",
            "same_session_frozen_specs": True,
            "registered_preregistration_claimed": False,
            "interpretation": "192-seeds/arm audit and n=64 paired audit are "
                              "internal-audit evidence, not confirmatory "
                              "preregistered evidence; independent "
                              "replication (REPRODUCIBILITY.md) is the "
                              "main counterweight",
        },
        "audit_gate": {
            "verdict": verdict["verdict"],
            "gates": verdict["gates"],
            "seeds_per_arm": base["seeds_per_arm"],
            "crystallized_means": base["crystallized_means"],
            "diff_vs_reference": base["diff_vs_reference"],
            "observer_diff": base["observer_max_state_diff_first8"],
            "chsh": base["chsh"],
        },
        "paired_contrasts_n64": {
            k: contrast(v) for k, v in stats["contrasts"].items()
        },
        "horizon_t30_t60": horizon,
        "sources": [
            "results_v0.15_audit.json",
            "audit_verdict.json",
            "stats_rigor_v0.16.json",
            "paired_audit_summary.json",
        ],
    }


def main():
    out = ROOT / "results_v0.16_audit.json"
    out.write_text(json.dumps(build(), indent=2, allow_nan=False) + "\n",
                   encoding="utf-8")
    print(out.name)


if __name__ == "__main__":
    main()
