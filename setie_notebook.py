# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""SETIE notebook (script twin). Toy/metaphor only."""
from setie import LEVELS, arm

seeds = range(20261218, 20261218 + 48)
for name, kw in [("full", {}), ("observer", {"observer": True}),
                 ("no_knowing", {"knowing": False}),
                 ("open_portals", {"portal_mode": "open"}),
                 ("proxy", {"reward": "proxy"}),
                 ("euclid", {"geometry": "euclid"}),
                 ("static", {"schedule": "static"}),
                 ("no_carriers", {"f": 0})]:
    a = arm(seeds, **kw)
    print(name, round(a["crystallized"], 3), "event", round(a["event"], 3),
          "notes", round(a["unique_notes"], 2))
for lv in LEVELS:
    print(lv, round(arm(seeds, level=lv)["crystallized"], 3))
print("Carriers hold the light. Watching changes nothing.")

print("--- membrane vibration ---")
for name, kw in [("base", {}), ("inertia2", {"inertia": 2.0}),
                 ("inertia4_flood", {"inertia": 4.0}),
                 ("freq0.03", {"inertia": 0.9, "vib_amp": 1.5,
                               "vib_freq": 0.03}),
                 ("freq0.25", {"inertia": 0.9, "vib_amp": 1.5,
                               "vib_freq": 0.25}),
                 ("slow_damped", {"vib_amp": 1.5, "vib_freq": 0.03,
                                  "vib_damping": 0.2})]:
    a = arm(seeds, **kw)
    print(name, round(a["crystallized"], 3),
          "higher", round(a["higher_state"], 3),
          "lat", round(a["censored_latency"], 1))

print("--- entanglement metaphor (toy, not quantum) ---")
from entanglement import entanglement_arm
a = entanglement_arm(range(20261218, 20261218 + 16))
for k in ["corr_same", "corr_independent", "corr_45", "chsh",
          "chsh_postselected", "postselect_keep", "marginal_shift",
          "fidelity_f22", "fidelity_f0", "corr_swap_no_comm",
          "corr_swap_comm"]:
    print(k, round(a[k], 3))
print("Classical bound saturated, never violated honestly.")

print("--- hexagons superposition junctions ---")
from hexagons import hexagon_arm
ha = hexagon_arm(range(20261218, 20261218 + 16))
for k in ["cryst_cross", "cryst_hex", "cryst_hex_rock",
          "cryst_junction_layout", "overlap_dominant",
          "tie_fraction_equal", "junction_pair_corr"]:
    print(k, round(ha[k], 3))

print("--- v0.8 hardening audit matrix (toy) ---")
import numpy as np
from setie import run
BASE = dict(geometry="hex", inertia=2.0)
for name, kw in [("A0", dict(BASE)),
                 ("C2_dose_null", dict(BASE, schedule="dose_null")),
                 ("C2_shuffled", dict(BASE, schedule="shuffled")),
                 ("C3_permute", dict(BASE, permute_target=True)),
                 ("C4_junction", dict(BASE, layout="junction")),
                 ("C4_clustered", dict(BASE, layout="clustered")),
                 ("C5_sigma30", dict(BASE, sigma=0.30)),
                 ("L1_gamma0", dict(BASE, knowing=False)),
                 ("L2_mu0", dict(geometry="hex")),
                 ("L3_zeta0", dict(BASE, reward="none")),
                 ("L4_open", dict(BASE, portal_mode="open")),
                 ("L5_no_repair", dict(BASE, repair="none"))]:
    a = arm(seeds, **kw)
    print(name, round(a["crystallized"], 3),
          "higher", round(a["higher_state"], 3))
diff = max(float(np.max(np.abs(run(s, **BASE)["x"]
                               - run(s, observer=True, **BASE)["x"])))
           for s in list(seeds)[:16])
print("C1 observer maxdiff", diff)
e = entanglement_arm(range(20261218, 20261218 + 32))
print("CHSH", round(e["chsh"], 5), "exact", e["chsh_exact"],
      "SE_mc", round(e["chsh_se_mc"], 5),
      "excess_is_mc_noise", e["chsh_excess_is_mc_noise"])

print("--- v0.9/v0.10 cold/hot collision + spin (toy, not CERN) ---")
from collision import collision_arm
cseeds = range(4300000, 4300048)
for name, kw in [("gated_junction", {}),
                 ("open", {"portal_mode": "open"}),
                 ("none", {"portal_mode": "none"}),
                 ("proxy", {"reward": "proxy"}),
                 ("cooling", {"cooling": True}),
                 ("spin_match", {"spin_cold": 0.3, "spin_hot": 0.3}),
                 ("spin_opposite", {"spin_cold": 0.3, "spin_hot": -0.3}),
                 ("warm_warm", {"sigma_cold": 0.155,
                                "sigma_hot": 0.155})]:
    a = collision_arm(cseeds, **kw)
    print(name, "cryst", round(a["crystallized"], 3),
          "cold", round(a["cryst_cold"], 3),
          "hot", round(a["cryst_hot"], 3),
          "debris", round(a["debris_final"], 3),
          "spin_factor", round(a["spin_factor_mean"], 3))
print("Matched spin resonates, opposite cancels. Toy only.")

