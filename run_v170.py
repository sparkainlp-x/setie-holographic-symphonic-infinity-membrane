# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""SETIE v0.17.0 sensitivity map runner.

Executes prereg_v0.17.0.md exactly as frozen: full joint grid
sigma x rho x c_res (7 x 6 x 5 = 210 cells), fresh disjoint paired
seeds primary 8100000-8100095 / robustness 8200000-8200095 (n=96
per split), canonical point sigma=0.03 rho=0.50 c_res=0.050, all
other parameters at the canonical v0.8/v0.16 baseline
(geometry="hex", inertia=2.0, scattered, champion; PAPER.md,
summarize_audit.py BASE). Bars S1-S8 are
evaluated as written; no threshold adjustment, FAILs kept.

Observer invariant (S7) is measured in every cell: each seed is run
again with observer=True and the crystallized difference recorded.
Horizon (S8): canonical cell run to 60 steps, drift = cryst(60) -
cryst(30) per seed.

Classical toy/metaphor only; no claim about nature, consciousness,
DNA, quantum mechanics, or living systems.
"""
import json
import multiprocessing as mp
import pathlib
import statistics

import numpy as np

from setie import run
from stats_rigor import bootstrap_ci

SIGMAS = [0.00, 0.01, 0.03, 0.06, 0.10, 0.20, 0.30]
RHOS = [0.00, 0.25, 0.50, 0.75, 0.90, 1.00]
C_RES = [0.000, 0.025, 0.050, 0.100, 0.200]
BASE = {"geometry": "hex", "inertia": 2.0}
CANON = {"sigma": 0.03, "rho": 0.50, "c_res": 0.050}
SPLITS = {"primary": list(range(8100000, 8100096)),
          "robustness": list(range(8200000, 8200096))}


def cell_key(sigma, rho, c_res):
    return f"sigma={sigma:.2f}|rho={rho:.2f}|c_res={c_res:.3f}"


def _job(args):
    split, sigma, rho, c_res = args
    cryst, events, obs_diffs = [], [], []
    for seed in SPLITS[split]:
        r = run(seed, sigma=sigma, rho=rho, c_res=c_res, **BASE)
        ro = run(seed, sigma=sigma, rho=rho, c_res=c_res,
                 observer=True, **BASE)
        cryst.append(float(r["crystallized"]))
        events.append(bool(r["event"]))
        obs_diffs.append(abs(float(ro["crystallized"])
                               - float(r["crystallized"])))
    return split, sigma, rho, c_res, cryst, events, obs_diffs


def _horizon_job(split):
    drift, c30, c60 = [], [], []
    for seed in SPLITS[split]:
        r = run(seed, steps=60, **CANON, **BASE)
        c30.append(float(r["traj"][29]))
        c60.append(float(r["traj"][59]))
        drift.append(c60[-1] - c30[-1])
    return split, drift, c30, c60


def paired_contrast(name, a, b):
    """Paired delta a-b per seed, bootstrap CI95 (median and mean)."""
    diffs = [x - y for x, y in zip(a, b)]
    return {
        "contrast": name, "n": len(diffs),
        "median_a": statistics.median(a), "median_b": statistics.median(b),
        "median_diff_of_medians": statistics.median(a) - statistics.median(b),
        "median_paired_delta": statistics.median(diffs),
        "median_paired_delta_ci95": bootstrap_ci(diffs, statistics.median),
        "mean_paired_delta": statistics.fmean(diffs),
        "mean_paired_delta_ci95": bootstrap_ci(diffs, statistics.fmean),
    }


def main():
    jobs = [(split, s, r, c) for split in SPLITS
            for s in SIGMAS for r in RHOS for c in C_RES]
    with mp.Pool(4) as pool:
        results = pool.map(_job, jobs)
        horizon = dict((h[0], h[1:]) for h in pool.map(_horizon_job,
                                                       list(SPLITS)))
    cells = {split: {} for split in SPLITS}
    for split, sigma, rho, c_res, cryst, events, obs in results:
        cells[split][cell_key(sigma, rho, c_res)] = {
            "sigma": sigma, "rho": rho, "c_res": c_res, "n": len(cryst),
            "median_cryst": statistics.median(cryst),
            "mean_cryst": statistics.fmean(cryst),
            "event_rate": float(np.mean(events)),
            "observer_max_abs_diff": max(obs),
            "cryst_per_seed": cryst,
        }

    def cell(split, sigma=0.03, rho=0.50, c_res=0.050):
        return cells[split][cell_key(sigma, rho, c_res)]

    def med(split, **kw):
        return cell(split, **kw)["median_cryst"]

    def per_seed(split, **kw):
        return cell(split, **kw)["cryst_per_seed"]

    claims, contrasts, detail = {}, {}, {}
    for split in SPLITS:
        contrasts[split] = {
            "S1_sigma030_minus_sigma003": paired_contrast(
                "sigma0.30-sigma0.03",
                per_seed(split, sigma=0.30), per_seed(split)),
            "S2_sigma001_minus_sigma003": paired_contrast(
                "sigma0.01-sigma0.03",
                per_seed(split, sigma=0.01), per_seed(split)),
            "S3_rho100_minus_rho000": paired_contrast(
                "rho1.00-rho0.00",
                per_seed(split, rho=1.00), per_seed(split, rho=0.00)),
            "S4_cres0050_minus_cres0000": paired_contrast(
                "c_res0.050-c_res0.000",
                per_seed(split), per_seed(split, c_res=0.000)),
            "S4_cres0200_minus_cres0050": paired_contrast(
                "c_res0.200-c_res0.050",
                per_seed(split, c_res=0.200), per_seed(split)),
            "S5_drop_rho100": paired_contrast(
                "sigma0.03-sigma0.30 at rho1.00",
                per_seed(split, rho=1.00),
                per_seed(split, sigma=0.30, rho=1.00)),
            "S5_drop_rho000": paired_contrast(
                "sigma0.03-sigma0.30 at rho0.00",
                per_seed(split, rho=0.00),
                per_seed(split, sigma=0.30, rho=0.00)),
            "canonical_vs_sigma030_event": {
                "canonical_event_rate": cell(split)["event_rate"],
                "sigma030_event_rate": cell(split, sigma=0.30)["event_rate"],
                "n": 96},
        }
        drift, c30, c60 = horizon[split]
        detail[split] = {
            "s4_medians_cres_0000_0050_0200": [
                med(split, c_res=0.000), med(split), med(split, c_res=0.200)],
            "s5_drop_rho100_medians": med(split, rho=1.00)
                - med(split, sigma=0.30, rho=1.00),
            "s5_drop_rho000_medians": med(split, rho=0.00)
                - med(split, sigma=0.30, rho=0.00),
            "s8_median_drift": statistics.median(drift),
            "s8_median_drift_ci95": bootstrap_ci(drift, statistics.median),
            "s8_diff_of_medians": statistics.median(c60)
                - statistics.median(c30),
            "s8_median_cryst30": statistics.median(c30),
            "s8_median_cryst60": statistics.median(c60),
            "s8_drift_per_seed": drift,
            "observer_global_max_abs_diff": max(
                c["observer_max_abs_diff"] for c in cells[split].values()),
        }

    def both(fn):
        return bool(all(fn(split) for split in SPLITS))

    s4_ok = {}
    for split in SPLITS:
        m = detail[split]["s4_medians_cres_0000_0050_0200"]
        inversions = [m[i + 1] - m[i] for i in range(2)
                      if m[i + 1] - m[i] > 0]
        s4_ok[split] = len(inversions) <= 1 and all(
            inv <= 0.01 for inv in inversions)
    claims["S1_noise_degradation"] = both(
        lambda sp: med(sp, sigma=0.30) <= med(sp) - 0.25)
    claims["S2_noise_plateau"] = both(
        lambda sp: abs(med(sp, sigma=0.01) - med(sp)) <= 0.05)
    claims["S3_correlation_erosion"] = both(
        lambda sp: med(sp, rho=1.00) <= med(sp, rho=0.00) - 0.03)
    claims["S4_resistance_erosion"] = bool(all(s4_ok.values()))
    claims["S5_interaction"] = both(
        lambda sp: detail[sp]["s5_drop_rho100_medians"]
        >= detail[sp]["s5_drop_rho000_medians"] - 0.02)
    claims["S6_event_survival"] = both(
        lambda sp: cell(sp)["event_rate"] >= 0.90
        and cell(sp, sigma=0.30)["event_rate"] <= 0.10)
    claims["S7_observer_invariant"] = both(
        lambda sp: detail[sp]["observer_global_max_abs_diff"] == 0.0)
    claims["S8_horizon"] = both(
        lambda sp: abs(detail[sp]["s8_median_drift"]) <= 0.05)

    out = {
        "version": "v0.17.0",
        "spec": "prereg_v0.17.0.md (frozen before execution)",
        "scope": "classical toy/metaphor only",
        "grid": {"sigma": SIGMAS, "rho": RHOS, "c_res": C_RES,
                 "cells": len(SIGMAS) * len(RHOS) * len(C_RES),
                 "canonical": CANON, "baseline": BASE},
        "seeds": {"primary": "8100000-8100095",
                  "robustness": "8200000-8200095", "n_per_split": 96,
                  "paired": True,
                  "pilot_disclosure": "timing pilot seeds 999000-999009 "
                                      "run before scoring, excluded",
                  "discarded_first_execution": "2026-12-20 first run "
                      "used setie.run() defaults (geometry=locality, "
                      "inertia=0) instead of canonical BASE; discarded "
                      "as implementation error before scoring, rerun "
                      "on same frozen seeds with BASE; disclosed here"},
        "claims": claims,
        "passed": int(sum(claims.values())), "total": len(claims),
        "contrasts": contrasts, "detail": detail, "cells": cells,
    }
    root = pathlib.Path(__file__).parent
    (root / "results_v0.17.0.json").write_text(
        json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({"claims": claims, "passed": out["passed"],
                      "total": out["total"]}, indent=1))
    for split in SPLITS:
        print(split, {k: round(v["median_diff_of_medians"], 4)
                      for k, v in contrasts[split].items()
                      if "median_diff_of_medians" in v})
        print(split, "event canon/sigma030",
              cell(split)["event_rate"], cell(split, sigma=0.30)["event_rate"],
              "obs_max", detail[split]["observer_global_max_abs_diff"],
              "drift_med", round(detail[split]["s8_median_drift"], 4))


if __name__ == "__main__":
    main()
