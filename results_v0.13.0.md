<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# SETIE v0.13.0 results — network corrected laws

Classical toy/metaphor only; no quantum-network claim. 96/arm/split, paired fresh seeds. v0.12 FAILs (N5/N11/N12) stay FAIL forever.

## primary: 14/14
- isolated: cryst 0.674 min_node 0.314 smalltown 0.625 event 1.000 pair_corr 0.089
- ring: cryst 0.749 min_node 0.435 smalltown 0.698 event 1.000 pair_corr 0.171
- star: cryst 0.767 min_node 0.453 smalltown 0.757 event 1.000 pair_corr 0.065
- mesh: cryst 0.751 min_node 0.436 smalltown 0.729 event 1.000 pair_corr 0.107
- open: cryst 0.735 min_node 0.425 smalltown 0.687 event 1.000 pair_corr 0.276
- global: cryst 0.751 min_node 0.436 smalltown 0.729 event 1.000 pair_corr 0.107
- random: cryst 0.740 min_node 0.421 smalltown 0.707 event 1.000 pair_corr 0.087
- small_incl: cryst 0.709 min_node 0.430 smalltown 0.462 event 1.000 pair_corr 0.169
- small_excl: cryst 0.701 min_node 0.412 smalltown 0.414 event 1.000 pair_corr 0.125
- small_boost: cryst 0.725 min_node 0.441 smalltown 0.547 event 1.000 pair_corr 0.149
- star_fail: cryst 0.620 min_node 0.312 smalltown 0.629 event 1.000 pair_corr 0.075
- mesh_fail: cryst 0.684 min_node 0.432 smalltown 0.717 event 1.000 pair_corr 0.115
- ring_fail: cryst 0.683 min_node 0.432 smalltown 0.689 event 1.000 pair_corr 0.158
- big_single: cryst 0.926 min_node 0.926 smalltown 0.926 event 1.000 pair_corr 0.000
- pair_latent: cryst 0.449 min_node 0.239 smalltown 0.413 event 0.000 pair_corr 0.089
- pair_indep: cryst 0.448 min_node 0.239 smalltown 0.414 event 0.000 pair_corr 0.084
- f0: cryst 0.027 min_node 0.010 smalltown 0.038 event 0.000 pair_corr 0.065
- proxy: cryst 0.322 min_node 0.217 smalltown 0.429 event 0.000 pair_corr 0.321
- clustered: cryst 0.361 min_node 0.250 smalltown 0.374 event 0.000 pair_corr 0.449
- observer_diff 0.0
- PASS C1_network_beats_isolated
- PASS C2_hub_helps
- PASS C3_mesh_no_better_than_hub
- PASS C4_gated_beats_open
- PASS C5_locality_sufficient_routing
- PASS C6_neighbour_beats_random
- PASS C7_smalltown_inclusion
- PASS C8_carrier_boost_smalltown
- PASS C9_mesh_resilience
- PASS C10_ring_resilience
- PASS C11_bigger_single_simple_network_inclusion
- PASS C12_pair_latent_no_gain
- PASS C13_controls_observer_f0
- PASS C14_proxy_clustered_traps

## robustness: 14/14
- isolated: cryst 0.674 min_node 0.313 smalltown 0.625 event 1.000 pair_corr 0.086
- ring: cryst 0.749 min_node 0.436 smalltown 0.699 event 1.000 pair_corr 0.166
- star: cryst 0.767 min_node 0.457 smalltown 0.756 event 1.000 pair_corr 0.063
- mesh: cryst 0.752 min_node 0.436 smalltown 0.731 event 1.000 pair_corr 0.105
- open: cryst 0.735 min_node 0.422 smalltown 0.686 event 1.000 pair_corr 0.271
- global: cryst 0.752 min_node 0.436 smalltown 0.731 event 1.000 pair_corr 0.105
- random: cryst 0.736 min_node 0.406 smalltown 0.711 event 1.000 pair_corr 0.089
- small_incl: cryst 0.709 min_node 0.428 smalltown 0.465 event 1.000 pair_corr 0.167
- small_excl: cryst 0.701 min_node 0.415 smalltown 0.417 event 1.000 pair_corr 0.122
- small_boost: cryst 0.725 min_node 0.444 smalltown 0.542 event 1.000 pair_corr 0.155
- star_fail: cryst 0.621 min_node 0.313 smalltown 0.631 event 1.000 pair_corr 0.074
- mesh_fail: cryst 0.683 min_node 0.433 smalltown 0.718 event 1.000 pair_corr 0.112
- ring_fail: cryst 0.682 min_node 0.431 smalltown 0.689 event 1.000 pair_corr 0.157
- big_single: cryst 0.927 min_node 0.927 smalltown 0.927 event 1.000 pair_corr 0.000
- pair_latent: cryst 0.447 min_node 0.236 smalltown 0.415 event 0.000 pair_corr 0.084
- pair_indep: cryst 0.451 min_node 0.240 smalltown 0.417 event 0.000 pair_corr 0.084
- f0: cryst 0.027 min_node 0.011 smalltown 0.039 event 0.000 pair_corr 0.074
- proxy: cryst 0.329 min_node 0.221 smalltown 0.437 event 0.000 pair_corr 0.320
- clustered: cryst 0.362 min_node 0.250 smalltown 0.374 event 0.000 pair_corr 0.445
- observer_diff 0.0
- PASS C1_network_beats_isolated
- PASS C2_hub_helps
- PASS C3_mesh_no_better_than_hub
- PASS C4_gated_beats_open
- PASS C5_locality_sufficient_routing
- PASS C6_neighbour_beats_random
- PASS C7_smalltown_inclusion
- PASS C8_carrier_boost_smalltown
- PASS C9_mesh_resilience
- PASS C10_ring_resilience
- PASS C11_bigger_single_simple_network_inclusion
- PASS C12_pair_latent_no_gain
- PASS C13_controls_observer_f0
- PASS C14_proxy_clustered_traps
