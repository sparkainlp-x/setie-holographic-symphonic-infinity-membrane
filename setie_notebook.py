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
