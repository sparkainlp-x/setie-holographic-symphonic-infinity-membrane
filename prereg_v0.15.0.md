<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# SETIE v0.15.0 frozen internal specification — audit corrected

Frozen BEFORE measuring v0.15 scored seeds (fresh
5300000-5300095 primary, 5400000-5400095 robustness,
96/arm/split, paired). Classical toy/metaphor only.

v0.14.0 scored 10/12 + 10/12. Its two FAILs stay FAIL forever
and were checker bugs, not code bugs, verified against the
real files after scoring: A6 asserted 15 v0.8 arms where
results_v0.8.0.json has 16; A12 asserted crystallize_event
latency 2 for [0.55, 0.55] where the implemented convention
returns 1 (1-indexed step where the sustained run started,
consistent with the pre-existing test
crystallize_event([0.1, 0.6, 0.6, 0.1]) == (True, 2)).

Corrected claims B1-B12 = v0.14 A1-A12 at the same bars, with
only the two checker corrections: B6 pins 16 v0.8 arms;
B12 pins latency convention (True, 1) for [0.55, 0.55] and
(True, 2) for [0.1, 0.6, 0.6, 0.1]. Sensitivity bars unchanged:
broadcast-diffusion spread <= 0.15 within each local geometry,
local-geometry spread <= 0.15 under cross diffusion,
post-tanh exceedance > 0.01 at sigma=0.30 with pre-tanh and
sigma=0 exceedance exactly 0, noise-placement cryst difference
<= 0.03 at sigma=0.03, post-tanh noise flood monotonic.
