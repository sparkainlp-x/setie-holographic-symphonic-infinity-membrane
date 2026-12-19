<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# SETIE v0.9.0 frozen internal specification — cold/hot collision

Frozen BEFORE measuring v0.9 scored seeds. Classical toy/metaphor
ONLY: "CERN collision", cold/hot, temperature and debris are labels
for two coupled lattice membranes (ordered low-sigma vs disordered
high-sigma, interface portals from step 10). No claim about CERN,
particles, thermodynamics, quantum mechanics, consciousness, DNA,
or any living/physical system.

Pilot disclosed, unscored: seeds 900000-900095 (96/arm). Pilot:
gated/junction cryst 0.622 (cold 0.852, hot 0.393; pre 0.814/0.330),
open 0.619, none 0.604, scattered 0.584, clustered 0.294,
interface-carriers 0.462, f=0 0.087, proxy 0.628 (cold 1.000,
hot 0.256), cooling 0.855 (hot 0.856, debris 0.104),
sigma_hot 0.10/0.20/0.30/0.45 hot 0.802/0.560/0.393/0.249,
cold-cold 0.857, hot-hot 0.394 event 0, warm-warm (mean-sigma
matched 0.155/0.155) 0.666, permuted hot 0.217, observer diff 0.0,
debris pre 0.378 peak-post 0.375 final 0.343.

Scored: primary 4100000-4100095, robustness 4200000-4200095,
96/arm/split, paired seed manifest. Baseline: hex, inertia 2.0,
junction carriers f=0.11, gated portals 0.10 gain 1.5, shared
reward, sigma_cold 0.01, sigma_hot 0.30, collision step 10.

- K1 temperature gradient pre-collision: pre_cold - pre_hot >= 0.30
- K2 collision crystallizes: gated cryst >= 0.58 AND event >= 0.90
- K3 interface transfer: gated - none cryst >= 0.01 AND gated
  interface_debris <= none interface_debris - 0.05
- K4 gate premium large: gated - open cryst >= 0.03
- K5 junction carriers: junction >= scattered + 0.02 AND
  scattered >= clustered + 0.15
- K6 interface-band carriers beat scattered: interface >= scattered
- K7 shared beats proxy on mean cryst: shared >= proxy + 0.02
- K8 cooling rescues: cooling cryst_hot >= constant + 0.30 AND
  cooling debris_final <= 0.15
- K9 hot sigma sweep: cryst_hot strictly decreasing over
  sigma_hot = 0.10, 0.20, 0.30, 0.45
- K10 observer/carriers: observer max state diff == 0.0 exactly
  AND f=0 event == 0 AND f=0 cryst <= 0.15
- K11 gradient beats dose-matched warm-warm: cold/hot cryst >
  warm-warm (0.155/0.155) cryst
- K12 symmetric controls: cold-cold cryst >= 0.80 AND hot-hot
  event <= 0.10
- K13 debris anneals: debris_final <= debris_peak_post - 0.02 AND
  permuted-target cryst_hot <= distinct cryst_hot - 0.05

FAILs stay FAIL forever; corrected claims require a new frozen
specification and fresh seeds.
