# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)

# Outside SETIE reference code — adjudication (2026-12-18)

Reference code was pasted in chat, not saved to workspace; adjudication
is against the resolutions/flaws named in the handoff. Its own tests
could not be extracted/run here — NOT verified. Toy/metaphor only.

## Sure (correct edge resolutions, integrated)
- Zero-dose guard: efficiency must not divide by zero dose.
  Ours: `gene_fitness` dose floored; test asserts finite at dose 0.
- Broadcast normalization: unnormalized local_sum scales with degree,
  so alpha is not comparable across geometries. Ours: cross/euclid
  means (degree-normalized), broadcast G*f*u bounded; broadcast_norm
  now reported and tested <= 1.5.
- Sign tie: sign(0) must be neither source nor wrong source.
  Integrated: sign_tie_frac reported, wrong_overlap excludes ties.
- Placeholders: no placeholder may carry a claim. Ours: none.

## Flaws in reference (not adopted)
- Strict observer freezes non-carriers: that is a different system.
  In our membrane the observer is external/read-only (exact null)
  while non-carriers still move under coupling. Freezing them
  confounds observer effect with dynamics removal.
- local_sum unnormalized: alpha degree-dependent (above).
- self_knowing mean over all sites dilutes carriers with non-carriers.
  Integrated carrier-only metric `self_knowing_carriers`.
- Lock threshold single-crossing is jitter-prone; ours locks at
  cryst >= 0.55 and event requires sustained 2 steps; dip/recovery
  measured post-removal.
- Melody entropy circular if notes derive from the same trajectory
  used to score crystallization: melody is descriptive only here,
  never a claim-bearing fitness term.
- Weakness/age unused in reference: both are load-bearing here
  (weak repair U3, age8 ablation U8) and measured.

## Not verified
- Reference code's own tests/results (not in workspace).
- Any claim beyond classical toy metaphor.
