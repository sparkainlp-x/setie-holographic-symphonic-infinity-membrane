# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)

# SETIE v0.8.0 scientific hardening / audit matrix — 13/13 + 13/13

Classical toy/metaphor ONLY. n=192/arm per split (384/arm total),
paired seed manifest; L6 generation-level n=6 evolve seeds/split
disclosed in prereg (192 evolve seeds infeasible). Baseline A0:
hex geometry, inertia=2.0 tuned vibration, gated portals,
champion schedule, shared reward, weak repair, f=0.11.

Primary: A0 cryst 0.797 event 1.000 higher 0.639. C1 observer maxdiff 0.0 exact, f=0 event 0.000. C2 dose_null 0.447 (paired diff 0.350 SE 0.002 q 0), shuffled 0.798 (diff -0.001), fecundity diff 0.090. C3 permuted cryst 0.427, overlap perm 0.552 vs orig 0.518, marginals preserved True. C4 junction 0.835 > scattered 0.797 > clustered 0.345. C5 higher sigma .03/.10/.20/.30 = 0.639/0.539/0.180/0.052. L1-L5 cryst drops L1_gamma0 0.337 (SE 0.004, q 0), L2_mu0 0.090 (SE 0.002, q 0), L3_zeta0 0.060 (SE 0.001, q 0), L4_open 0.087 (SE 0.002, q 0), L5_no_repair 0.067 (SE 0.001, q 0); weak-vs-random repair diff 0.042. L6 unique preserved 0.847 vs plain 0.431 (n=6 evolve seeds, disclosed). CHSH S -2.00002 SE_mc 0.00138, exact ceiling 2.000, excess +0.00002 flagged MC noise True, E(pi/4) -0.500 triangular.

Robustness: A0 cryst 0.795 event 1.000 higher 0.636. C1 observer maxdiff 0.0 exact, f=0 event 0.000. C2 dose_null 0.444 (paired diff 0.351 SE 0.002 q 0), shuffled 0.796 (diff -0.000), fecundity diff 0.089. C3 permuted cryst 0.424, overlap perm 0.550 vs orig 0.515, marginals preserved True. C4 junction 0.835 > scattered 0.795 > clustered 0.340. C5 higher sigma .03/.10/.20/.30 = 0.636/0.531/0.180/0.052. L1-L5 cryst drops L1_gamma0 0.345 (SE 0.003, q 0), L2_mu0 0.094 (SE 0.001, q 0), L3_zeta0 0.064 (SE 0.002, q 0), L4_open 0.090 (SE 0.002, q 0), L5_no_repair 0.065 (SE 0.001, q 0); weak-vs-random repair diff 0.042. L6 unique preserved 0.882 vs plain 0.424 (n=6 evolve seeds, disclosed). CHSH S -1.99747 SE_mc 0.00151, exact ceiling 2.000, excess -0.00253 flagged MC noise True, E(pi/4) -0.498 triangular.

CHSH guard: exact classical ceiling S_exact = 2.000. The v0.5/v0.6
empirical |S| = 2.001 is finite-sample Monte Carlo noise (per-seed
analytic SE ~0.019 at M=8000 pairs; SE of the 192-seed mean
reported above), explicitly flagged, never a bound violation.
Old FAILs (v0.1 locality/schedule, v0.3 stochastic resonance,
v0.5 quantum-like CHSH/cosine) stay FAIL forever.
FAILs kept: []
primary, []
robustness.
