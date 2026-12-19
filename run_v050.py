# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""SETIE v0.5 entanglement metaphor scored run. Toy only."""
import json
from entanglement import entanglement_arm

HDR = ("# SPDX-License-Identifier: AGPL-3.0-only\n"
       "# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)\n\n")


def claims(a):
    return {
        "E1": a["corr_same"] <= -0.98 and abs(a["corr_independent"]) <= 0.05,
        "E2": a["marginal_shift"] <= 0.02,
        "E3": abs(a["corr_d100"] - a["corr_d0"]) <= 0.03,
        "E4": abs(a["corr_wave_before"]) <= 0.05
              and a["corr_wave_after"] <= -0.98,
        "E5": abs(a["chsh"]) >= 2.2,
        "E6": abs(a["corr_45"] - (-0.7071)) <= 0.05,
        "E7": abs(a["chsh_postselected"]) >= 3.5
              and a["postselect_keep"] <= 0.35,
        "E8": abs(a["chsh_setting_dependent"]) >= 3.5,
        "E9": abs(a["corr_same"]) - abs(a["corr_noise"]) >= 0.4
              and abs(a["corr_repaired"]) >= 0.9,
        "E10": a["fidelity_f22"] >= 0.58 and a["fidelity_f0"] <= 0.52
               and a["latent_unchanged"] >= 1.0,
        "E11": abs(a["corr_swap_no_comm"]) <= 0.05
               and abs(a["corr_swap_comm"]) >= 0.9,
        "E12": a["fidelity_f0"] <= 0.52 and 0.48 <= a["marginal_a"] <= 0.52,
    }


def main():
    out = {}
    for name, base in [("primary", 2400000), ("robustness", 2500000)]:
        a = entanglement_arm(range(base, base + 96))
        c = claims(a)
        out[name] = {"arm": a, "claims": c,
                     "passed": int(sum(c.values())), "total": len(c)}
        print(name, out[name]["passed"], "/", len(c),
              {k: round(v, 3) if isinstance(v, float) else v
               for k, v in a.items() if k != "chsh_terms"})
        print(" claims", c)
    with open("results_v0.5.0.json", "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    p, r = out["primary"], out["robustness"]
    md = HDR + f"""# SETIE v0.5.0 entanglement metaphor — {p['passed']}/12 + {r['passed']}/12

Classical toy/metaphor ONLY. Does NOT explain real quantum
entanglement; no Bell-violation claim. 96/arm, 8000 pairs/seed.
Shared latent same-setting corr {p['arm']['corr_same']:.3f}/
{r['arm']['corr_same']:.3f}, independent
{p['arm']['corr_independent']:.3f}; no-signaling marginal shift
{p['arm']['marginal_shift']:.3f}; distance-invariant (pre-shared,
not FTL); wave-only corr only after propagation delay.
CHSH dichotomic |S| {abs(p['arm']['chsh']):.3f}/
{abs(r['arm']['chsh']):.3f} — saturates classical bound 2.
E(pi/4) {p['arm']['corr_45']:.3f}/{r['arm']['corr_45']:.3f}:
triangular, not quantum cosine -0.707.
Postselected |S| {abs(p['arm']['chsh_postselected']):.2f} keep
{p['arm']['postselect_keep']:.3f} and setting-dependent
|S| {abs(p['arm']['chsh_setting_dependent']):.2f} are disclosed
loophole fakes. Projection fidelity f=0.22
{p['arm']['fidelity_f22']:.3f}, f=0 {p['arm']['fidelity_f0']:.3f},
latent unchanged. Swap no-comm
{p['arm']['corr_swap_no_comm']:.3f}, with classical communication
{p['arm']['corr_swap_comm']:.3f}.
FAILs kept: {sorted(k for k, v in p['claims'].items() if not v)}
primary, {sorted(k for k, v in r['claims'].items() if not v)}
robustness.
"""
    with open("results_v0.5.0.md", "w") as fh:
        fh.write(md)


if __name__ == "__main__":
    main()
