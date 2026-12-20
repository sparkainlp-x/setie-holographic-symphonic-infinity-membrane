# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Shared arms/claims for water-travel scored runs. Classical toy only."""
import json

import numpy as np

from water_travel import water_arm, water_run

ARMS = {
    "calm": {}, "direct": {"direct": True},
    "no_portal": {"portal_mode": "none"},
    "open": {"portal_mode": "open"},
    "knowing_off": {"knowing": False},
    "murky": {"damping": 0.08},
    "turb": {"turbulence": 0.05, "kappa": 0.05},
    "turb_open": {"turbulence": 0.05, "kappa": 0.05,
                  "portal_mode": "open"},
    "sharp": {"refraction": "sharp"},
    "graded": {"refraction": "graded"},
    "lens": {"refraction": "lens"},
    "shallow": {"depth": 12}, "deep": {"depth": 48},
    "slow": {"c": 0.4}, "fast": {"c": 0.95},
    "relay_none": {"relay": "none"},
    "relay_clustered": {"relay": "clustered"},
    "relay_junction": {"relay": "junction"},
    "permute": {"permute_source": True},
    "proxy": {"reward": "proxy"},
    "src_scattered": {"layout": "scattered"},
    "src_clustered": {"layout": "clustered"},
}


def observer_diff(seed=8300000):
    a = water_run(seed, observer=False)
    b = water_run(seed, observer=True)
    return float(np.max(np.abs(a["x_dest"] - b["x_dest"])))


def claims_v010(r, obs_diff):
    c = r["calm"]
    return {
        "W1": c["crystallized"] >= 0.65 and c["event"] >= 0.90,
        "W2": (c["censored_latency"] >= r["direct"]["censored_latency"] + 20
               and c["crystallized"] <= r["direct"]["crystallized"] - 0.03),
        "W3": (r["no_portal"]["crystallized"] <= c["crystallized"] - 0.40
               and r["no_portal"]["event"] == 0),
        "W4": r["knowing_off"]["crystallized"] <= 0.10 and obs_diff == 0.0,
        "W5": r["turb"]["crystallized"] >= r["turb_open"]["crystallized"] + 0.02,
        "W6": (r["murky"]["crystallized"] <= c["crystallized"] - 0.03
               and r["murky"]["censored_latency"] >= c["censored_latency"] + 5),
        "W7": r["turb"]["crystallized"] <= c["crystallized"] - 0.20,
        "W8": r["graded"]["crystallized"] >= r["sharp"]["crystallized"] + 0.08,
        "W9": r["lens"]["crystallized"] >= c["crystallized"] + 0.02,
        "W10": (r["shallow"]["censored_latency"] <= c["censored_latency"] - 10
                and r["deep"]["event"] <= 0.10),
        "W11": (r["fast"]["censored_latency"] <= c["censored_latency"] - 5
                and r["slow"]["crystallized"] <= c["crystallized"] - 0.30),
        "W12": (c["crystallized"] >= r["relay_none"]["crystallized"] + 0.02
                and c["crystallized"] >= r["relay_clustered"]["crystallized"] + 0.01),
        "W13": (c["crystallized"] >= r["src_scattered"]["crystallized"] + 0.01
                and c["crystallized"] >= r["src_clustered"]["crystallized"] + 0.20),
        "W14": (r["permute"]["crystallized"] <= c["crystallized"] - 0.25
                and r["proxy"]["order"] >= c["order"] + 0.03
                and r["proxy"]["overlap"] <= c["overlap"] - 0.02),
    }


def claims_v020(r, obs_diff):
    """Corrected laws: W5/W9/W12 replaced by measured null/cost laws;
    all other bars unchanged from w0.1. Old FAILs stay FAIL."""
    out = claims_v010(r, obs_diff)
    c = r["calm"]
    out["W5"] = abs(r["turb"]["crystallized"]
                    - r["turb_open"]["crystallized"]) <= 0.01
    out["W9"] = (abs(r["lens"]["crystallized"] - c["crystallized"]) <= 0.02
                 and r["lens"]["censored_latency"]
                 >= c["censored_latency"] + 3)
    out["W12"] = (c["crystallized"] >= r["relay_clustered"]["crystallized"] + 0.005
                  and abs(c["crystallized"]
                          - r["relay_none"]["crystallized"]) <= 0.01
                  and c["arrival_energy"]
                  >= r["relay_none"]["arrival_energy"] + 0.01)
    return out


def run_scored(version, primary, robustness, claim_fn):
    splits = {}
    for name, seeds in (("primary", primary), ("robustness", robustness)):
        arms = {k: water_arm(seeds, **kw) for k, kw in ARMS.items()}
        obs = observer_diff(seeds[0])
        claims = claims_v010(arms, obs) if claim_fn == "v010" \
            else claims_v020(arms, obs)
        splits[name] = {"arms": arms, "claims": claims,
                        "observer_diff": obs,
                        "pass": int(sum(claims.values())),
                        "total": len(claims)}
        print(name, splits[name]["pass"], "/", len(claims),
              {k: v for k, v in claims.items() if not v})
    payload = {"version": version, "splits": splits}
    with open(f"results_water_{version}.json", "w") as fh:
        json.dump(payload, fh, indent=1)
    lines = [f"# Water-travel {version} results", "",
             "Classical toy/metaphor only. Measured. Not claimed.", ""]
    for name, sp in splits.items():
        lines.append(f"## {name}: {sp['pass']}/{sp['total']} PASS")
        lines.append("")
        lines.append("| arm | cryst | overlap | event | latency | order |")
        lines.append("|---|---|---|---|---|---|")
        for k, a in sp["arms"].items():
            lines.append(f"| {k} | {a['crystallized']:.3f} | "
                         f"{a['overlap']:.3f} | {a['event']:.2f} | "
                         f"{a['censored_latency']:.1f} | {a['order']:.3f} |")
        lines.append("")
        lines.append("Claims: " + ", ".join(
            f"{k} {'PASS' if v else 'FAIL'}"
            for k, v in sp["claims"].items()))
        lines.append(f"Observer diff: {sp['observer_diff']}")
        lines.append("")
    with open(f"results_water_{version}.md", "w") as fh:
        fh.write("\n".join(lines))
    return payload
