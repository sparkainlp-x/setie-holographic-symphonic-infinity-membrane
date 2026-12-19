<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# SETIE v0.13.0 frozen internal specification — network corrected laws

Frozen BEFORE measuring v0.13 scored seeds (fresh 4900000-4900095
primary, 5000000-5000095 robustness, 96/arm/split, paired; same
arms/baseline as v0.12). Classical toy/metaphor only; no
quantum-network/entanglement claim. v0.12 FAILs stay FAIL forever:
N5 global routing beats neighbour (global 0.751 = mesh exactly,
ring 0.749), N11 network beats bigger single (ring 0.749 <
big 49x49 simple-pattern 0.927), N12 pair-latent correlation
+0.05 (measured +0.004/+0.008).

Corrected claims C1-C14 = v0.12 passing claims repeated at the
same bars (N1-N4, N6-N10, N13, N14) plus:

- C5 locality is sufficient routing: |global - ring| <= 0.01
  AND |global - mesh| <= 0.01 (global routing is mesh partner
  by construction; neighbour routing already captures it)
- C11 bigger single wins the simple pattern, network wins
  inclusion/resilience: big_single >= ring + 0.10 AND
  mesh_fail >= star_fail + 0.03 AND smalltown included >=
  excluded + 0.02
- C12 pair latent is correlation without gain: |pair_corr
  latent - independent| <= 0.02 AND |cryst latent -
  independent| <= 0.01 (shared classical latent neither signals
  nor crystallizes)
