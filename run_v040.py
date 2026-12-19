# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""SETIE v0.4.0 corrected vibration laws. Toy/metaphor only."""
import json
from run_v030 import evaluate
from setie import arm


def corrected(seeds):
    seeds = list(seeds)
    r = evaluate(seeds)
    sigma03 = arm(seeds, f=0.08, inertia=0.9, sigma=0.30)
    r["arms"]["sigma03"] = {k: (round(v, 4) if isinstance(v, float)
                                else v)
                            for k, v in sigma03.items()
                            if k not in ("cryst_per_seed",
                                         "post_per_seed")}
    r["claims"]["V8"] = bool(
        r["arms"]["sigma0"]["crystallized"]
        >= r["arms"]["sigma008"]["crystallized"]
        and r["arms"]["sigma0"]["crystallized"]
        - sigma03["crystallized"] >= 0.15)
    r["pass"] = int(sum(r["claims"].values()))
    return r


if __name__ == "__main__":
    out = {"primary": corrected(range(2200000, 2200096)),
           "robustness": corrected(range(2300000, 2300096))}
    with open("results_v0.4.0.json", "w") as fh:
        json.dump(out, fh, indent=1)
    for name, r in out.items():
        print(name, r["pass"], "/12",
              [k for k, v in r["claims"].items() if not v])
        for k in ("base", "inertia2", "inertia4", "freq0.03",
                  "freq0.25", "sigma0", "sigma008", "sigma03"):
            x = r["arms"][k]
            print(" ", k, x["crystallized"], "event", x["event"],
                  "lat", x["censored_latency"],
                  "higher", x["higher_state"])
        print(" level_gain", r["level_gain"])
