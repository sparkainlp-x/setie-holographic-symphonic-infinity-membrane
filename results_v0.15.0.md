<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# SETIE v0.15.0 results — audit corrected

Classical toy/metaphor only. Same bars as v0.14, fresh seeds, two checker bugs corrected; v0.14 FAILs (A6/A12) stay FAIL forever.

## primary: 12/12
- locality__bcast_cross: cryst 0.811
- locality__bcast_hex: cryst 0.802
- locality__bcast_euclid: cryst 0.799
- hex__bcast_cross: cryst 0.798
- hex__bcast_hex: cryst 0.787
- hex__bcast_euclid: cryst 0.784
- euclid__bcast_cross: cryst 0.788
- euclid__bcast_hex: cryst 0.782
- euclid__bcast_euclid: cryst 0.775
- post_tanh_sigma00: cryst 0.797 exceed_frac 0.0000 max_abs_x 1.000
- post_tanh_sigma03: cryst 0.798 exceed_frac 0.2428 max_abs_x 1.137
- post_tanh_sigma10: cryst 0.736 exceed_frac 0.3441 max_abs_x 1.456
- post_tanh_sigma30: cryst 0.307 exceed_frac 0.3427 max_abs_x 2.366
- pre_tanh_sigma00: cryst 0.797 exceed_frac 0.0000 max_abs_x 1.000
- pre_tanh_sigma03: cryst 0.798 exceed_frac 0.0000 max_abs_x 1.000
- pre_tanh_sigma10: cryst 0.797 exceed_frac 0.0000 max_abs_x 1.000
- pre_tanh_sigma30: cryst 0.790 exceed_frac 0.0000 max_abs_x 1.000
- default_identical True
- PASS B1_degree_normalization_periodic
- PASS B2_aged_broadcast_contract
- PASS B3_knowing_false_zero
- PASS B4_c_res_sign
- PASS B5_crystallized_proximity
- PASS B6_regression_locks_M8000_v08_schema
- PASS B7_broadcast_diffusion_sensitivity_bounded
- PASS B8_local_geometry_sensitivity_bounded
- PASS B9_post_tanh_noise_invariant
- PASS B10_noise_placement_small_at_canonical_sigma
- PASS B11_noise_flood_monotonic_post_tanh
- PASS B12_observer_event_gate_lock

## robustness: 12/12
- locality__bcast_cross: cryst 0.814
- locality__bcast_hex: cryst 0.805
- locality__bcast_euclid: cryst 0.800
- hex__bcast_cross: cryst 0.799
- hex__bcast_hex: cryst 0.789
- hex__bcast_euclid: cryst 0.785
- euclid__bcast_cross: cryst 0.791
- euclid__bcast_hex: cryst 0.784
- euclid__bcast_euclid: cryst 0.777
- post_tanh_sigma00: cryst 0.801 exceed_frac 0.0000 max_abs_x 1.000
- post_tanh_sigma03: cryst 0.799 exceed_frac 0.2392 max_abs_x 1.133
- post_tanh_sigma10: cryst 0.739 exceed_frac 0.3409 max_abs_x 1.450
- post_tanh_sigma30: cryst 0.310 exceed_frac 0.3305 max_abs_x 2.410
- pre_tanh_sigma00: cryst 0.801 exceed_frac 0.0000 max_abs_x 1.000
- pre_tanh_sigma03: cryst 0.801 exceed_frac 0.0000 max_abs_x 1.000
- pre_tanh_sigma10: cryst 0.799 exceed_frac 0.0000 max_abs_x 1.000
- pre_tanh_sigma30: cryst 0.791 exceed_frac 0.0000 max_abs_x 1.000
- default_identical True
- PASS B1_degree_normalization_periodic
- PASS B2_aged_broadcast_contract
- PASS B3_knowing_false_zero
- PASS B4_c_res_sign
- PASS B5_crystallized_proximity
- PASS B6_regression_locks_M8000_v08_schema
- PASS B7_broadcast_diffusion_sensitivity_bounded
- PASS B8_local_geometry_sensitivity_bounded
- PASS B9_post_tanh_noise_invariant
- PASS B10_noise_placement_small_at_canonical_sigma
- PASS B11_noise_flood_monotonic_post_tanh
- PASS B12_observer_event_gate_lock
