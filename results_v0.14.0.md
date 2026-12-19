<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# SETIE v0.14.0 results — audit checklist

Classical toy/metaphor only. Contract/invariant/regression claims plus paired-seed sensitivity (96/arm/split, fresh seeds). Historical FAILs stay FAIL forever.

## primary: 10/12
- locality__bcast_cross: cryst 0.810
- locality__bcast_hex: cryst 0.804
- locality__bcast_euclid: cryst 0.800
- hex__bcast_cross: cryst 0.796
- hex__bcast_hex: cryst 0.786
- hex__bcast_euclid: cryst 0.784
- euclid__bcast_cross: cryst 0.789
- euclid__bcast_hex: cryst 0.782
- euclid__bcast_euclid: cryst 0.776
- post_tanh_sigma00: cryst 0.797 exceed_frac 0.0000 max_abs_x 1.000
- post_tanh_sigma03: cryst 0.796 exceed_frac 0.2393 max_abs_x 1.115
- post_tanh_sigma10: cryst 0.741 exceed_frac 0.3456 max_abs_x 1.382
- post_tanh_sigma30: cryst 0.305 exceed_frac 0.3339 max_abs_x 2.228
- pre_tanh_sigma00: cryst 0.797 exceed_frac 0.0000 max_abs_x 1.000
- pre_tanh_sigma03: cryst 0.798 exceed_frac 0.0000 max_abs_x 1.000
- pre_tanh_sigma10: cryst 0.797 exceed_frac 0.0000 max_abs_x 1.000
- pre_tanh_sigma30: cryst 0.789 exceed_frac 0.0000 max_abs_x 1.000
- default_identical True
- PASS A1_degree_normalization_periodic
- PASS A2_aged_broadcast_contract
- PASS A3_knowing_false_zero
- PASS A4_c_res_sign
- PASS A5_crystallized_proximity
- FAIL A6_regression_locks_M8000_v08_schema
- PASS A7_broadcast_diffusion_sensitivity_bounded
- PASS A8_local_geometry_sensitivity_bounded
- PASS A9_post_tanh_noise_invariant
- PASS A10_noise_placement_small_at_canonical_sigma
- PASS A11_noise_flood_monotonic_post_tanh
- FAIL A12_observer_event_gate_lock

## robustness: 10/12
- locality__bcast_cross: cryst 0.814
- locality__bcast_hex: cryst 0.806
- locality__bcast_euclid: cryst 0.800
- hex__bcast_cross: cryst 0.798
- hex__bcast_hex: cryst 0.788
- hex__bcast_euclid: cryst 0.786
- euclid__bcast_cross: cryst 0.791
- euclid__bcast_hex: cryst 0.784
- euclid__bcast_euclid: cryst 0.775
- post_tanh_sigma00: cryst 0.800 exceed_frac 0.0000 max_abs_x 1.000
- post_tanh_sigma03: cryst 0.798 exceed_frac 0.2302 max_abs_x 1.110
- post_tanh_sigma10: cryst 0.753 exceed_frac 0.3353 max_abs_x 1.406
- post_tanh_sigma30: cryst 0.323 exceed_frac 0.3383 max_abs_x 2.174
- pre_tanh_sigma00: cryst 0.800 exceed_frac 0.0000 max_abs_x 1.000
- pre_tanh_sigma03: cryst 0.799 exceed_frac 0.0000 max_abs_x 1.000
- pre_tanh_sigma10: cryst 0.797 exceed_frac 0.0000 max_abs_x 1.000
- pre_tanh_sigma30: cryst 0.791 exceed_frac 0.0000 max_abs_x 1.000
- default_identical True
- PASS A1_degree_normalization_periodic
- PASS A2_aged_broadcast_contract
- PASS A3_knowing_false_zero
- PASS A4_c_res_sign
- PASS A5_crystallized_proximity
- FAIL A6_regression_locks_M8000_v08_schema
- PASS A7_broadcast_diffusion_sensitivity_bounded
- PASS A8_local_geometry_sensitivity_bounded
- PASS A9_post_tanh_noise_invariant
- PASS A10_noise_placement_small_at_canonical_sigma
- PASS A11_noise_flood_monotonic_post_tanh
- FAIL A12_observer_event_gate_lock
