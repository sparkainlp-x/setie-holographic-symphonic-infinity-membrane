<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# SETIE v0.8.0 preregistration — scientific hardening / audit matrix

Frozen BEFORE measuring v0.8 scored seeds. Classical toy/metaphor
ONLY: no claim about consciousness, qualia, life, DNA chemistry,
quantum entanglement/superposition, SETI, trauma, or healing.
Implements the audit protocol in Jean's uploaded
`SETIE_v0.7_Scientific_Hardening___Audit_Protocol_15_rg9e.pdf`
(Gemini share link was sign-in gated; PDF text is the source used),
with code-faithful canonical notation corrections (see README
"Canonical mathematics"): actual lattice L = N = 20 sites/side,
C = 4 membranes (not 24x24); crystallized = proximity
mean(|x - h| < 0.20), not sign agreement (sign agreement is
source_overlap); vibration gain multiplies the broadcast term only;
Gaussian noise eta is added AFTER tanh, so x may exceed [-1, 1]
slightly; broadcast diffusion is always the degree-4 cross mean.

Pilot disclosed, unscored: seeds 900000-900095 (96/arm). Pilot
values: A0 cryst 0.796 event 1.000; observer max state diff 0.0;
dose_null 0.443, shuffled-order 0.798; permuted-target cryst
0.427, overlap permuted 0.551 vs original 0.514; junction 0.835,
scattered 0.796, clustered 0.341; higher-state sigma
0.03/0.10/0.20/0.30 = 0.638/0.549/0.182/0.049; leave-one-out
cryst drops L1 0.342, L2 0.090, L3 0.062, L4 0.086, L5 0.065;
weak repair 0.796 vs random-dose repair 0.754; CHSH -1.99993,
SE_mc 0.00189. L6 pilot evolve seeds 900000-900001: plain
unique_frac 0.25/0.50, preserved 0.833/0.833.

Scored: primary seeds 3100000-3100191, robustness seeds
3200000-3200191, n = 192/arm per split (384/arm total), exceeding
the audit protocol's 96 + 96. Baseline A0 for every arm unless
stated: geometry="hex", inertia=2.0 (tuned vibration), gated
portals, champion schedule, shared reward, weak repair,
f = 0.11, sigma = 0.03. Same seed manifest across arms (paired).

Disclosed exception: L6 diversity is generation-level; one
evolve() run costs ~2600 membrane runs, so n = 192 evolve seeds
is not feasible. L6 uses 6 evolve seeds per split (primary
3101000-3101005, robustness 3201000-3201005), disclosed here
before measuring. All other arms use the full 192/split.

- H1 A0 baseline: cryst >= 0.70 AND event rate >= 0.90
- H2 C1 passive observer: max |X_observer - X_no_observer| == 0.0
  exactly over all 192 seeds (bit-identical) AND f=0 with observer
  event rate == 0
- H3 C2 dose-matched null: champion - dose_null (identical total
  dwell 30, identical f; dwell allocation 24/2/2/2 vs 2/2/2/24)
  cryst >= 0.10 AND paired fecundity difference > 0 AND
  |champion - shuffled-order| <= 0.03 (order-content null:
  allocation, not order)
- H4 C3 target permutation: cryst vs permuted target <= 0.52 AND
  sign overlap vs permuted - sign overlap vs original >= 0.02 AND
  target marginals preserved on every seed
- H5 C4 clustered carriers: junction > scattered AND
  scattered >= clustered + 0.15 (cryst)
- H6 C5 noise flood: higher_state strictly decreasing over
  sigma = 0.03, 0.10, 0.20, 0.30 (added noise is flood, no
  stochastic resonance)
- H7 L1 leave-one-out broadcast (gamma = 0, knowing=False):
  cryst drop vs A0 >= 0.10
- H8 L2 leave-one-out inertia (mu = 0): cryst drop >= 0.03
- H9 L3 leave-one-out shared reward (zeta = 0, reward="none"):
  cryst drop >= 0.03
- H10 L4 open portals (portal_mode="open"): cryst drop >= 0.03
- H11 L5 no repair (repair="none"): cryst drop >= 0.03 AND
  weak repair - random-dose repair cryst >= 0.01
- H12 L6 no diversity preservation: preserved unique_frac -
  plain unique_frac >= 0.20 (6 evolve seeds/split, disclosed)
- H13 CHSH guard: chsh_exact == 2.000 AND empirical excess
  |S| - 2.000 <= 3 * SE_mc (any excess is finite-sample Monte
  Carlo noise, flagged, never a bound violation) AND
  |E(pi/4) + 0.5| <= 0.02 (triangular, not cosine) AND
  no-signaling marginal shift <= 0.02

Paired mean differences, standard errors, and normal-approx
p-values with Benjamini-Hochberg FDR across the C2/L1-L5 paired
contrasts are reported descriptively; pass gates are the effect
sizes above, frozen here. FAILs, if any, stay FAIL forever;
corrected claims require a new preregistration and fresh seeds.
