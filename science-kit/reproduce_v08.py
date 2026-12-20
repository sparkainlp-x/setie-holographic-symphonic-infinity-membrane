# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Reproduce SETIE v0.8 headline invariants from the actual code.

Classical toy simulation / metaphor ONLY.

Default (full): primary seeds 3100000-3100191 (192/arm), baseline
geometry="hex", inertia=2.0 -- the exact v0.8 audit configuration,
so junction/scattered/clustered means and CHSH must match
results/v0.8_summary.json to floating-point identity (diff printed).
--quick: first 24 seeds; means will differ by sampling, disclosed
in the output (exact_match_expected=false).
"""
import argparse
import json

import numpy as np

from setie.entanglement import entanglement_arm
from setie.setie import arm, run

REFERENCE = {  # results_v0.8.0.json, primary split, 192 seeds/arm
    "junction": 0.8352766927083334,
    "scattered": 0.7971061197916667,
    "clustered": 0.34522135416666666,
    "chsh": -2.0000221354166663,
}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true",
                    help="24 seeds instead of the full 192 (sampling diff disclosed)")
    ap.add_argument("--seeds", type=int, default=None,
                    help="override seed count (exact match only at 192)")
    ap.add_argument("--out", default=None,
                    help="also write the JSON report to this path")
    args = ap.parse_args()
    n = args.seeds or (24 if args.quick else 192)
    seeds = range(3100000, 3100000 + n)
    base = dict(geometry="hex", inertia=2.0)
    means = {
        "junction": arm(seeds, layout="junction", **base)["crystallized"],
        "scattered": arm(seeds, layout="scattered", **base)["crystallized"],
        "clustered": arm(seeds, layout="clustered", **base)["crystallized"],
    }
    obs_diffs = [
        float(np.max(np.abs(run(s, observer=True, **base)["x"]
                            - run(s, **base)["x"])))
        for s in range(3100000, 3100008)
    ]
    ent = entanglement_arm(seeds)
    report = {
        "audit": "SETIE v0.8 (main f31c953) + white paper Rev4; classical toy only",
        "seeds_per_arm": n,
        "seed_range": [3100000, 3100000 + n - 1],
        "exact_match_expected": n == 192,
        "crystallized_means": means,
        "reference_primary_192": REFERENCE,
        "diff_vs_reference": {
            k: means[k] - REFERENCE[k] for k in means
        } | {"chsh": ent["chsh"] - REFERENCE["chsh"]},
        "observer_max_state_diff_first8": max(obs_diffs),
        "chsh": {
            "S": ent["chsh"],
            "S_exact": ent["chsh_exact"],
            "se_mc": ent["chsh_se_mc"],
            "excess_is_mc_noise": ent["chsh_excess_is_mc_noise"],
            "E_pi_over_4_corr45": ent["corr_45"],
            "marginal_shift": ent["marginal_shift"],
        },
    }
    text = json.dumps(report, indent=2)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
