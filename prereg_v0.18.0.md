<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# SETIE v0.18.0 preregistration draft — rho mechanism + flood distribution

Frozen 2026-12-20 BEFORE measuring v0.18 fresh seeds.
Classical toy/metaphor only. v0.17 S3/S5 FAILs stay FAIL forever;
this is a corrected-law exploration on fresh disjoint seeds,
separate from frozen prereg v0.17. Same-session caveat applies:
frozen internal specification, not registered preregistration.

## Mechanism hypothesis (from code, before measuring)
eta = sigma*(sqrt(rho)*common_scalar + sqrt(1-rho)*iid_field),
added post-tanh. Per-site Var(eta)=sigma^2 for every rho: rho
trades spatial correlation, not noise power. At sigma=0.03,
eta SD 0.03 is small vs cryst margin 0.20, so rho should be
near-inert. At flood sigma=0.30, common-mode shifts can move
whole field in/out of margin together -> wider/bimodal seed
distribution at rho=1 vs rho=0, median unstable.

## Design
BASE geometry=hex inertia=2.0 c_res=0.050. Sigma in
{0.03,0.10,0.20,0.30}, rho in {0,0.5,1}. Fresh paired seeds
primary 9100000-9100127, robustness 9200000-9200127, n=128/split.
Observer check canonical cell only.

## Frozen bars M1-M6 (both splits unless stated)
M1 rho inert canonical: |median rho1-rho0| at sigma0.03 <=0.01.
M2 variance preservation: empirical eta var ratio rho1/rho0 in
   [0.9,1.1] (analytic + Monte Carlo check in runner).
M3 flood spread: IQR cryst sigma0.30 rho1 >=1.5x IQR rho0.
M4 flood bimodality proxy: fraction seeds cryst>0.55 at
   sigma0.30 rho1 >=0.10 AND fraction <0.25 >=0.10 (both tails
   populated); rho0 high-tail fraction <= rho1 high-tail.
M5 median instability: |median rho1-rho0| sigma0.30 either
   sign allowed; claim is distributional only if M3+M4 pass,
   no median protection/erosion law claimed regardless.
M6 observer canonical diff exactly 0.0.
FAILs kept. No threshold moves after measuring.
