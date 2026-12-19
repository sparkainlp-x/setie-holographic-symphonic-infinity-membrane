<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# SETIE v0.11.0 frozen internal specification — collision audit

Frozen BEFORE measuring v0.11 scored seeds. Classical toy/metaphor
ONLY: "CERN collision", cold/hot, spin, shear, temperature and
debris are labels for coupled lattice membranes. No claim about
CERN, particles, thermodynamics, angular momentum, quantum
mechanics, consciousness, DNA, or any living/physical system.

External audit critique (2026-12-19) asked: (1) is the matched vs
counter-rotation gap (0.626 vs 0.590, interface debris 0.261 vs
0.338) shear-mode transfer or numerical discretization noise /
aliasing — grid and timestep invariance; (2) does cooling restore
coherence without suppressing high-frequency instabilities that
should fail; (3) separate measurement latency from coupling
strength; (4) conservation ledger (energy/momentum residuals) so a
rescued hot membrane cannot hide a boundary leak; (5) name the
exact failure mode the kept FAIL logs caught.

Honest scope, stated up front: the discrete map has no physical
dt and no conserved energy/momentum (tanh dissipation + pinning +
portal driving + noise). Timestep refinement is therefore a
relaxation-substep scheme (m substeps, alpha=1/m, noise
sigma/sqrt(m); m=1 is the original map bit-exactly), run under
both inertia scalings (velocity-scaled and unscaled) because the
inertia term's dt interpretation is ambiguous — absolute values
are expected scheme-dependent, the audit tests whether the
matched/opposite gap sign and debris gap survive. The ledger is
exact accounting (deterministic work + noise work + probe
injection work), not conservation; boundary leak is the periodic
neighbour-mean site-sum residual.

Pilot disclosed, unscored (seeds 900000-900095, 96/arm): match
0.622 / opp 0.590, paired gap 0.032 SE 0.001 frac>0 1.000, ideb
0.270 vs 0.340; const_mean 0.603 ideb 0.363 shear 0.658,
const_rms 0.619 ideb 0.287, scrambled 0.589 ideb 0.433 shear
0.796 (opp shear 0.732, match 0.684; hf_hot 0.213 vs 0.267);
grid dose-matched gaps n=20/30/40: cryst 0.037/0.032/0.022, ideb
0.075/0.054/0.039; dt scaled gaps m=2/4: 0.026/0.027 ideb gaps
0.118/0.137, absolute cryst falls with m; dt unscaled gaps
0.018/0.020 ideb gaps 0.101/0.127, absolute cryst rises and
converges; cooling hf_hot 0.070 vs cold-cold 0.063, checkerboard
probe (amp 0.8 at step 25) checker_amp_hot cooling 0.132 vs
cold-cold 0.123; cooling+inertia4 hf_hot 0.404 velocity 0.418
cryst 0.717 (instability visible); ledger residuals ~1e-16,
boundary leak ~1e-16, match energy 0.366->0.441 det_work -0.604
noise_work +0.679 (not conserved); portal gain 0.75->3.0 moves
ideb 0.303->0.258, portal delay 5 moves cryst/ideb <=0.004,
observer latency state diff exactly 0.0 at latencies 1/3/10.

Scored: primary 4500000-4500095, robustness 4600000-4600095,
96/arm/split, paired. Baseline as v0.10 (hex, inertia 2.0,
junction f=0.11, gated portals, shared, sigma 0.01/0.30,
collision step 10, spin match +0.3/+0.3 vs opposite +0.3/-0.3).
Grid arms use junction_dose (exactly f dose at every n).

- A1 paired gap: match-opp cryst >= 0.02 AND paired frac>0
  >= 0.90 AND opp-match interface_debris >= 0.04
- A2 grid invariance: cryst gap >= 0.015 AND ideb gap >= 0.03 at
  each n in {20,30,40} (dose-matched) AND gap(n=40) <=
  gap(n=20) + 0.01 (persists, does not blow up under refinement)
- A3 dt invariance, velocity-scaled inertia: cryst gap >= 0.015
  AND ideb gap >= 0.05 at each m in {2,4}
- A4 dt invariance, unscaled inertia: cryst gap >= 0.01 AND ideb
  gap >= 0.08 at each m in {2,4} AND |match cryst(m=4) -
  match cryst(m=2)| <= 0.03 (absolute convergence, this scheme)
- A5 shear/HF transfer (mean level): opp shear_grad >= match
  + 0.02 AND opp hf_frac_hot >= match + 0.03 AND scrambled
  shear >= opp + 0.03 AND scrambled ideb >= opp + 0.05
- A6 coupling magnitude vs oscillation: const_rms cryst >= opp
  + 0.015 (RMS-matched constant coupling rescues most of the gap)
  AND const_mean ideb >= opp ideb (debris rise is mostly weak
  mean coupling) AND const_mean shear <= opp shear - 0.03
  (shear rise is oscillation-specific)
- A7 ledger: every arm ledger energy/momentum residual max
  <= 1e-12 AND boundary_leak_max <= 1e-12 AND match
  |energy_delta| >= 0.03 AND noise_work >= 0.30 AND det_work
  <= -0.30 (accounted exactly, explicitly NOT conserved)
- A8 cooling HF honesty: cooling cryst >= 0.80 AND cooling
  hf_frac_hot <= cold-cold + 0.03 AND probe checker_amp_hot
  (cooling) >= 0.08 AND >= cold-cold probe - 0.03 (probe response
  not artificially suppressed) AND cooling cryst - cooling-probe
  cryst <= 0.05
- A9 instability not hidden by cooling: cooling+inertia4
  hf_frac_hot >= 0.25 AND velocity_post >= 0.35 AND cryst <=
  cooling - 0.08
- A10 latency vs coupling separation: observer state diff == 0.0
  exactly at telemetry latencies 1/3/10 AND gain effect
  ideb(gain 0.75) - ideb(gain 3.0) >= 0.03 at delay 0 AND delay
  effect |cryst(delay5) - cryst(delay0)| <= 0.01 AND
  |ideb(delay5) - ideb(delay0)| <= 0.01 at gain 1.5 AND gain
  ideb effect > delay ideb effect
- A11 near-degenerate absolute values: scheme spread of match
  cryst across {baseline, grid40, dt4 scaled, dt4 unscaled}
  >= 0.05 (absolute headline is scheme-dependent; only the gap
  sign/debris gap are audit-stable, per A2-A4)
- A12 controls: none-portal ideb >= match + 0.05 AND opp cryst
  >= none - 0.02 AND scrambled cryst <= opp + 0.01

Failure mode the kept FAIL logs caught (for public framing):
v0.9 K7 — proxy reward won the mean (0.632 > 0.622) while the
hot membrane stayed trapped (0.264); a mean-only headline would
have hidden the failed rescue. Balanced/hot metrics are reported
alongside every mean since.
