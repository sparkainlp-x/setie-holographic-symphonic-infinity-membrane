# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""SETIE v0.8 hardening/audit matrix. Toy only.

A0 baseline, C1-C5 controls, L1-L6 leave-one-out, CHSH guard.
n=192/arm per split (primary+robustness); L6 generation-level
exception n=6 evolve seeds/split, disclosed in prereg_v0.8.0.md.
"""
import json
import math
from multiprocessing import Pool

import numpy as np

from entanglement import entanglement_arm
from run_v050 import HDR
from setie import arm, evolve, run

BASE = dict(geometry="hex", inertia=2.0)
ARMS = {
    "A0": dict(BASE),
    "C1_f0_observer": dict(BASE, f=0, observer=True),
    "C2_dose_null": dict(BASE, schedule="dose_null"),
    "C2_shuffled": dict(BASE, schedule="shuffled"),
    "C3_permute": dict(BASE, permute_target=True),
    "C4_junction": dict(BASE, layout="junction"),
    "C4_clustered": dict(BASE, layout="clustered"),
    "C5_sigma10": dict(BASE, sigma=0.10),
    "C5_sigma20": dict(BASE, sigma=0.20),
    "C5_sigma30": dict(BASE, sigma=0.30),
    "L1_gamma0": dict(BASE, knowing=False),
    "L2_mu0": dict(geometry="hex"),
    "L3_zeta0": dict(BASE, reward="none"),
    "L4_open": dict(BASE, portal_mode="open"),
    "L5_no_repair": dict(BASE, repair="none"),
    "L5_random_repair": dict(BASE, repair="random_dose"),
}


def _evolve_pair(seed):
    return (evolve(seed, preserve=False)["unique_frac"],
            evolve(seed, preserve=True)["unique_frac"])


def paired(a_vals, b_vals):
    d = np.asarray(a_vals, float) - np.asarray(b_vals, float)
    se = float(d.std(ddof=1) / np.sqrt(len(d))) if len(d) > 1 else 0.0
    z = float(d.mean() / se) if se > 0 else float("inf")
    p = math.erfc(abs(z) / math.sqrt(2.0)) if math.isfinite(z) else 0.0
    return {"mean_diff": float(d.mean()), "se": se, "z": z, "p": p}


def bh_fdr(pvals):
    order = np.argsort(pvals)
    q = np.empty(len(pvals))
    prev = 1.0
    for rank in range(len(pvals) - 1, -1, -1):
        i = order[rank]
        prev = min(prev, pvals[i] * len(pvals) / (rank + 1))
        q[i] = prev
    return [float(v) for v in q]


def split(base, evo_base):
    seeds = list(range(base, base + 192))
    arms = {name: arm(seeds, **kw) for name, kw in ARMS.items()}
    # C1 bit-identical observer check on full state buffers
    maxdiff = 0.0
    for s in seeds:
        d = np.max(np.abs(run(s, **BASE)["x"]
                          - run(s, observer=True, **BASE)["x"]))
        maxdiff = max(maxdiff, float(d))
    # C3 extra telemetry
    c3 = [run(s, **ARMS["C3_permute"]) for s in seeds]
    arms["C3_permute"]["cryst_vs_original"] = float(
        np.mean([r["cryst_vs_original"] for r in c3]))
    arms["C3_permute"]["overlap_vs_original"] = float(
        np.mean([r["overlap_vs_original"] for r in c3]))
    arms["C3_permute"]["marginals_preserved_all"] = bool(
        all(r["target_marginals_preserved"] for r in c3))
    # paired contrasts vs A0 (cryst per seed)
    a0 = arms["A0"]["cryst_per_seed"]
    contrasts = {}
    for name in ("C2_dose_null", "C2_shuffled", "L1_gamma0", "L2_mu0",
                 "L3_zeta0", "L4_open", "L5_no_repair",
                 "L5_random_repair"):
        contrasts[name] = paired(a0, arms[name]["cryst_per_seed"])
    qs = bh_fdr([contrasts[k]["p"] for k in contrasts])
    for k, q in zip(contrasts, qs):
        contrasts[k]["q_fdr"] = q
    # C2 fecundity: max(0, cryst-0.50)/dose, dose = f*sum(dwell)
    dose = 0.11 * 30
    fec = lambda vals: [max(0.0, v - 0.50) / dose for v in vals]
    contrasts["C2_fecundity"] = paired(
        fec(a0), fec(arms["C2_dose_null"]["cryst_per_seed"]))
    # L6 diversity (generation-level, disclosed n=6/split)
    evo_seeds = list(range(evo_base, evo_base + 6))
    try:
        with Pool(4) as pool:
            pairs = pool.map(_evolve_pair, evo_seeds)
    except Exception:
        pairs = [_evolve_pair(s) for s in evo_seeds]
    plain = float(np.mean([p[0] for p in pairs]))
    pres = float(np.mean([p[1] for p in pairs]))
    chsh = entanglement_arm(seeds)
    a = arms
    claims = {
        "H1": a["A0"]["crystallized"] >= 0.70
        and a["A0"]["event"] >= 0.90,
        "H2": maxdiff == 0.0 and a["C1_f0_observer"]["event"] == 0.0,
        "H3": contrasts["C2_dose_null"]["mean_diff"] >= 0.10
        and contrasts["C2_fecundity"]["mean_diff"] > 0
        and abs(contrasts["C2_shuffled"]["mean_diff"]) <= 0.03,
        "H4": a["C3_permute"]["crystallized"] <= 0.52
        and a["C3_permute"]["source_overlap"]
        - a["C3_permute"]["overlap_vs_original"] >= 0.02
        and a["C3_permute"]["marginals_preserved_all"],
        "H5": a["C4_junction"]["crystallized"]
        > a["A0"]["crystallized"]
        and a["A0"]["crystallized"]
        >= a["C4_clustered"]["crystallized"] + 0.15,
        "H6": a["A0"]["higher_state"] > a["C5_sigma10"]["higher_state"]
        > a["C5_sigma20"]["higher_state"]
        > a["C5_sigma30"]["higher_state"],
        "H7": contrasts["L1_gamma0"]["mean_diff"] >= 0.10,
        "H8": contrasts["L2_mu0"]["mean_diff"] >= 0.03,
        "H9": contrasts["L3_zeta0"]["mean_diff"] >= 0.03,
        "H10": contrasts["L4_open"]["mean_diff"] >= 0.03,
        "H11": contrasts["L5_no_repair"]["mean_diff"] >= 0.03
        and contrasts["L5_random_repair"]["mean_diff"] >= 0.01,
        "H12": pres - plain >= 0.20,
        "H13": chsh["chsh_exact"] == 2.0
        and chsh["chsh_excess_over_exact"] <= 3.0 * chsh["chsh_se_mc"]
        and abs(chsh["corr_45"] + 0.5) <= 0.02
        and chsh["marginal_shift"] <= 0.02,
    }
    summary = {name: {k: v for k, v in vals.items()
                      if k not in ("cryst_per_seed", "post_per_seed")}
               for name, vals in arms.items()}
    return {"arms": summary, "observer_maxdiff": maxdiff,
            "contrasts": contrasts,
            "L6": {"plain_unique": plain, "preserved_unique": pres,
                   "n_evolve_seeds": len(evo_seeds)},
            "chsh": chsh, "claims": claims,
            "passed": int(sum(claims.values())), "total": len(claims)}


def main():
    out = {"primary": split(3100000, 3101000),
           "robustness": split(3200000, 3201000)}
    for name, r in out.items():
        print(name, r["passed"], "/", r["total"], r["claims"])
        print(" A0", round(r["arms"]["A0"]["crystallized"], 3),
              "event", round(r["arms"]["A0"]["event"], 3),
              "observer_maxdiff", r["observer_maxdiff"],
              "chsh", round(r["chsh"]["chsh"], 5),
              "+/-", round(r["chsh"]["chsh_se_mc"], 5))
    with open("results_v0.8.0.json", "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    p, r = out["primary"], out["robustness"]

    def line(res):
        a, c = res["arms"], res["contrasts"]
        return (
            f"A0 cryst {a['A0']['crystallized']:.3f} event "
            f"{a['A0']['event']:.3f} higher {a['A0']['higher_state']:.3f}. "
            f"C1 observer maxdiff {res['observer_maxdiff']:.1f} exact, "
            f"f=0 event {a['C1_f0_observer']['event']:.3f}. "
            f"C2 dose_null {a['C2_dose_null']['crystallized']:.3f} "
            f"(paired diff {c['C2_dose_null']['mean_diff']:.3f} "
            f"SE {c['C2_dose_null']['se']:.3f} q {c['C2_dose_null']['q_fdr']:.2g}), "
            f"shuffled {a['C2_shuffled']['crystallized']:.3f} "
            f"(diff {c['C2_shuffled']['mean_diff']:+.3f}), fecundity "
            f"diff {c['C2_fecundity']['mean_diff']:.3f}. "
            f"C3 permuted cryst {a['C3_permute']['crystallized']:.3f}, "
            f"overlap perm {a['C3_permute']['source_overlap']:.3f} vs "
            f"orig {a['C3_permute']['overlap_vs_original']:.3f}, "
            f"marginals preserved {a['C3_permute']['marginals_preserved_all']}. "
            f"C4 junction {a['C4_junction']['crystallized']:.3f} > "
            f"scattered {a['A0']['crystallized']:.3f} > clustered "
            f"{a['C4_clustered']['crystallized']:.3f}. "
            f"C5 higher sigma .03/.10/.20/.30 = "
            f"{a['A0']['higher_state']:.3f}/{a['C5_sigma10']['higher_state']:.3f}/"
            f"{a['C5_sigma20']['higher_state']:.3f}/"
            f"{a['C5_sigma30']['higher_state']:.3f}. "
            f"L1-L5 cryst drops "
            + ", ".join(f"{k} {c[k]['mean_diff']:.3f} "
                        f"(SE {c[k]['se']:.3f}, q {c[k]['q_fdr']:.2g})"
                        for k in ("L1_gamma0", "L2_mu0", "L3_zeta0",
                                  "L4_open", "L5_no_repair"))
            + f"; weak-vs-random repair diff "
              f"{c['L5_random_repair']['mean_diff']:.3f}. "
              f"L6 unique preserved {res['L6']['preserved_unique']:.3f} "
              f"vs plain {res['L6']['plain_unique']:.3f} "
              f"(n={res['L6']['n_evolve_seeds']} evolve seeds, disclosed). "
              f"CHSH S {res['chsh']['chsh']:.5f} SE_mc "
              f"{res['chsh']['chsh_se_mc']:.5f}, exact ceiling 2.000, "
              f"excess {res['chsh']['chsh_excess_over_exact']:+.5f} "
              f"flagged MC noise {res['chsh']['chsh_excess_is_mc_noise']}, "
              f"E(pi/4) {res['chsh']['corr_45']:.3f} triangular.")
    md = HDR + f"""# SETIE v0.8.0 scientific hardening / audit matrix — {p['passed']}/13 + {r['passed']}/13

Classical toy/metaphor ONLY. n=192/arm per split (384/arm total),
paired seed manifest; L6 generation-level n=6 evolve seeds/split
disclosed in prereg (192 evolve seeds infeasible). Baseline A0:
hex geometry, inertia=2.0 tuned vibration, gated portals,
champion schedule, shared reward, weak repair, f=0.11.

Primary: {line(p)}

Robustness: {line(r)}

CHSH guard: exact classical ceiling S_exact = 2.000. The v0.5/v0.6
empirical |S| = 2.001 is finite-sample Monte Carlo noise (per-seed
analytic SE ~0.019 at M=8000 pairs; SE of the 192-seed mean
reported above), explicitly flagged, never a bound violation.
Old FAILs (v0.1 locality/schedule, v0.3 stochastic resonance,
v0.5 quantum-like CHSH/cosine) stay FAIL forever.
FAILs kept: {sorted(k for k, v in p['claims'].items() if not v)}
primary, {sorted(k for k, v in r['claims'].items() if not v)}
robustness.
"""
    with open("results_v0.8.0.md", "w") as fh:
        fh.write(md)


if __name__ == "__main__":
    main()
