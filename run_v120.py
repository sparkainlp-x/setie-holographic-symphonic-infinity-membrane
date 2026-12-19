# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""SETIE v0.12 holographic network runner. Classical toy only."""
import json

import numpy as np

from network import network_arm, network_run

BASE = dict(portals=0.30)
ARMS = {
    "isolated": dict(topology="isolated", **BASE),
    "ring": dict(topology="ring", **BASE),
    "star": dict(topology="star", **BASE),
    "mesh": dict(topology="mesh", **BASE),
    "open": dict(topology="ring", portal_mode="open", **BASE),
    "global": dict(topology="ring", routing="global", **BASE),
    "random": dict(topology="ring", routing="random", **BASE),
    "small_incl": dict(topology="ring", smalltown_sigma=0.20, **BASE),
    "small_excl": dict(topology="smalltown_excluded",
                       smalltown_sigma=0.20, **BASE),
    "small_boost": dict(topology="ring", smalltown_sigma=0.20,
                        carrier_boost_node=5, **BASE),
    "star_fail": dict(topology="star", fail_node=0, fail_step=5, **BASE),
    "mesh_fail": dict(topology="mesh", fail_node=0, fail_step=5, **BASE),
    "ring_fail": dict(topology="ring", fail_node=0, fail_step=5, **BASE),
    "big_single": dict(topology="isolated", k=1, n=49),
    "pair_latent": dict(topology="isolated", sigma=0.20, pair_latent=0.8),
    "pair_indep": dict(topology="isolated", sigma=0.20, pair_latent=0.0),
    "f0": dict(topology="ring", layout="none", **BASE),
    "proxy": dict(topology="ring", reward="proxy", **BASE),
    "clustered": dict(topology="ring", layout="clustered", **BASE),
}


def claims(a, observer_diff):
    c = lambda name: a[name]["crystallized"]
    return {
        "N1_network_beats_isolated": c("ring") >= c("isolated") + 0.04,
        "N2_hub_helps": c("star") >= c("ring") + 0.005,
        "N3_mesh_no_better_than_hub": (
            c("mesh") <= c("star") + 0.01 and c("mesh") >= c("ring") - 0.01),
        "N4_gated_beats_open": c("ring") >= c("open") + 0.005,
        "N5_global_routing_beats_neighbour": c("global") >= c("ring") + 0.02,
        "N6_neighbour_beats_random": c("ring") >= c("random") + 0.005,
        "N7_smalltown_inclusion": (
            a["small_incl"]["smalltown"]
            >= a["small_excl"]["smalltown"] + 0.02),
        "N8_carrier_boost_smalltown": (
            a["small_boost"]["smalltown"]
            >= a["small_incl"]["smalltown"] + 0.04),
        "N9_mesh_resilience": c("mesh_fail") >= c("star_fail") + 0.03,
        "N10_ring_resilience": c("ring_fail") >= c("star_fail") + 0.03,
        "N11_network_beats_bigger_single": c("ring") >= c("big_single"),
        "N12_pair_latent_correlation": (
            a["pair_latent"]["pair_corr"]
            >= a["pair_indep"]["pair_corr"] + 0.05),
        "N13_controls_observer_f0": (
            observer_diff == 0.0 and a["f0"]["event"] == 0.0),
        "N14_proxy_clustered_traps": (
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
    out = {"version": "0.12.0",
           "primary": run_split(range(4700000, 4700096)),
           "robustness": run_split(range(4800000, 4800096))}
    with open("results_v0.12.0.json", "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    lines = ["<!-- SPDX-License-Identifier: AGPL-3.0-only -->",
             "<!-- Copyright (c) 2026 Jean-Francois Brisson "
             "(Spark AI NLP) -->", "",
             "# SETIE v0.12.0 results — holographic network", "",
             "Classical toy/metaphor only; no quantum-network claim. "
             "96/arm/split, paired fresh seeds.", ""]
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
    with open("results_v0.12.0.md", "w") as fh:
        fh.write("\n".join(lines))
    print(out["primary"]["passed"], out["robustness"]["passed"],
          "of", out["primary"]["total"])


if __name__ == "__main__":
    main()
