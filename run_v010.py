# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""SETIE v0.1.0 scored run. Toy/metaphor only."""
import json
import numpy as np
from setie import LEVELS, arm, distribution_stats, evolve, level_pattern, shape_metrics

ARMS = {
    "full": {}, "f0": {"f": 0}, "observer": {"observer": True},
    "no_knowing": {"knowing": False}, "no_repair": {"repair": "none"},
    "random_repair": {"repair": "random_dose"},
    "open": {"portal_mode": "open"}, "no_portal": {"portal_mode": "none"},
    "proxy": {"reward": "proxy"}, "individual": {"reward": "individual"},
    "euclid": {"geometry": "euclid"}, "long": {"schedule": "long"},
    "shuffled": {"schedule": "shuffled"}, "static": {"schedule": "static"},
    "age8": {"age": 8}, "det": {"det": 0.3},
    "avatar_rm": {"remove_after": True},
    "unlocked_rm": {"avatar_lock": False, "remove_after": True},
    "clustered": {"layout": "clustered"},
    "against": {"f_against": 0.05}, "common": {"c": 0.10},
    "f005": {"f": 0.05}, "f014": {"f": 0.14},
    "base": {"knowing": False, "repair": "none", "reward": "none"},
    "k_only": {"repair": "none", "reward": "none"},
    "r_only": {"knowing": False, "reward": "none"},
    "s_only": {"knowing": False, "repair": "none"},
}


def evaluate(seeds, evo_seed):
    a = {k: arm(seeds, **kw) for k, kw in ARMS.items()}
    lv = {l: arm(seeds, level=l) for l in LEVELS}
    bounds = [shape_metrics(level_pattern(l))["boundary"] for l in LEVELS]
    corr = float(np.corrcoef(bounds, [lv[l]["crystallized"]
                                      for l in LEVELS])[0, 1])
    plain = evolve(evo_seed, preserve=False)
    pres = evolve(evo_seed, preserve=True)
    band = distribution_stats(a["unlocked_rm"]["post_per_seed"])
    c = lambda k: a[k]["crystallized"]
    superadd = (c("full") - c("base") - sum(c(k) - c("base")
                                            for k in ("k_only", "r_only",
                                                      "s_only")))
    claims = {
        "U1": abs(c("observer") - c("full")) == 0 and a["f0"]["event"] == 0,
        "U2": c("full") - c("no_knowing") >= 0.30,
        "U3": c("full") - c("random_repair") >= 0.005 and c("full") - c("no_repair") >= 0.01,
        "U4": c("full") - c("open") >= 0.15 and c("full") - c("no_portal") >= 0.03,
        "U5": c("full") - c("proxy") >= 0.30 and a["proxy"]["order"] > a["full"]["order"] and c("full") - c("individual") >= 0.10,
        "U6": c("full") - c("euclid") >= 0.02,
        "U7": c("full") - c("long") >= 0.20 and c("full") - c("static") >= 0.02 and abs(c("full") - c("shuffled")) <= 0.03,
        "U8": c("full") - c("age8") >= 0.10 and c("full") - c("det") >= 0.03,
        "U9": a["avatar_rm"]["post_final"] - a["unlocked_rm"]["post_final"] >= 0.10 and a["avatar_rm"]["recovered_rate"] - a["unlocked_rm"]["recovered_rate"] >= 0.50,
        "U10": c("full") - c("clustered") >= 0.30 and c("f005") < 0.20 and c("f014") > 0.75,
        "U11": lv["rock"]["crystallized"] > lv["human"]["crystallized"] > lv["insect"]["crystallized"] and corr < -0.70 and a["full"]["unique_notes"] - a["proxy"]["unique_notes"] >= 2,
        "U12": pres["unique_frac"] - plain["unique_frac"] >= 0.10 and pres["champion_fitness"] >= plain["champion_fitness"] - 0.10,
        "U13": superadd > 0.05,
        "U14": c("full") - c("against") >= 0.05 and c("full") - c("common") >= 0.15 and a["full"]["source_overlap"] > 0.65 and a["proxy"]["wrong_overlap"] > 0.65 and band["sd"] < 0.06 and band["bimodality_coefficient"] < 0.555,
    }
    summary = {k: {kk: round(vv, 4) for kk, vv in v.items()
                   if isinstance(vv, float)} for k, v in a.items()}
    return {"claims": {k: bool(v) for k, v in claims.items()},
            "pass": int(sum(claims.values())), "arms": summary,
            "levels": {l: round(lv[l]["crystallized"], 4) for l in LEVELS},
            "boundary_corr": round(corr, 4),
            "superadditivity": round(float(superadd), 4),
            "evolve_plain": plain, "evolve_preserve": pres, "band": band}


if __name__ == "__main__":
    out = {"primary": evaluate(range(800000, 800048), 4242),
           "robustness": evaluate(range(900000, 900048), 777)}
    with open("results_v0.1.0.json", "w") as fh:
        json.dump(out, fh, indent=1)
    for name, r in out.items():
        print(name, r["pass"], "/14",
              [k for k, v in r["claims"].items() if not v])
        print(" full", r["arms"]["full"]["crystallized"],
              "euclid", r["arms"]["euclid"]["crystallized"],
              "static", r["arms"]["static"]["crystallized"],
              "levels", r["levels"], "superadd", r["superadditivity"])
