<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# SETIE v0.17.0 sensitivity map — results

Executed 2026-12-20 from frozen `prereg_v0.17.0.md`, exactly as
specified: full joint grid sigma x rho x c_res (7 x 6 x 5 = 210
cells), fresh disjoint paired seeds primary 8100000-8100095 /
robustness 8200000-8200095 (n=96 per split), canonical point
sigma=0.03, rho=0.50, c_res=0.050 on the canonical baseline
(geometry="hex", inertia=2.0, scattered, champion). Runner:
`run_v170.py` (~10 min, 4 processes). Full grid + per-seed values:
`results_v0.17.0.json`. Classical toy/metaphor only.

Disclosure: a first execution the same day used `setie.run()`
defaults (geometry="locality", inertia=0) instead of the canonical
baseline; it was discarded as an implementation error before
scoring and rerun on the same frozen seeds with the canonical
baseline. Timing pilot seeds 999000-999009 were run before scoring
and excluded. Same-session caveat (PAPER.md section 5.1) applies:
frozen internal specification, not a registered preregistration.

## Score: 6/8 — S3 and S5 FAIL, kept FAIL

| Claim | Bar (frozen) | Primary | Robustness | Verdict |
|---|---|---|---|---|
| S1 noise degradation | median sigma=0.30 at least 0.25 below sigma=0.03 | 0.343 vs 0.797 (diff -0.455) | 0.323 vs 0.801 (diff -0.478) | PASS |
| S2 noise plateau | sigma 0.01 vs 0.03 within 0.05 | +0.001 | +0.001 | PASS |
| S3 correlation erosion | rho=1.00 at least 0.03 below rho=0.00 | +0.001 | +0.003 | **FAIL** |
| S4 resistance erosion | monotone c_res 0 -> 0.05 -> 0.20 | 0.861 -> 0.797 -> 0.168 | 0.863 -> 0.801 -> 0.167 | PASS |
| S5 interaction | sigma drop at rho=1.00 >= drop at rho=0.00 - 0.02 | 0.382 vs 0.464 | 0.501 vs 0.467 | **FAIL** (primary) |
| S6 event survival | event >= 0.90 canonical, <= 0.10 at sigma=0.30 | 1.000 / 0.000 | 1.000 / 0.000 | PASS |
| S7 observer invariant | diff exactly 0.0 every cell | 0.0 (210 cells) | 0.0 (210 cells) | PASS |
| S8 horizon | abs median drift cryst(60)-cryst(30) <= 0.05 | +0.008 CI95 [0.006, 0.011] | +0.009 CI95 [0.006, 0.010] | PASS |

Headline paired deltas (median paired delta, bootstrap CI95,
n=96/split; full table in JSON): S1 -0.451 [-0.479, -0.428] /
-0.476 [-0.488, -0.448]; S2 +0.001 [+0.001, +0.003] /
-0.001 [-0.002, +0.002]; S3 -0.000 [-0.003, +0.003] /
+0.000 [-0.001, +0.003]; S4 (0.05-0) -0.062 [-0.067, -0.059] /
-0.062 [-0.065, -0.057], (0.20-0.05) -0.631 [-0.635, -0.623] /
-0.635 [-0.638, -0.633].

## What the map says (toy only)

- Noise: plateau to sigma=0.06 (0.792/0.795), erosion at 0.10
  (0.762/0.767), cliff at 0.20 (0.538/0.520, event 0.58/0.64),
  flood at 0.30 (0.343/0.323, event 0). Event rate 1.000 through
  sigma=0.10.
- Correlation rho is inert at canonical noise: rho sweep medians
  0.797-0.799 / 0.800-0.803 across rho 0 -> 1. S3's erosion law is
  false at sigma=0.03 and stays FAIL forever.
- Under flood (sigma=0.30), rho=1.00 median is 0.416 primary vs
  0.333 at rho=0.00, but 0.302 robustness vs 0.333 — the
  interaction flips sign between splits (bimodal flood outcomes,
  wide paired CIs). S5 as frozen is false; no protection law is
  claimed from one split.
- Resistance c_res is the steepest axis: 0.861/0.863 at 0,
  0.797/0.801 canonical, 0.670/0.684 at 0.10, collapse
  0.168/0.167 at 0.20.
- Horizon drift is small and positive: median +0.008/+0.009,
  bounded fluctuation, consistent with the v0.16 paired audit
  (+0.009).
- Observer diff exactly 0.0 in all 420 cell-splits (40,320 paired
  observer runs).

Corrected-claim candidate for a future version (fresh disjoint
seeds, new frozen bars; not run here): rho inert at canonical
sigma; flood interaction is split-unstable/bimodal, so any
correlation-protection claim needs a distributional bar, not a
median bar.

Measured. Not claimed. From Fredericton, disability-led.
No one left behind.
