<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# SETIE v0.17.0 frozen internal specification — sensitivity map

Frozen BEFORE measuring any v0.17 scored seed. Classical
toy/metaphor only; no claim about nature, consciousness, DNA,
quantum mechanics, or living systems.

## Scope

Sensitivity of the canonical SETIE configuration to three
parameters, varied one grid at a time and jointly:

- `sigma` (post-tanh noise scale):
  [0.00, 0.01, 0.03, 0.06, 0.10, 0.20, 0.30]
- `rho` (noise correlation):
  [0.00, 0.25, 0.50, 0.75, 0.90, 1.00]
- `c_res` (common-mode resistance, field term −4·c_res·h):
  [0.000, 0.025, 0.050, 0.100, 0.200]

Canonical point (v0.16): sigma=0.03, rho=0.50, c_res=0.050.
All other canonical parameters unchanged (C=4, N=20, T=30,
f=0.11, k_pin=3.0, G=3.0, beta weak 0.6 / normal 1.8,
event gate cryst ≥ 0.55 sustained 2 steps).

## Seeds — fresh and disjoint

- Primary: 8100000–8100095 (96 seeds)
- Robustness: 8200000–8200095 (96 seeds)
- Paired: the same seed is used in every grid cell, so every
  contrast against the canonical cell is a paired delta.
- These ranges are disjoint from every scored range used through
  v0.16 (including 192 seeds/arm audit and n=64 paired audit).
- Pilot seeds, if any are run for code debugging, must be
  disclosed by range and excluded from scoring.

## Frozen claims (bars fixed here, before execution)

S1. Noise degradation: median cryst at sigma=0.30 is at least
    0.25 below median cryst at sigma=0.03 (rho, c_res canonical),
    in both splits.
S2. Noise plateau: median cryst at sigma=0.01 and sigma=0.03
    differ by at most 0.05 in both splits (plateau, not cliff).
S3. Correlation erosion: median cryst at rho=1.00 is below
    median cryst at rho=0.00 by at least 0.03 (sigma, c_res
    canonical), in both splits.
S4. Resistance erosion: median cryst decreases monotonically
    across c_res = 0.000 → 0.050 → 0.200 (allow one inversion
    of at most 0.01), in both splits.
S5. Interaction: the sigma 0.03→0.30 drop at rho=1.00 is at
    least as large as the same drop at rho=0.00 minus 0.02
    (correlation does not protect against noise flood).
S6. Event survival region: event rate ≥ 0.90 at the canonical
    cell and ≤ 0.10 at sigma=0.30, in both splits.
S7. Observer invariant holds in every cell: observer diff
    exactly 0.0. Any nonzero diff is a code FAIL, not a result.
S8. Horizon: |median drift cryst(60) − cryst(30)| ≤ 0.05 at
    the canonical cell, both splits (bounded fluctuation).

## Reporting rules

- Every headline delta is reported with paired CI95 and n=96
  per split. No bare point estimates.
- Claim ceiling: superiority language only when the paired CI95
  lower bound is > 0 and n ≥ 30; otherwise publish the
  null/equivalence result with the same prominence.
- Full grid results are published, including cells that
  contradict S1–S8. No peak-seed or peak-cell cherry-picking.
- Stopping rule: no post-hoc threshold adjustment. Any claim
  outside its frozen bar is entered in the permanent FAIL
  ledger, kept FAIL forever, and any corrected claim gets a
  new version with fresh disjoint seeds.
- Same-session caveat applies as in PAPER.md §5.1: this is a
  frozen internal specification, not a registered
  preregistration, unless and until it is deposited with a
  verifiable timestamp before execution. DOI placeholder:
  [DOI — to insert after Zenodo deposit is verified].
- Root tests at freeze time: 62/62 (v0.16.0). New tests added
  for v0.17 must be reported as a new total, not backdated.
