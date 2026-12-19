# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""SETIE v0.13 network corrected-laws runner. Classical toy only."""
import json

import numpy as np

from network import network_arm, network_run
from run_v120 import ARMS, BASE


def claims(a, observer_diff):
    c = lambda name: a[name]["crystallized"]
    return {
        "C1_network_beats_isolated": c("ring") >= c("isolated") + 0.04,
        "C2_hub_helps": c("star") >= c("ring") + 0.005,
        "C3_mesh_no_better_than_hub": (
            c("mesh") <= c("star") + 0.01 and c("mesh") >= c("ring") - 0.01),
        "C4_gated_beats_open": c("ring") >= c("open") + 0.005,
        "C5_locality_sufficient_routing": (
            abs(c("global") - c("ring")) <= 0.01
            and abs(c("global") - c("mesh")) <= 0.01),
        "C6_neighbour_beats_random": c("ring") >= c("random") + 0.005,
        "C7_smalltown_inclusion": (
            a["small_incl"]["smalltown"]
            >= a["small_excl"]["smalltown"] + 0.02),
        "C8_carrier_boost_smalltown": (
            a["small_boost"]["smalltown"]
            >= a["small_incl"]["smalltown"] + 0.04),
        "C9_mesh_resilience": c("mesh_fail") >= c("star_fail") + 0.03,
        "C10_ring_resilience": c("ring_fail") >= c("star_fail") + 0.03,
        "C11_bigger_single_simple_network_inclusion": (
            c("big_single") >= c("ring") + 0.10
            and c("mesh_fail") >= c("star_fail") + 0.03
            and a["small_incl"]["smalltown"]
            >= a["small_excl"]["smalltown"] + 0.02),
        "C12_pair_latent_no_gain": (
            abs(a["pair_latent"]["pair_corr"]
                - a["pair_indep"]["pair_corr"]) <= 0.02
            and abs(c("pair_latent") - c("pair_indep")) <= 0.01),
        "C13_controls_observer_f0": (
            observer_diff == 0.0 and a["f0"]["event"] == 0.0),
        "C14_proxy_clustered_traps": (
            c("proxy") <= c("ring") - 0.20
            and c("clustered") <= c("ring") - 0.20),
    }


def run_split(seeds):
    arms = {name: network_arm(seeds, **kw) for name, kw in ARMS.items()}
    observer_diff = max(
        float(np.max(np.abs(network_run(s, observer=True, **BASE)["x"]
                            - network_run(s, **BASE)["x"])))
        for s in list(seeds)[:16])
    cl = claims(arms, observer_diff)
    summary = {name: {k: v for k, v in arm.items()
                      if k != "cryst_per_seed"}
               for name, arm in arms.items()}
    return {"arms": summary, "observer_diff": observer_diff,
            "claims": cl, "passed": int(sum(cl.values())),
            "total": len(cl)}


def main():
    out = {"version": "0.13.0",
           "primary": run_split(range(4900000, 4900096)),
           "robustness": run_split(range(5000000, 5000096))}
    with open("results_v0.13.0.json", "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    lines = ["<!-- SPDX-License-Identifier: AGPL-3.0-only -->",
             "<!-- Copyright (c) 2026 Jean-Francois Brisson "
             "(Spark AI NLP) -->", "",
             "# SETIE v0.13.0 results — network corrected laws", "",
             "Classical toy/metaphor only; no quantum-network claim. "
             "96/arm/split, paired fresh seeds. v0.12 FAILs "
             "(N5/N11/N12) stay FAIL forever.", ""]
    for split in ("primary", "robustness"):
        r = out[split]
        lines.append(f"## {split}: {r['passed']}/{r['total']}")
        for name, arm in r["arms"].items():
            lines.append(
                f"- {name}: cryst {arm['crystallized']:.3f} "
                f"min_node {arm['min_node']:.3f} "
                f"smalltown {arm['smalltown']:.3f} "
                f"event {arm['event']:.3f} "
                f"pair_corr {arm['pair_corr']:.3f}")
        lines.append(f"- observer_diff {r['observer_diff']}")
        for name, ok in r["claims"].items():
            lines.append(f"- {'PASS' if ok else 'FAIL'} {name}")
        lines.append("")
    with open("results_v0.13.0.md", "w") as fh:
        fh.write("\n".join(lines))
    print(out["primary"]["passed"], out["robustness"]["passed"],
          "of", out["primary"]["total"])


if __name__ == "__main__":
    main()
