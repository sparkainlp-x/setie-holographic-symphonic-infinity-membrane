# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""SETIE v0.2.0 corrected laws. Toy/metaphor only."""
import json
from run_v010 import evaluate
from setie import arm


def corrected(seeds, evo_seed):
    r = evaluate(seeds, evo_seed)
    insect_loc = arm(seeds, level="insect")["crystallized"]
    insect_euc = arm(seeds, level="insect",
                     geometry="euclid")["crystallized"]
    full = r["arms"]["full"]["crystallized"]
    r["insect_locality"] = round(insect_loc, 4)
    r["insect_euclid"] = round(insect_euc, 4)
    r["claims"]["U6"] = bool(
        r["arms"]["euclid"]["crystallized"] - full >= 0.005
        and insect_loc - insect_euc >= 0.01)
    r["claims"]["U7"] = bool(
        r["arms"]["static"]["crystallized"] - full >= 0.02
        and full - r["arms"]["long"]["crystallized"] >= 0.20
        and abs(full - r["arms"]["shuffled"]["crystallized"]) <= 0.03)
    r["pass"] = int(sum(r["claims"].values()))
    return r


if __name__ == "__main__":
    out = {"primary": corrected(range(1000000, 1000096), 5151),
           "robustness": corrected(range(1100000, 1100096), 888)}
    with open("results_v0.2.0.json", "w") as fh:
        json.dump(out, fh, indent=1)
    for name, r in out.items():
        print(name, r["pass"], "/14",
              [k for k, v in r["claims"].items() if not v])
        print(" full", r["arms"]["full"]["crystallized"],
              "euclid", r["arms"]["euclid"]["crystallized"],
              "static", r["arms"]["static"]["crystallized"],
              "insect loc/euc", r["insect_locality"], r["insect_euclid"],
              "levels", r["levels"], "superadd", r["superadditivity"])
