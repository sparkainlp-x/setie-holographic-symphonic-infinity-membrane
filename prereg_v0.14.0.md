<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# SETIE v0.14.0 frozen internal specification — audit checklist

Frozen BEFORE measuring v0.14 scored seeds (fresh
5100000-5100095 primary, 5200000-5200095 robustness,
96/arm/split, paired). Classical toy/metaphor only; no claim
about consciousness, DNA, quantum mechanics, or living systems.
This version implements the external technical-review audit
checklist (contract tests, invariant tests, regression locks,
cross-diffusion vs geometry sensitivity, post-tanh noise
invariant). Historical FAILs stay FAIL forever. Same-session
frozen internal specification; timing not externally verifiable,
no registry preregistration claimed.

Implementation contract (defaults must remain bit-identical to
v0.13 behaviour): broadcast diffusion geometry becomes an
explicit parameter defaulting to degree-4 cross; noise placement
becomes explicit defaulting to post-tanh; `broadcast_term` and
`cryst_of` helpers expose the knowing gate and the proximity
metric. Sensitivity arms use the v0.8 baseline (inertia 2.0)
unless stated.

Claims A1-A12, each split:

- A1 periodic degree normalization: cross/hex/euclid means
  preserve uniform fields and total sum exactly (to 1e-12),
  impulse neighbour weights are 1/4, 1/6, 1/12, and corner
  impulses wrap periodically.
- A2 aged_broadcast contract: age 0 = current buffer, age 1 =
  previous, age > t = zero prehistory (identity, not a copy
  with different values).
- A3 knowing gate invariant: knowing=False makes the broadcast
  term exactly zero, and a full run with knowing=False is
  bit-identical for G=100/vib_amp=10 vs G=0.
- A4 c_res sign invariant: common_mode_term(c_res, h) has
  negative dot product with h for c_res > 0 and raising c_res
  lowers crystallized on paired seeds.
- A5 crystallized is proximity, not sign agreement:
  cryst_of counts |x-h| < 0.20 strictly; sign-agreeing but far
  sites do not count; run() crystallized equals
  cryst_of(final x, target).
- A6 regression locks: entanglement M = 8000 pairs/seed
  ensemble; results_v0.8.0.json schema (primary/robustness,
  13/13 claims H1-H13, observer_maxdiff 0.0, CHSH exact
  ceiling 2.0 with MC-noise flag, arm/contrast key sets) and
  EVENT_THETA = 0.55 sustained 2 steps are pinned.
- A7 broadcast-diffusion sensitivity is bounded: within each
  local geometry (locality/hex/euclid), crystallized spread
  across broadcast diffusion cross/hex/euclid is <= 0.15, and
  explicit broadcast_geometry="cross" is bit-identical to the
  default.
- A8 local-geometry sensitivity is bounded: within cross
  broadcast diffusion, crystallized spread across local
  geometries locality/hex/euclid is <= 0.15.
- A9 post-tanh noise invariant: at sigma=0.30 the post-tanh
  final state has exceedance fraction mean(|x| > 1) > 0.01,
  the pre-tanh placement has exceedance exactly 0, and
  post-tanh at sigma=0 has exceedance exactly 0.
- A10 noise placement is a small effect at canonical sigma:
  |cryst post-tanh - cryst pre-tanh| <= 0.03 at sigma=0.03
  (hex, inertia 2.0), and explicit post_tanh is bit-identical
  to the default.
- A11 noise flood monotonic under post-tanh placement:
  cryst(sigma=0.03) > cryst(sigma=0.10) > cryst(sigma=0.30).
- A12 observer + event-gate lock: passive observer state diff
  exactly 0.0 on the v0.8 baseline, and crystallize_event
  requires >= 0.55 sustained 2 consecutive steps.
