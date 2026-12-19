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
