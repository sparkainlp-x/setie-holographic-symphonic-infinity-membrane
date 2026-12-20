<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# SETIE water-travel w0.2.0 corrected laws (frozen before run)

Classical toy/metaphor only; same model/defaults as w0.1.0.
w0.1.0 scored 11/14 + 11/14 (96/arm/split, seeds 8300000+/
8400000+). FAILs kept forever: W5 gated-beats-open in turbulence
(turb 0.403/0.404 vs turb_open 0.403/0.405 — gate_theta 0.05 is
inert at these amplitudes), W9 lens helps (lens 0.739 vs calm
0.744/0.743, latency 44.2 vs 38.0/37.8 — phase-delay cost, no
fidelity gain), W12 relay regeneration fidelity (scattered
0.744/0.743 vs none 0.741/0.740 vs clustered 0.730/0.730 —
relays raise arrival energy, fidelity is at ceiling).

Corrected claims, fresh seeds primary 8500000-8500095,
robustness 8600000-8600095, 96/arm/split, paired. W1-W4, W6-W8,
W10-W11, W13-W14 bars unchanged from w0.1.0. Replaced:

- W5 corrected (gate inert): |turb - turb_open| cryst <= 0.01
- W9 corrected (lens costs time): |lens - calm| cryst <= 0.02
  AND lens latency >= calm latency + 3
- W12 corrected (relay energy, not fidelity): scattered cryst
  >= relay_clustered + 0.005 AND |scattered - relay_none|
  cryst <= 0.01 AND scattered arrival_energy
  >= relay_none arrival_energy + 0.01

Law candidate: carriers travel through water with delay set by
depth/speed; portals and knowing are necessary; graded refraction
transmits, sharp reflects; murk/turbulence erode; relays add
energy not fidelity; gates/lenses at these settings add nothing.
