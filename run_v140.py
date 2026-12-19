# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""SETIE v0.14 audit-checklist runner. Classical toy only.

Contract/invariant/regression claims A1-A6/A12 are deterministic
checks; A7-A11 are paired-seed sensitivity measurements
(96/arm/split) for broadcast-diffusion geometry and noise
placement. Frozen spec: prereg_v0.14.0.md.
"""
import json
import pathlib

import numpy as np

from entanglement import M
from setie import (EVENT_THETA, aged_broadcast, arm, broadcast_term,
                   city_patterns, common_mode_term, cross_mean,
                   cryst_of, crystallize_event, euclid_mean,
                   hex_mean, run)

BASE = dict(geometry="hex", inertia=2.0)
LOCAL_GEOMS = ("locality", "hex", "euclid")
BCAST_GEOMS = ("cross", "hex", "euclid")


def _contract_claims():
    rng = np.random.default_rng(20261219)
    x = rng.standard_normal((4, 20, 20))
    means = {"cross": (cross_mean, 4), "hex": (hex_mean, 6),
             "euclid": (euclid_mean, 12)}
    a1 = True
    for fn, deg in means.values():
        uni = fn(np.full((4, 20, 20), 0.37))
        a1 &= bool(np.allclose(uni, 0.37, atol=1e-12))
        a1 &= bool(abs(fn(x).sum() - x.sum()) < 1e-9)
        imp = np.zeros((1, 20, 20)); imp[0, 10, 10] = 1.0
        out = fn(imp)
        a1 &= bool(abs(out.sum() - 1.0) < 1e-12)
        a1 &= bool(np.allclose(sorted(out[out > 0].ravel()),
                               [1.0 / deg] * deg, atol=1e-12))
        corner = np.zeros((1, 20, 20)); corner[0, 0, 0] = 1.0
        cout = fn(corner)  # periodic wrap: mass conserved, deg hits
        a1 &= bool(abs(cout.sum() - 1.0) < 1e-12)
        a1 &= bool(int((cout > 0).sum()) == deg)
    hist = [np.zeros(1), np.array([10.0]), np.array([11.0])]
    a2 = (aged_broadcast(hist, 0) is hist[2]
          and aged_broadcast(hist, 1) is hist[1]
          and aged_broadcast(hist, 99) is hist[0])
    u = rng.standard_normal((4, 20, 20))
    a3 = (broadcast_term(u, 0.11, knowing=False, G=100.0,
                         vib_gain=10.0) == 0.0
          and np.array_equal(
              run(5100000, knowing=False, G=100.0, vib_amp=10.0,
                  **BASE)["x"],
              run(5100000, knowing=False, G=0.0, **BASE)["x"]))
    h = city_patterns()
    a4 = bool(np.dot(common_mode_term(0.05, h).ravel(),
                     h.ravel()) < 0)
    a5 = (cryst_of(np.array([0.81, 0.10, -0.85, 0.79]),
                   np.array([1.0, 1.0, 1.0, 1.0])) == 0.25
          and abs(run(5100000, **BASE)["crystallized"]
                  - cryst_of(run(5100000, **BASE)["x"], h)) < 1e-15)
    doc = json.loads(pathlib.Path(__file__).with_name(
        "results_v0.8.0.json").read_text())
    a6 = bool(M == 8000 and EVENT_THETA == 0.55
              and set(doc) == {"primary", "robustness"})
    for split in doc.values():
        a6 &= bool(split["passed"] == split["total"] == 13
                   and len(split["claims"]) == 13
                   and all(split["claims"].values())
                   and split["observer_maxdiff"] == 0.0
                   and split["chsh"]["chsh_exact"] == 2.0
                   and split["chsh"]["chsh_excess_is_mc_noise"]
                   and split["chsh"]["n_seeds"] == 192
                   and len(split["arms"]) == 15
                   and len(split["contrasts"]) == 9)
    diff = max(float(np.max(np.abs(
        run(s, observer=True, **BASE)["x"] - run(s, **BASE)["x"])))
        for s in range(5100000, 5100016))
    a12 = bool(diff == 0.0
               and crystallize_event([0.54, 0.55, 0.54, 0.55])
               == (False, None)
               and crystallize_event([0.55, 0.55]) == (True, 2))
    return {"A1_degree_normalization_periodic": bool(a1),
            "A2_aged_broadcast_contract": bool(a2),
            "A3_knowing_false_zero": bool(a3),
            "A4_c_res_sign": bool(a4),
            "A5_crystallized_proximity": bool(a5),
            "A6_regression_locks_M8000_v08_schema": bool(a6),
            "A12_observer_event_gate_lock": bool(a12)}


def _noise_arm(seeds, sigma, placement):
    rs = [run(s, sigma=sigma, noise_placement=placement, **BASE)
          for s in seeds]
    return {"crystallized": float(np.mean(
                [r["crystallized"] for r in rs])),
            "exceed_frac": float(np.mean(
                [np.mean(np.abs(r["x"]) > 1.0) for r in rs])),
            "max_abs_x": float(max(np.max(np.abs(r["x"]))
                                   for r in rs))}


def run_split(seeds):
    seeds = list(seeds)
    geom = {}
    for local in LOCAL_GEOMS:
        for bcast in BCAST_GEOMS:
            geom[f"{local}__bcast_{bcast}"] = arm(
                seeds, geometry=local, inertia=2.0,
                broadcast_geometry=bcast)["crystallized"]
    noise = {f"{place}_sigma{int(sigma * 100):02d}":
             _noise_arm(seeds, sigma, place)
             for place in ("post_tanh", "pre_tanh")
             for sigma in (0.0, 0.03, 0.10, 0.30)}
    default_identical = bool(np.array_equal(
        run(seeds[0], **BASE)["x"],
        run(seeds[0], broadcast_geometry="cross",
            noise_placement="post_tanh", **BASE)["x"]))
    claims = _contract_claims()
    claims["A7_broadcast_diffusion_sensitivity_bounded"] = bool(
        default_identical and all(
            max(geom[f"{local}__bcast_{b}"] for b in BCAST_GEOMS)
            - min(geom[f"{local}__bcast_{b}"] for b in BCAST_GEOMS)
            <= 0.15 for local in LOCAL_GEOMS))
    claims["A8_local_geometry_sensitivity_bounded"] = bool(
        max(geom[f"{local}__bcast_cross"] for local in LOCAL_GEOMS)
        - min(geom[f"{local}__bcast_cross"] for local in LOCAL_GEOMS)
        <= 0.15)
    claims["A9_post_tanh_noise_invariant"] = bool(
        noise["post_tanh_sigma30"]["exceed_frac"] > 0.01
        and noise["pre_tanh_sigma30"]["exceed_frac"] == 0.0
        and noise["post_tanh_sigma00"]["exceed_frac"] == 0.0)
    claims["A10_noise_placement_small_at_canonical_sigma"] = bool(
        default_identical
        and abs(noise["post_tanh_sigma03"]["crystallized"]
                - noise["pre_tanh_sigma03"]["crystallized"]) <= 0.03)
    claims["A11_noise_flood_monotonic_post_tanh"] = bool(
        noise["post_tanh_sigma03"]["crystallized"]
        > noise["post_tanh_sigma10"]["crystallized"]
        > noise["post_tanh_sigma30"]["crystallized"])
    order = [f"A{i}" for i in range(1, 13)]
    claims = {k: claims[k] for k in
              sorted(claims, key=lambda k: order.index(
                  k.split("_")[0]))}
    return {"geometry_cryst": geom, "noise": noise,
            "default_identical": default_identical,
            "claims": claims, "passed": int(sum(claims.values())),
            "total": len(claims)}


def main():
    out = {"version": "0.14.0",
           "primary": run_split(range(5100000, 5100096)),
           "robustness": run_split(range(5200000, 5200096))}
    with open("results_v0.14.0.json", "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    lines = ["<!-- SPDX-License-Identifier: AGPL-3.0-only -->",
             "<!-- Copyright (c) 2026 Jean-Francois Brisson "
             "(Spark AI NLP) -->", "",
             "# SETIE v0.14.0 results — audit checklist", "",
             "Classical toy/metaphor only. Contract/invariant/"
             "regression claims plus paired-seed sensitivity "
             "(96/arm/split, fresh seeds). Historical FAILs "
             "stay FAIL forever.", ""]
    for split in ("primary", "robustness"):
        r = out[split]
        lines.append(f"## {split}: {r['passed']}/{r['total']}")
        for name, v in r["geometry_cryst"].items():
            lines.append(f"- {name}: cryst {v:.3f}")
        for name, v in r["noise"].items():
            lines.append(
                f"- {name}: cryst {v['crystallized']:.3f} "
                f"exceed_frac {v['exceed_frac']:.4f} "
                f"max_abs_x {v['max_abs_x']:.3f}")
        lines.append(f"- default_identical {r['default_identical']}")
        for name, ok in r["claims"].items():
            lines.append(f"- {'PASS' if ok else 'FAIL'} {name}")
        lines.append("")
    with open("results_v0.14.0.md", "w") as fh:
        fh.write("\n".join(lines))
    print(out["primary"]["passed"], out["robustness"]["passed"],
          "of", out["primary"]["total"])


if __name__ == "__main__":
    main()
