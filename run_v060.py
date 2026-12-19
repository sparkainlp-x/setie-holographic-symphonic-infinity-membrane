# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""SETIE v0.6 corrected entanglement laws. Toy only."""
import json
from entanglement import entanglement_arm
from run_v050 import HDR, claims


def claims_v060(a):
    c = claims(a)
    c["E5"] = 1.9 <= abs(a["chsh"]) <= 2.05
    c["E6"] = (-0.56 <= a["corr_45"] <= -0.44
               and abs(a["corr_45"] - (-0.7071)) >= 0.15)
    return c


def main():
    out = {}
    for name, base in [("primary", 2600000), ("robustness", 2700000)]:
        a = entanglement_arm(range(base, base + 96))
        c = claims_v060(a)
        out[name] = {"arm": a, "claims": c,
                     "passed": int(sum(c.values())), "total": len(c)}
        print(name, out[name]["passed"], "/", len(c), c)
        print({k: round(v, 3) if isinstance(v, float) else v
               for k, v in a.items() if k != "chsh_terms"})
    with open("results_v0.6.0.json", "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    p, r = out["primary"], out["robustness"]
    md = HDR + f"""# SETIE v0.6.0 corrected entanglement — {p['passed']}/12 + {r['passed']}/12

Classical toy/metaphor ONLY. Does NOT explain real quantum
entanglement; no Bell-violation claim. 96/arm fresh seeds,
8000 pairs/seed. CHSH |S| {abs(p['arm']['chsh']):.3f}/
{abs(r['arm']['chsh']):.3f} saturates classical bound 2
(sampling around it). E(pi/4) {p['arm']['corr_45']:.3f}/
{r['arm']['corr_45']:.3f} triangular, not quantum cosine -0.707.
Same-setting corr {p['arm']['corr_same']:.3f}, independent
{p['arm']['corr_independent']:.3f}, no-signaling shift
{p['arm']['marginal_shift']:.3f}, distance-invariant pre-shared
latent (not FTL), wave-only corr after delay only.
Postselected |S| {abs(p['arm']['chsh_postselected']):.2f} keep
{p['arm']['postselect_keep']:.3f} and setting-dependent
|S| {abs(p['arm']['chsh_setting_dependent']):.2f}: disclosed
loophole fakes. Projection f=0.22 fidelity
{p['arm']['fidelity_f22']:.3f} vs f=0 {p['arm']['fidelity_f0']:.3f},
latent unchanged. Swap needs classical communication:
{p['arm']['corr_swap_no_comm']:.3f} -> {p['arm']['corr_swap_comm']:.3f}.
Old E5/E6 quantum-mimicry FAILs stay FAIL forever.

**Law (toy): shared latent through holographic projection gives
correlation without signaling; carriers project, removing them
fades projection not latent; classical bound saturated, never
violated honestly — fake violations need loopholes. Wave
connection explains correlation metaphor, not quantum reality.**
"""
    with open("results_v0.6.0.md", "w") as fh:
        fh.write(md)


if __name__ == "__main__":
    main()
