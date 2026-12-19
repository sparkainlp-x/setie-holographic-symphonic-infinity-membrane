# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""SETIE v0.10 corrected collision + spin scoring.
Frozen spec prereg_v0.10.0.md. Classical toy/metaphor only."""
import json

import numpy as np

from collision import collision_arm, collision_run
from run_v090 import ARMS

SPIN_ARMS = {
    "spin_match": {"spin_cold": 0.3, "spin_hot": 0.3},
    "spin_opp": {"spin_cold": 0.3, "spin_hot": -0.3},
    "spin_det_p15": {"spin_cold": 0.3, "spin_hot": 0.15},
    "spin_det_m15": {"spin_cold": 0.3, "spin_hot": -0.15},
    "spin_det_m60": {"spin_cold": 0.3, "spin_hot": -0.6},
    "spin_det_m90": {"spin_cold": 0.3, "spin_hot": -0.9},
    "cool_opp": {"cooling": True, "spin_cold": 0.3, "spin_hot": -0.3},
}


def score(seeds):
    arms = dict(ARMS); arms.update(SPIN_ARMS)
    a = {n: collision_arm(seeds, **kw) for n, kw in arms.items()}
    g = a["gated"]; sm = a["spin_match"]; so = a["spin_opp"]
    obs_diff = max(float(np.max(np.abs(
        collision_run(s)["x"] - collision_run(s, observer=True)["x"])))
        for s in list(seeds)[:32])
    spin_sym_diff = max(float(np.max(np.abs(
        collision_run(s, spin_cold=0.3, spin_hot=-0.3)["x"]
        - collision_run(s, spin_cold=-0.3, spin_hot=0.3)["x"])))
        for s in list(seeds)[:32])
    claims = {
        "M1": g["pre_cold"] - g["pre_hot"] >= 0.30,
        "M2": g["crystallized"] >= 0.58 and g["event"] >= 0.90,
        "M3": (g["crystallized"] - a["none"]["crystallized"] >= 0.01
               and g["interface_debris"]
               <= a["none"]["interface_debris"] - 0.05),
        "M4": 0 <= g["crystallized"] - a["open"]["crystallized"] <= 0.02,
        "M5": (g["crystallized"] >= a["scattered"]["crystallized"] + 0.02
               and a["scattered"]["crystallized"]
               >= a["clustered"]["crystallized"] + 0.15),
        "M6": g["crystallized"] >= a["interface_car"]["crystallized"] + 0.08,
        "M7": (g["balanced"] >= a["proxy"]["balanced"] + 0.08
               and g["cryst_hot"] >= a["proxy"]["cryst_hot"] + 0.08
               and a["proxy"]["cryst_cold"] >= 0.95),
        "M8": (a["cooling"]["cryst_hot"] >= g["cryst_hot"] + 0.30
               and a["cooling"]["debris_final"] <= 0.15),
        "M9": (a["hot010"]["cryst_hot"] > a["hot020"]["cryst_hot"]
               > g["cryst_hot"] > a["hot045"]["cryst_hot"]),
        "M10": (obs_diff == 0.0 and a["f0"]["event"] == 0
                and a["f0"]["crystallized"] <= 0.15),
        "M11": (a["warmwarm"]["crystallized"] > g["crystallized"]
                and g["cryst_cold"] >= a["warmwarm"]["cryst_cold"] + 0.10),
        "M12": (sm["crystallized"] >= so["crystallized"] + 0.02
                and sm["interface_debris"] <= so["interface_debris"] - 0.03
                and sm["spin_factor_mean"] == 1.0
                and abs(so["spin_factor_mean"]) <= 0.10),
        "M13": (all(sm["crystallized"] >= a[n]["crystallized"] + 0.02
                    for n in ("spin_det_p15", "spin_det_m15",
                              "spin_det_m60", "spin_det_m90"))
                and spin_sym_diff == 0.0),
        "M14": (g["debris_final"] <= g["debris_peak_post"] - 0.02
                and a["permuted"]["cryst_hot"] <= g["cryst_hot"] - 0.05
                and a["coldcold"]["crystallized"] >= 0.80
                and a["hothot"]["event"] <= 0.10),
    }
    summary = {n: {k: round(v, 6) for k, v in arm.items()
                   if not k.endswith("per_seed")}
               for n, arm in a.items()}
    return {"claims": {k: bool(v) for k, v in claims.items()},
            "passed": int(sum(claims.values())), "total": len(claims),
            "observer_max_diff": obs_diff,
            "spin_symmetry_max_diff": spin_sym_diff, "arms": summary}


def main():
    out = {"version": "0.10.0",
           "primary": score(range(4300000, 4300096)),
           "robustness": score(range(4400000, 4400096))}
    with open("results_v0.10.0.json", "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    lines = ["<!-- SPDX-License-Identifier: AGPL-3.0-only -->",
             "<!-- Copyright (c) 2026 Jean-Francois Brisson "
             "(Spark AI NLP) -->", "",
             "# SETIE v0.10.0 results — corrected collision + spin "
             "(toy only)", "",
             "Classical toy/metaphor only; no CERN/particle/spin "
             "claim. 96/arm/split, paired fresh seeds. v0.9 FAILs "
             "K4/K6/K7/K11 stay FAIL forever.", ""]
    for split in ("primary", "robustness"):
        r = out[split]
        lines += [f"## {split}: {r['passed']}/{r['total']}", ""]
        for k, v in r["claims"].items():
            lines.append(f"- {k}: {'PASS' if v else 'FAIL'}")
        lines += ["", "| arm | cryst | cold | hot | balanced | event | "
                  "debris | interface debris | spin factor |",
                  "|---|---|---|---|---|---|---|---|---|"]
        for n, arm in r["arms"].items():
            lines.append(
                f"| {n} | {arm['crystallized']:.3f} | "
                f"{arm['cryst_cold']:.3f} | {arm['cryst_hot']:.3f} | "
                f"{arm['balanced']:.3f} | {arm['event']:.3f} | "
                f"{arm['debris_final']:.3f} | "
                f"{arm['interface_debris']:.3f} | "
                f"{arm['spin_factor_mean']:.3f} |")
        lines += ["", f"Observer max diff {r['observer_max_diff']}; "
                  f"spin direction-symmetry max diff "
                  f"{r['spin_symmetry_max_diff']}", ""]
    lines += ["Law (toy): cold anchor holds, hot debris anneals "
              "only with cooling/carriers; junction carriers beat "
              "interface-band; proxy wins mean, shared wins hot "
              "rescue; matched spin resonates, opposite spin "
              "cancels at the interface. Watching changes nothing.",
              ""]
    with open("results_v0.10.0.md", "w") as fh:
        fh.write("\n".join(lines))
    print(out["primary"]["passed"], out["robustness"]["passed"],
          "of", out["primary"]["total"])


if __name__ == "__main__":
    main()
