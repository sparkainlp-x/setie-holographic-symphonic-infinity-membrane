# Shadow-read observer audit (local, post-v0.18)

Classical toy simulation only. Observer reads x each step (read-only copy, digest, no RNG). portal_gain=1.5, rho<=1. Seed 6100000, geometry hex, inertia 2.0.

- canonical_rho0: sigma=0.03 rho=0.0 max_t_max_i diff 0.0 digests_equal True legacy bit-identical True crystallized 0.815000 event True
- canonical_rho0.5: sigma=0.03 rho=0.5 max_t_max_i diff 0.0 digests_equal True legacy bit-identical True crystallized 0.804375 event True
- canonical_rho1: sigma=0.03 rho=1.0 max_t_max_i diff 0.0 digests_equal True legacy bit-identical True crystallized 0.801875 event True
- flood_rho1: sigma=0.3 rho=1.0 max_t_max_i diff 0.0 digests_equal True legacy bit-identical True crystallized 0.111250 event True
- canary fault=1e-6: max_t_max_i diff 9.041e-03 digests_equal False final diff 9.040e-03 (must be non-zero: caught)

Claims 3/3: {'shadow_zero_every_slice': True, 'legacy_bit_identical_every_slice': True, 'canary_caught_nonzero': True}
