# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""SETIE v0.7 hexagons/superposition/junctions. Toy only."""
import json
from hexagons import hexagon_arm
from run_v050 import HDR


def claims(a):
    return {
        "H1": a["degree_hex"] > a["degree_cross"]
              and a["degree_hex"] < a["degree_euclid"],
        "H2": abs(a["cryst_hex"] - a["cryst_cross"]) <= 0.03,
        "H3": a["cryst_hex_rock"] - a["cryst_cross_rock"] >= 0.02,
        "H4": a["cryst_hex_insect"] - a["cryst_euclid_insect"] >= 0.01,
        "H5": a["overlap_dominant"] >= 0.95
              and a["tie_fraction_equal"] >= 0.4,
        "H6": abs(a["sample_freq_w08"] - 0.8) <= 0.03
              and a["deterministic_freq"] == 1.0,
        "H7": a["junction_pair_corr"] <= -0.98
              and abs(a["nonjunction_corr"]) <= 0.05
              and a["junction_marginal_shift"] <= 0.02,
        "H8": a["cryst_junction_layout"] - a["cryst_hex"] >= 0.03,
        "H9": a["higher_hex_vib"] - a["higher_hex"] >= 0.05,
        "H10": a["overlap_constructive"]
               - a["overlap_destructive"] >= 0.4,
    }


def main():
    out = {}
    for name, base in [("primary", 2800000), ("robustness", 2900000)]:
        a = hexagon_arm(range(base, base + 96))
        c = claims(a)
        out[name] = {"arm": a, "claims": c,
                     "passed": int(sum(c.values())), "total": len(c)}
        print(name, out[name]["passed"], "/", len(c), c)
        print({k: round(v, 3) if isinstance(v, float) else v
               for k, v in a.items()})
    with open("results_v0.7.0.json", "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    p, r = out["primary"], out["robustness"]
    md = HDR + f"""# SETIE v0.7.0 hexagons/superposition/junctions — {p['passed']}/10 + {r['passed']}/10

Classical toy/metaphor ONLY. Superposition = weighted classical
patterns, not quantum. 96/arm fresh seeds. Hex degree 6 between
cross 4 and euclid 12. Coarse hex {p['arm']['cryst_hex']:.3f}/
{r['arm']['cryst_hex']:.3f} vs cross {p['arm']['cryst_cross']:.3f};
rock hex {p['arm']['cryst_hex_rock']:.3f} vs cross
{p['arm']['cryst_cross_rock']:.3f}; insect hex
{p['arm']['cryst_hex_insect']:.3f} vs euclid
{p['arm']['cryst_euclid_insect']:.3f}. Junction layout
{p['arm']['cryst_junction_layout']:.3f} vs scattered hex
{p['arm']['cryst_hex']:.3f}. Superposition dominant overlap
{p['arm']['overlap_dominant']:.3f}, equal-weight tie fraction
{p['arm']['tie_fraction_equal']:.3f}, sample freq
{p['arm']['sample_freq_w08']:.3f} (weight by construction).
Junction pair corr {p['arm']['junction_pair_corr']:.3f},
non-junction {p['arm']['nonjunction_corr']:.3f}, marginal shift
{p['arm']['junction_marginal_shift']:.3f}. Hex vibration higher
{p['arm']['higher_hex_vib']:.3f} vs base {p['arm']['higher_hex']:.3f}.
FAILs kept: {sorted(k for k, v in p['claims'].items() if not v)}
primary, {sorted(k for k, v in r['claims'].items() if not v)}
robustness.
"""
    with open("results_v0.7.0.md", "w") as fh:
        fh.write(md)


if __name__ == "__main__":
    main()
