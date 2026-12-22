# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Shadow-read observer parity slices + canary. Local, post-v0.18.

Canonical seed 6100000: sigma=0.03 rho=0/0.5/1, flood
sigma=0.30 rho=1; canary fault=1e-6 at canonical. Classical toy.
"""
import json
import pathlib

from shadow_observer import shadow_audit

SLICES = [
    ("canonical_rho0", dict(sigma=0.03, rho=0.0)),
    ("canonical_rho0.5", dict(sigma=0.03, rho=0.5)),
    ("canonical_rho1", dict(sigma=0.03, rho=1.0)),
    ("flood_rho1", dict(sigma=0.30, rho=1.0)),
]


def main():
    slices = {name: shadow_audit(6100000, **kw) for name, kw in SLICES}
    canary = shadow_audit(6100000, fault=1e-6, sigma=0.03, rho=0.5)
    claims = {
        "shadow_zero_every_slice": all(
            s["max_t_max_i_abs_diff"] == 0.0 and s["digests_equal"]
            for s in slices.values()),
        "legacy_bit_identical_every_slice": all(
            s["legacy_final_bit_identical"]
            and s["legacy_traj_bit_identical"]
            for s in slices.values()),
        "canary_caught_nonzero": canary["max_t_max_i_abs_diff"] > 0.0
        and not canary["digests_equal"],
    }
    out = {"scope": "classical toy only; local post-v0.18, not pushed",
           "seed": 6100000, "claims": claims,
           "passed": int(sum(claims.values())), "total": len(claims),
           "slices": slices, "canary_1e-6": canary}
    root = pathlib.Path(__file__).parent
    (root / "results_shadow_observer.json").write_text(
        json.dumps(out, indent=1))
    lines = [
        "# Shadow-read observer audit (local, post-v0.18)",
        "",
        "Classical toy simulation only. Observer reads x each step "
        "(read-only copy, digest, no RNG). portal_gain=1.5, rho<=1. "
        "Seed 6100000, geometry hex, inertia 2.0.",
        "",
    ]
    for name, s in slices.items():
        lines.append(
            f"- {name}: sigma={s['sigma']} rho={s['rho']} "
            f"max_t_max_i diff {s['max_t_max_i_abs_diff']} "
            f"digests_equal {s['digests_equal']} "
            f"legacy bit-identical {s['legacy_final_bit_identical']} "
            f"crystallized {s['crystallized_shadow']:.6f} "
            f"event {s['event_shadow']}")
    lines += [
        f"- canary fault=1e-6: max_t_max_i diff "
        f"{canary['max_t_max_i_abs_diff']:.3e} "
        f"digests_equal {canary['digests_equal']} "
        f"final diff {canary['final_state_max_abs_diff']:.3e} "
        f"(must be non-zero: caught)",
        "",
        f"Claims {out['passed']}/{out['total']}: {claims}",
        "",
    ]
    (root / "results_shadow_observer.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
