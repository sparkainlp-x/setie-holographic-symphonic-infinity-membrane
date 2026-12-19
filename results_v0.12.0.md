<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# SETIE v0.12.0 results — holographic network

Classical toy/metaphor only; no quantum-network claim. 96/arm/split, paired fresh seeds.

## primary: 11/14
- isolated: cryst 0.674 min_node 0.314 smalltown 0.623 event 1.000 pair_corr 0.088
- ring: cryst 0.749 min_node 0.434 smalltown 0.699 event 1.000 pair_corr 0.170
- star: cryst 0.767 min_node 0.455 smalltown 0.759 event 1.000 pair_corr 0.066
- mesh: cryst 0.751 min_node 0.436 smalltown 0.730 event 1.000 pair_corr 0.108
- open: cryst 0.735 min_node 0.424 smalltown 0.688 event 1.000 pair_corr 0.270
- global: cryst 0.751 min_node 0.436 smalltown 0.730 event 1.000 pair_corr 0.108
- random: cryst 0.738 min_node 0.405 smalltown 0.712 event 1.000 pair_corr 0.086
- small_incl: cryst 0.709 min_node 0.428 smalltown 0.466 event 1.000 pair_corr 0.164
- small_excl: cryst 0.702 min_node 0.415 smalltown 0.417 event 1.000 pair_corr 0.117
- small_boost: cryst 0.725 min_node 0.444 smalltown 0.543 event 1.000 pair_corr 0.148
- star_fail: cryst 0.621 min_node 0.314 smalltown 0.630 event 1.000 pair_corr 0.078
- mesh_fail: cryst 0.683 min_node 0.432 smalltown 0.717 event 1.000 pair_corr 0.116
- ring_fail: cryst 0.683 min_node 0.434 smalltown 0.688 event 1.000 pair_corr 0.157
- big_single: cryst 0.927 min_node 0.927 smalltown 0.927 event 1.000 pair_corr 0.000
- pair_latent: cryst 0.449 min_node 0.235 smalltown 0.417 event 0.000 pair_corr 0.090
- pair_indep: cryst 0.448 min_node 0.233 smalltown 0.417 event 0.000 pair_corr 0.086
- f0: cryst 0.026 min_node 0.010 smalltown 0.036 event 0.000 pair_corr 0.076
- proxy: cryst 0.325 min_node 0.215 smalltown 0.434 event 0.000 pair_corr 0.322
- clustered: cryst 0.359 min_node 0.253 smalltown 0.369 event 0.000 pair_corr 0.446
- observer_diff 0.0
- PASS N1_network_beats_isolated
- PASS N2_hub_helps
- PASS N3_mesh_no_better_than_hub
- PASS N4_gated_beats_open
- FAIL N5_global_routing_beats_neighbour
- PASS N6_neighbour_beats_random
- PASS N7_smalltown_inclusion
- PASS N8_carrier_boost_smalltown
- PASS N9_mesh_resilience
- PASS N10_ring_resilience
- FAIL N11_network_beats_bigger_single
- FAIL N12_pair_latent_correlation
- PASS N13_controls_observer_f0
- PASS N14_proxy_clustered_traps

## robustness: 11/14
- isolated: cryst 0.674 min_node 0.314 smalltown 0.623 event 1.000 pair_corr 0.088
- ring: cryst 0.750 min_node 0.435 smalltown 0.699 event 1.000 pair_corr 0.170
- star: cryst 0.767 min_node 0.457 smalltown 0.752 event 1.000 pair_corr 0.066
- mesh: cryst 0.751 min_node 0.438 smalltown 0.729 event 1.000 pair_corr 0.108
- open: cryst 0.736 min_node 0.424 smalltown 0.687 event 1.000 pair_corr 0.268
- global: cryst 0.751 min_node 0.438 smalltown 0.729 event 1.000 pair_corr 0.108
- random: cryst 0.734 min_node 0.401 smalltown 0.710 event 1.000 pair_corr 0.085
- small_incl: cryst 0.710 min_node 0.429 smalltown 0.466 event 1.000 pair_corr 0.166
- small_excl: cryst 0.702 min_node 0.413 smalltown 0.415 event 1.000 pair_corr 0.118
- small_boost: cryst 0.726 min_node 0.441 smalltown 0.546 event 1.000 pair_corr 0.148
- star_fail: cryst 0.620 min_node 0.312 smalltown 0.629 event 1.000 pair_corr 0.074
- mesh_fail: cryst 0.684 min_node 0.437 smalltown 0.716 event 1.000 pair_corr 0.113
- ring_fail: cryst 0.683 min_node 0.435 smalltown 0.687 event 1.000 pair_corr 0.154
- big_single: cryst 0.927 min_node 0.927 smalltown 0.927 event 1.000 pair_corr 0.000
- pair_latent: cryst 0.450 min_node 0.237 smalltown 0.418 event 0.000 pair_corr 0.092
- pair_indep: cryst 0.447 min_node 0.236 smalltown 0.415 event 0.000 pair_corr 0.084
- f0: cryst 0.028 min_node 0.011 smalltown 0.038 event 0.000 pair_corr 0.075
- proxy: cryst 0.324 min_node 0.216 smalltown 0.439 event 0.000 pair_corr 0.331
- clustered: cryst 0.361 min_node 0.253 smalltown 0.370 event 0.000 pair_corr 0.448
- observer_diff 0.0
- PASS N1_network_beats_isolated
- PASS N2_hub_helps
- PASS N3_mesh_no_better_than_hub
- PASS N4_gated_beats_open
- FAIL N5_global_routing_beats_neighbour
- PASS N6_neighbour_beats_random
- PASS N7_smalltown_inclusion
- PASS N8_carrier_boost_smalltown
- PASS N9_mesh_resilience
- PASS N10_ring_resilience
- FAIL N11_network_beats_bigger_single
- FAIL N12_pair_latent_correlation
- PASS N13_controls_observer_f0
- PASS N14_proxy_clustered_traps
