# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""SETIE v0.3.0 membrane vibration. Toy/metaphor only."""
import json
from setie import LEVELS, arm, run


def evaluate(seeds):
    seeds = list(seeds)
    a = {}
    a["base"] = arm(seeds)
    a["inertia2"] = arm(seeds, inertia=2.0)
    a["inertia4"] = arm(seeds, inertia=4.0)
    a["f08_base"] = arm(seeds, f=0.08)
    a["f08_inertia"] = arm(seeds, f=0.08, inertia=0.9)
    for fr in (0.03, 0.25, 0.40):
        a[f"freq{fr}"] = arm(seeds, inertia=0.9, vib_amp=1.5,
                              vib_freq=fr)
    a["amp4"] = arm(seeds, inertia=0.9, vib_amp=4.0, vib_freq=0.25)
    a["slow_damped"] = arm(seeds, vib_amp=1.5, vib_freq=0.03,
                           vib_damping=0.2)
    a["slow_flood"] = arm(seeds, vib_amp=1.5, vib_freq=0.03)
    a["sigma0"] = arm(seeds, f=0.08, inertia=0.9, sigma=0.0)
    a["sigma008"] = arm(seeds, f=0.08, inertia=0.9, sigma=0.08)
    a["knowing_off_inertia"] = arm(seeds, knowing=False, inertia=2.0)
    a["f0_vib"] = arm(seeds, f=0, inertia=2.0, vib_amp=1.5,
                      vib_freq=0.25)
    a["locked_inertia"] = arm(seeds, inertia=0.9, remove_after=True)
    a["unlocked_inertia"] = arm(seeds, inertia=0.9, avatar_lock=False,
                                remove_after=True)
    a["locked_base"] = arm(seeds, remove_after=True)
    level_gain, level_freq = {}, {}
    for lv in LEVELS:
        b = arm(seeds, level=lv)["crystallized"]
        i = arm(seeds, level=lv, inertia=0.9)["crystallized"]
        level_gain[lv] = round(i - b, 4)
        lo = arm(seeds, level=lv, inertia=0.9, vib_amp=1.5,
                 vib_freq=0.03)["crystallized"]
        hi = arm(seeds, level=lv, inertia=0.9, vib_amp=1.5,
                 vib_freq=0.25)["crystallized"]
        level_freq[lv] = [round(lo, 4), round(hi, 4)]
    obs_null = (run(seeds[0], inertia=2.0, vib_amp=1.5, vib_freq=0.25,
                    observer=True)["crystallized"]
                == run(seeds[0], inertia=2.0, vib_amp=1.5,
                       vib_freq=0.25)["crystallized"])
    c = lambda k: a[k]["crystallized"]
    claims = {
        "V1": bool(c("inertia2") - c("base") >= 0.08
                   and a["inertia2"]["higher_state"]
                   - a["base"]["higher_state"] >= 0.15),
        "V2": bool(c("inertia2") - c("inertia4") >= 0.08),
        "V3": bool(a["inertia2"]["censored_latency"]
                   <= a["base"]["censored_latency"] - 7),
        "V4": bool(a["f08_inertia"]["event"] >= 0.40
                   and c("f08_inertia") - c("f08_base") >= 0.15),
        "V5": bool(c("freq0.25") - c("freq0.03") >= 0.10
                   and c("freq0.25") >= c("freq0.4")),
        "V6": bool(c("freq0.25") - c("amp4") >= 0.03),
        "V7": bool(c("slow_damped") - c("slow_flood") >= 0.15),
        "V8": bool(c("sigma008") > c("sigma0") + 0.02),
        "V9": bool(sum(level_gain.values()) / len(level_gain) >= 0.04
                   and level_gain["insect"] == min(level_gain.values())),
        "V10": bool(all(v[1] > v[0] for v in level_freq.values())),
        "V11": bool(a["locked_inertia"]["post_final"]
                    - a["unlocked_inertia"]["post_final"] >= 0.10
                    and a["locked_inertia"]["post_final"]
                    - a["locked_base"]["post_final"] >= 0.03),
        "V12": bool(obs_null and a["f0_vib"]["event"] == 0
                    and c("knowing_off_inertia") < c("inertia2") - 0.20),
    }
    arms = {k: {kk: (round(vv, 4) if isinstance(vv, float) else vv)
                for kk, vv in v.items()
                if kk not in ("cryst_per_seed", "post_per_seed")}
            for k, v in a.items()}
    return {"claims": claims, "pass": int(sum(claims.values())),
            "arms": arms, "level_gain": level_gain,
            "level_freq": level_freq, "observer_null": bool(obs_null)}


if __name__ == "__main__":
    out = {"primary": evaluate(range(2000000, 2000096)),
           "robustness": evaluate(range(2100000, 2100096))}
    with open("results_v0.3.0.json", "w") as fh:
        json.dump(out, fh, indent=1)
    for name, r in out.items():
        print(name, r["pass"], "/12",
              [k for k, v in r["claims"].items() if not v])
        for k in ("base", "inertia2", "inertia4", "f08_base",
                  "f08_inertia", "freq0.03", "freq0.25", "freq0.4",
                  "amp4", "slow_flood", "slow_damped", "sigma0",
                  "sigma008"):
            x = r["arms"][k]
            print(" ", k, x["crystallized"], "event", x["event"],
                  "lat", x["censored_latency"],
                  "higher", x["higher_state"])
        print(" level_gain", r["level_gain"])
        print(" level_freq", r["level_freq"])
        print(" post locked/unlocked/base",
              r["arms"]["locked_inertia"]["post_final"],
              r["arms"]["unlocked_inertia"]["post_final"],
              r["arms"]["locked_base"]["post_final"])
