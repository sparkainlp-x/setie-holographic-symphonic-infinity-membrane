# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""SETIE v0.15 audit-corrected runner. Classical toy only.

Same arms/bars as v0.14 on fresh seeds; only the two v0.14
checker bugs are corrected (16 v0.8 arms, event latency
convention). v0.14 FAILs stay FAIL forever.
"""
import json
import pathlib

import numpy as np

from entanglement import M
from run_v140 import BASE, run_split
from setie import EVENT_THETA, crystallize_event, run


def corrected_claims(claims):
    doc = json.loads(pathlib.Path(__file__).with_name(
        "results_v0.8.0.json").read_text())
    b6 = bool(M == 8000 and EVENT_THETA == 0.55
              and set(doc) == {"primary", "robustness"})
    for split in doc.values():
        b6 &= bool(split["passed"] == split["total"] == 13
                   and len(split["claims"]) == 13
                   and all(split["claims"].values())
                   and split["observer_maxdiff"] == 0.0
                   and split["chsh"]["chsh_exact"] == 2.0
                   and split["chsh"]["chsh_excess_is_mc_noise"]
                   and split["chsh"]["n_seeds"] == 192
                   and len(split["arms"]) == 16
                   and len(split["contrasts"]) == 9)
    diff = max(float(np.max(np.abs(
        run(s, observer=True, **BASE)["x"] - run(s, **BASE)["x"])))
        for s in range(5300000, 5300016))
    b12 = bool(diff == 0.0
               and crystallize_event([0.54, 0.55, 0.54, 0.55])
               == (False, None)
               and crystallize_event([0.55, 0.55]) == (True, 1)
               and crystallize_event([0.1, 0.6, 0.6, 0.1])
               == (True, 2))
    out = {}
    for name, ok in claims.items():
        key = "B" + name[1:]
        if name.startswith("A6_"):
            ok = b6
        elif name.startswith("A12_"):
            ok = b12
        out[key] = bool(ok)
    return out


def split(seeds):
    r = run_split(seeds)
    r["claims"] = corrected_claims(r["claims"])
    r["passed"] = int(sum(r["claims"].values()))
    r["total"] = len(r["claims"])
    return r


def main():
    out = {"version": "0.15.0",
           "primary": split(range(5300000, 5300096)),
           "robustness": split(range(5400000, 5400096))}
    with open("results_v0.15.0.json", "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    lines = ["<!-- SPDX-License-Identifier: AGPL-3.0-only -->",
             "<!-- Copyright (c) 2026 Jean-Francois Brisson "
             "(Spark AI NLP) -->", "",
             "# SETIE v0.15.0 results — audit corrected", "",
             "Classical toy/metaphor only. Same bars as v0.14, "
             "fresh seeds, two checker bugs corrected; v0.14 "
             "FAILs (A6/A12) stay FAIL forever.", ""]
    for name in ("primary", "robustness"):
        r = out[name]
        lines.append(f"## {name}: {r['passed']}/{r['total']}")
        for arm, v in r["geometry_cryst"].items():
            lines.append(f"- {arm}: cryst {v:.3f}")
        for arm, v in r["noise"].items():
            lines.append(
                f"- {arm}: cryst {v['crystallized']:.3f} "
                f"exceed_frac {v['exceed_frac']:.4f} "
                f"max_abs_x {v['max_abs_x']:.3f}")
        lines.append(f"- default_identical {r['default_identical']}")
        for claim, ok in r["claims"].items():
            lines.append(f"- {'PASS' if ok else 'FAIL'} {claim}")
        lines.append("")
    with open("results_v0.15.0.md", "w") as fh:
        fh.write("\n".join(lines))
    print(out["primary"]["passed"], out["robustness"]["passed"],
          "of", out["primary"]["total"])


if __name__ == "__main__":
    main()