print("--- v0.11 collision audit: grid/dt/ledger/latency (toy) ---")
from collision import collision_arm as _carm
_aseeds = range(4500000, 4500048)
for _name, _kw in [
        ("match", {"spin_cold": 0.3, "spin_hot": 0.3}),
        ("opp", {"spin_cold": 0.3, "spin_hot": -0.3}),
        ("opp_const_mean", {"spin_cold": 0.3, "spin_hot": -0.3,
                            "spin_mode": "constant_mean"}),
        ("opp_scrambled", {"spin_cold": 0.3, "spin_hot": -0.3,
                           "spin_mode": "scrambled"}),
        ("grid40_match", {"spin_cold": 0.3, "spin_hot": 0.3,
                          "n": 40, "layout": "junction_dose"}),
        ("grid40_opp", {"spin_cold": 0.3, "spin_hot": -0.3,
                        "n": 40, "layout": "junction_dose"}),
        ("dt4_match", {"spin_cold": 0.3, "spin_hot": 0.3,
                       "substeps": 4}),
        ("dt4_opp", {"spin_cold": 0.3, "spin_hot": -0.3,
                     "substeps": 4}),
        ("cooling_probe", {"cooling": True, "hf_probe_amp": 0.8}),
        ("cooling_inertia4", {"cooling": True, "inertia": 4.0})]:
    _a = _carm(_aseeds, **_kw)
    print(_name, "cryst", round(_a["crystallized"], 3),
          "ideb", round(_a["interface_debris"], 3),
          "shear", round(_a["shear_grad"], 3),
          "hf_hot", round(_a["hf_frac_hot"], 3),
          "ledger_resid", f"{_a['ledger_energy_residual_max']:.1e}")
print("Gap sign survives refinement; absolutes scheme-dependent. "
      "Ledger exact, not conserved. Toy only.")

print("--- v0.12/v0.13 holographic network (toy) ---")
from network import network_arm as _narm
_nseeds = range(4700000, 4700024)
for _name, _kw in [
        ("isolated", {"topology": "isolated"}),
        ("ring", {"topology": "ring"}),
        ("star_hub", {"topology": "star"}),
        ("mesh", {"topology": "mesh"}),
        ("smalltown_excluded", {"topology": "smalltown_excluded",
                                "smalltown_sigma": 0.20}),
        ("smalltown_included", {"topology": "ring",
                                "smalltown_sigma": 0.20}),
        ("star_hub_fail", {"topology": "star", "fail_node": 0,
                           "fail_step": 5}),
        ("mesh_hub_fail", {"topology": "mesh", "fail_node": 0,
                           "fail_step": 5}),
        ("big_single_49", {"topology": "isolated", "k": 1, "n": 49})]:
    _a = _narm(_nseeds, portals=0.30, **_kw)
    print(_name, "cryst", round(_a["crystallized"], 3),
          "min_node", round(_a["min_node"], 3),
          "smalltown", round(_a["smalltown"], 3))
print("Network wins inclusion/resilience; bigger single wins the "
      "simple pattern. Toy only, no quantum-network claim.")

print("--- v0.14/v0.15 audit checklist: contracts + sensitivity (toy) ---")
from setie import broadcast_term, cryst_of, run as _run
print("knowing=False broadcast term",
      broadcast_term(np.ones((4, 20, 20)), 0.11, knowing=False,
                     G=100.0, vib_gain=10.0))
print("cryst proximity (far sign-agreeing site excluded)",
      cryst_of(np.array([0.81, 0.10, -0.85, 0.79]), np.ones(4)))
_aseeds = range(5300000, 5300024)
for _local in ("locality", "hex", "euclid"):
    print(_local, {b: round(arm(_aseeds, geometry=_local,
                                inertia=2.0,
                                broadcast_geometry=b)["crystallized"], 3)
                   for b in ("cross", "hex", "euclid")})
for _place in ("post_tanh", "pre_tanh"):
    for _sigma in (0.03, 0.30):
        _rs = [_run(s, geometry="hex", inertia=2.0, sigma=_sigma,
                    noise_placement=_place) for s in _aseeds]
        print(_place, _sigma,
              "cryst", round(float(np.mean(
                  [r["crystallized"] for r in _rs])), 3),
              "exceed_frac", round(float(np.mean(
                  [np.mean(np.abs(r["x"]) > 1.0) for r in _rs])), 4))
print("Defaults bit-identical; sensitivity bounded at canonical "
      "sigma, placement decisive at flood sigma. Toy only.")

print("--- v0.16 statistical rigor: paired contrasts (toy) ---")
import json as _json
from stats_rigor import analyze_records as _analyze
_recs = [_json.loads(_l) for _l in
         open("paired_audit_records.jsonl") if _l.strip()]
_stats = _analyze(_recs, n_boot=1000)
for _name, _c in _stats["contrasts"].items():
    print(_name, "n", _c["n_paired"],
          "median_delta", round(_c["delta_median"], 3),
          "CI95", [round(_v, 3) for _v in _c["ci95_bootstrap_median"]],
          "frac_pos", _c["frac_positive"],
          "p_holm", f"{_c['sign_test_p_holm']:.2e}")
print("dz pairing-inflated; interpret raw deltas. Toy only.")
