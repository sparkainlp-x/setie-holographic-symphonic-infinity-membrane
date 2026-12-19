# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""SETIE v0.9 cold/hot collision scoring (frozen spec prereg_v0.9.0.md).
Classical toy/metaphor only; no CERN/particle claim."""
import json

import numpy as np

from collision import collision_arm, collision_run

ARMS = {
    "gated": {},
    "open": {"portal_mode": "open"},
    "none": {"portal_mode": "none"},
    "scattered": {"layout": "scattered"},
    "clustered": {"layout": "clustered"},
    "interface_car": {"layout": "interface"},
    "f0": {"f": 0.0},
    "proxy": {"reward": "proxy"},
    "cooling": {"cooling": True},
    "hot010": {"sigma_hot": 0.10},
    "hot020": {"sigma_hot": 0.20},
    "hot045": {"sigma_hot": 0.45},
    "coldcold": {"sigma_hot": 0.01},
    "hothot": {"sigma_cold": 0.30},
    "warmwarm": {"sigma_cold": 0.155, "sigma_hot": 0.155},
    "permuted": {"hot_target": "permuted"},
}


def score(seeds):
    a = {n: collision_arm(seeds, **kw) for n, kw in ARMS.items()}
    g = a["gated"]
    obs_diff = max(float(np.max(np.abs(
        collision_run(s)["x"] - collision_run(s, observer=True)["x"])))
        for s in list(seeds)[:32])
    claims = {
        "K1": g["pre_cold"] - g["pre_hot"] >= 0.30,
        "K2": g["crystallized"] >= 0.58 and g["event"] >= 0.90,
        "K3": (g["crystallized"] - a["none"]["crystallized"] >= 0.01
               and g["interface_debris"]
               <= a["none"]["interface_debris"] - 0.05),
        "K4": g["crystallized"] - a["open"]["crystallized"] >= 0.03,
        "K5": (g["crystallized"] >= a["scattered"]["crystallized"] + 0.02
               and a["scattered"]["crystallized"]
               >= a["clustered"]["crystallized"] + 0.15),
        "K6": a["interface_car"]["crystallized"]
              >= a["scattered"]["crystallized"],
        "K7": g["crystallized"] >= a["proxy"]["crystallized"] + 0.02,
        "K8": (a["cooling"]["cryst_hot"] >= g["cryst_hot"] + 0.30
               and a["cooling"]["debris_final"] <= 0.15),
        "K9": (a["hot010"]["cryst_hot"] > a["hot020"]["cryst_hot"]
               > g["cryst_hot"] > a["hot045"]["cryst_hot"]),
        "K10": (obs_diff == 0.0 and a["f0"]["event"] == 0
                and a["f0"]["crystallized"] <= 0.15),
        "K11": g["crystallized"] > a["warmwarm"]["crystallized"],
        "K12": (a["coldcold"]["crystallized"] >= 0.80
                and a["hothot"]["event"] <= 0.10),
        "K13": (g["debris_final"] <= g["debris_peak_post"] - 0.02
                and a["permuted"]["cryst_hot"] <= g["cryst_hot"] - 0.05),
    }
    summary = {n: {k: round(v, 6) for k, v in arm.items()
                   if not k.endswith("per_seed")}
               for n, arm in a.items()}
    return {"claims": {k: bool(v) for k, v in claims.items()},
            "passed": int(sum(claims.values())), "total": len(claims),
            "observer_max_diff": obs_diff, "arms": summary}


def main():
    out = {"version": "0.9.0",
           "primary": score(range(4100000, 4100096)),
           "robustness": score(range(4200000, 4200096))}
    with open("results_v0.9.0.json", "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    lines = ["<!-- SPDX-License-Identifier: AGPL-3.0-only -->",
             "<!-- Copyright (c) 2026 Jean-Francois Brisson "
             "(Spark AI NLP) -->", "",
             "# SETIE v0.9.0 results — cold/hot collision (toy only)",
             "",
             "Classical toy/metaphor only; no CERN/particle claim. "
             "96/arm/split, paired seeds.", ""]
    for split in ("primary", "robustness"):
        r = out[split]
        lines += [f"## {split}: {r['passed']}/{r['total']}", ""]
        for k, v in r["claims"].items():
            lines.append(f"- {k}: {'PASS' if v else 'FAIL'}")
        lines += ["", "| arm | cryst | cold | hot | balanced | event | "
                  "debris | interface debris |", "|---|---|---|---|---|---|---|---|"]
        for n, arm in r["arms"].items():
            lines.append(
                f"| {n} | {arm['crystallized']:.3f} | "
                f"{arm['cryst_cold']:.3f} | {arm['cryst_hot']:.3f} | "
                f"{arm['balanced']:.3f} | {arm['event']:.3f} | "
                f"{arm['debris_final']:.3f} | "
                f"{arm['interface_debris']:.3f} |")
        lines += ["", f"Observer max state diff: "
                  f"{r['observer_max_diff']}", ""]
    lines += ["FAILs stay FAIL forever; corrected claims in v0.10 "
              "with fresh seeds.", ""]
    with open("results_v0.9.0.md", "w") as fh:
        fh.write("\n".join(lines))
    print(out["primary"]["passed"], out["robustness"]["passed"],
          "of", out["primary"]["total"])


if __name__ == "__main__":
    main()
