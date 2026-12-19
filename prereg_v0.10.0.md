<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# SETIE v0.10.0 frozen internal specification — corrected collision + spin

Frozen BEFORE measuring v0.10 scored seeds. Classical toy/metaphor
ONLY: "CERN collision", cold/hot, temperature, debris and spin are
labels for coupled lattice membranes. Spin = phase rotation of the
interface coupling, factor cos((w_cold - w_hot) * k) after collision;
cold clockwise w>0, hot counterclockwise w<0. No claim about CERN,
particles, angular momentum, thermodynamics, quantum mechanics,
consciousness, DNA, or any living/physical system.

v0.9.0 scored 9/13 + 9/13. FAILs stay FAIL forever: K4 gate
premium large (measured ~0.004), K6 interface-band carriers beat
scattered (0.473 < 0.587), K7 shared beats proxy on mean
(0.622 < 0.632; proxy cold 1.000 ordered trap, hot 0.263),
K11 gradient beats warm-warm mean (0.622 < 0.668).

Spin pilot disclosed, unscored (seeds 900000-900095, w_cold=+0.3):
matched w_hot=+0.3 factor 1.000 cryst 0.622; opposite -0.3
factor -0.039 cryst 0.590 interface debris 0.340 vs matched 0.270;
detuned +0.15/0/-0.15/-0.6/-0.9 cryst
0.569/0.620/0.575/0.569/0.566; cooling matched 0.855 vs
cooling opposite 0.813.

Scored: primary 4300000-4300095, robustness 4400000-4400095,
96/arm/split, paired. Baseline as v0.9 (hex, inertia 2.0, junction
f=0.11, gated portals, shared, sigma 0.01/0.30, collision step 10).

- M1 gradient: pre_cold - pre_hot >= 0.30
- M2 crystallizes: gated cryst >= 0.58 AND event >= 0.90
- M3 interface transfer: gated-none cryst >= 0.01 AND gated
  interface_debris <= none - 0.05
- M4 corrected gate premium is small: 0 <= gated-open <= 0.02
- M5 junction: junction >= scattered + 0.02 AND scattered >=
  clustered + 0.15
- M6 corrected carrier placement: junction >= interface-band + 0.08
- M7 corrected shared vs proxy: shared balanced >= proxy + 0.08
  AND shared cryst_hot >= proxy + 0.08 AND proxy cryst_cold >= 0.95
  (proxy ordered trap: mean can win, hot rescue loses)
- M8 cooling: cooling cryst_hot >= constant + 0.30 AND debris <= 0.15
- M9 sigma sweep: cryst_hot strictly decreasing 0.10>0.20>0.30>0.45
- M10 observer/carriers: observer diff == 0.0 AND f=0 event == 0
  AND f=0 cryst <= 0.15
- M11 corrected gradient law: warm-warm mean cryst > cold/hot mean
  AND cold anchor cryst_cold >= warm-warm cryst_cold + 0.10
  (gradient preserves anchor; uniform warm balances mean)
- M12 spin resonance vs opposite: matched (+0.3/+0.3) cryst >=
  opposite (+0.3/-0.3) + 0.02 AND matched interface_debris <=
  opposite - 0.03 AND matched spin_factor_mean == 1.0 AND
  |opposite spin_factor_mean| <= 0.10 (cancellation)
- M13 spin sweep + direction symmetry: matched cryst >= each
  detuned w_hot in {+0.15,-0.15,-0.6,-0.9} + 0.02 AND state diff
  (+0.3,-0.3) vs (-0.3,+0.3) == 0.0 exactly (relative spin only)
- M14 debris/controls: debris_final <= debris_peak_post - 0.02 AND
  permuted cryst_hot <= distinct - 0.05 AND cold-cold >= 0.80 AND
  hot-hot event <= 0.10
