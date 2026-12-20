<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# SETIE v0.18.0 — release notes (copy-ready)

Title:

```
SETIE v0.18.0 — sensitivity map 6/8 (FAILs kept) + rho mechanism 6/6 (classical toy)
```

Tag: `v0.18.0` · Target: main (release-prep commit) · Date: 2026-12-20

Notes (paste exact):

```
SETIE — Holographic Symphonic Geometric Crystallize Infinity Membrane
Classical toy simulation / metaphor only. Measured. Not claimed.

Carriers hold light. Watching changes nothing. Joining flips the village.

This release carries the v0.17 frozen sensitivity map and the
v0.18 mechanism run that explains its two FAILs.

Measured v0.17 (210-cell grid sigma x rho x c_res, fresh paired
seeds n=96/split): 6/8, S3/S5 FAIL kept.
- Noise plateau to sigma=0.06, erosion 0.10, cliff 0.20, flood
  0.30 (median 0.343/0.323 vs canonical 0.797/0.801)
- S3 FAIL: correlation rho inert at canonical sigma
  (+0.001/+0.003, bar -0.03)
- S5 FAIL: flood interaction flips sign between splits
- Resistance c_res steepest axis: 0.861 -> 0.797 -> 0.168
- Observer diff exactly 0.0 in all 420 cell-splits
- Horizon drift median +0.008/+0.009

Measured v0.18 (fresh paired seeds n=128/split): 6/6.
- Rho trades correlation, not noise power: per-site Var=sigma^2
  for every rho; canonical medians 0.797 across rho
- Under flood, common-mode noise is all-or-nothing: IQR ~28x
  wider at rho=1, bimodal tails (high >0.55: 28.9%/30.5%;
  low <0.25: 57.8%/49.2%); median is the wrong statistic and
  the S5 sign flip is explained
- Corrected law: rho inert at canonical, distributional
  widening under flood. No median protection/erosion law claimed.

Root tests 90/90; historical FAILs kept in the permanent ledger.
Audit gates G1-G5 PASS; CHSH |S| = 2.000 classical bound
saturated, never violated; paired audit n=64 C2 delta 0.351
CI95 [0.338, 0.358], C3 delta 0.373 CI95 [0.364, 0.377].

No claim about water, holograms, consciousness, life, DNA, quantum
entanglement, SETI, teleportation, or any living system. Frozen
internal specifications; same-session caveat in PAPER.md 5.1.
Independent replication invited — REPLICATION_INVITE.md,
REPRODUCIBILITY.md.
Changelog: CHANGELOG.md · Checksums: SHA256SUMS.txt · Cite: CITATION.cff

Jean-Francois Brisson, Spark AI NLP, Fredericton, NB, Canada (disability-led)
AGPL-3.0-only · sparkainlpx.xyz
```
