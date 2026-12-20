<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# SETIE v0.18.0 mechanism — rho inert, flood bimodal

Frozen bars in `prereg_v0.18.0.md` before measuring. Fresh paired
seeds 9100000-9100127 / 9200000-9200127, n=128/split, BASE
hex/inertia2/c_res0.050. Classical toy only. v0.17 S3/S5 FAIL kept.

## Score 6/6
M1 rho inert canonical PASS; M2 variance preserved PASS;
M3 flood spread PASS; M4 bimodal tails PASS; M5 distributional
only PASS; M6 observer 0.0 PASS.

## Mechanism
eta=sigma*(sqrt(rho)*common+sqrt(1-rho)*iid), post-tanh.
Per-site Var=sigma^2 all rho: rho trades correlation, not power.
Sigma0.03 medians rho0/.5/1: 0.797/0.797/0.797 primary,
0.796/0.797/0.799 robustness. Inert because eta SD 0.03 << margin 0.20.

Sigma0.10 rho1 median higher: 0.779/0.784 vs rho0 0.745/0.748.
Sigma0.20 rho1 0.591/0.580 vs rho0 0.481/0.484, IQR rho1
0.644/0.491 vs rho0 0.019/0.019.
Sigma0.30 rho1 median 0.127/0.255 vs rho0 0.331/0.336, but
IQR rho1 0.555/0.553 vs rho0 0.020/0.020 (~28x), high tail
cryst>0.55 28.9%/30.5%, low tail <0.25 57.8%/49.2%.
Common-mode flood is all-or-nothing: whole field shifted
together in/out of margin. Median is wrong statistic; S5 sign
flip explained by bimodal split sampling. No median protection
or erosion law claimed. Corrected law: rho inert at canonical,
distributional widening under flood.

## Replication readiness audit
Ready: frozen prereg, fresh seeds, runner, JSON per-seed,
observer invariant, FAILs kept, tests guard recompute.
Not ready: no DOI claimed until Zenodo deposit minted by
publishing the v0.18.0 GitHub release is issued and verified,
CI workflow Jean web-UI, independent replication not yet done,
same-session caveat.
Next: publish v0.18.0 release, exact DOI everywhere, invite replication.

Measured. Not claimed. From Fredericton, disability-led.
