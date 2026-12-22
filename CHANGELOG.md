<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Changelog

All notable changes to SETIE. Classical toy simulation / metaphor
only. Measured. Not claimed. Historical FAILs are kept, never
rewritten.

## Unreleased (local, post-v0.18.0)

- Shadow-read observer audit (`shadow_observer.py`,
  `run_shadow_observer.py`, `test_shadow_observer.py`,
  `results_shadow_observer.json/.md`): observer hook reads x each
  step (read-only copy, per-step SHA-256 digest, no RNG access);
  max_t max_i diff exactly 0.0 and legacy bit-identical on seed
  6100000 sigma=0.03 rho=0/0.5/1 and flood sigma=0.30 rho=1;
  injected-fault canary 1e-6 caught non-zero (max diff 9.041e-03).
  Defaults bit-identical; root tests 94/94. Classical toy only,
  portal_gain=1.5, rho in [0, 1]. Not pushed; v0.18.0 release
  target unchanged.

## v0.18.0 — 2026-12-20

Sensitivity + mechanism release. Root tests **90/90** verified
locally 2026-12-20 (`pytest -q test_*.py`). Classical toy /
metaphor only. Measured. Not claimed. No DOI claimed until the
Zenodo deposit minted by publishing this GitHub release is issued
and verified; then the exact DOI is added everywhere. CI not
claimed live until the audit-gate workflow (added via GitHub web
UI) is observed green.

- v0.17 frozen sensitivity (`prereg_v0.17.0.md`, `run_v170.py`):
  210-cell joint grid sigma x rho x c_res, fresh paired seeds
  8100000+/8200000+, n=96/split, **6/8, S3/S5 FAIL kept**
  (`results_v0.17.0.json`, `results_v0.17.0.md`). Noise plateau
  to sigma=0.06, flood cliff 0.20-0.30, rho inert at canonical
  sigma, c_res steepest axis (collapse 0.168/0.167 at 0.20),
  observer diff exactly 0.0 in all 420 cell-splits, horizon
  drift median +0.008/+0.009. S3 correlation-erosion law false;
  S5 flood interaction split-unstable. Disclosure: first
  execution used non-canonical defaults, discarded before scoring,
  rerun same frozen seeds canonical baseline.
- v0.18 mechanism (`prereg_v0.18.0.md`, `run_v180_mechanism.py`):
  fresh paired seeds 9100000+/9200000+, n=128/split, **6/6**
  (`results_v0.18.0.json`, `results_v0.18.0.md`). Rho trades
  correlation, not noise power (per-site Var=sigma^2 all rho);
  canonical medians 0.797 across rho. Under flood, common-mode
  noise is all-or-nothing: IQR ~28x wider at rho=1, bimodal
  tails, median is the wrong statistic, S5 sign flip explained.
  Corrected law: rho inert at canonical, distributional widening
  under flood. No median protection/erosion law claimed.
- Tests 82/82 (v0.16.2) -> 86/86 (+4 v0.17 guards) -> 90/90
  (+4 v0.18 guards). Historical FAILs kept, never rewritten.

## v0.16.2 — 2026-12-20

First tagged GitHub release. Target: main `a3ca67c` plus this
release-prep commit (CITATION.cff, CHANGELOG.md, README release
section, release notes, checksums). Root tests **82/82** verified
locally 2026-12-20 (`pytest -q test_*.py`, 42s).

Carries, since the v0.16.0 freeze (62/62):

- Replication pack: `REPLICATION_INVITE.md` (EN/FR),
  frozen `prereg_v0.17.0.md` (v0.17 reserved for that run),
  `FIELD_AB_PROTOCOL.md` (+3 tests).
- Water-medium avatar travel w0.2: corrected 14/14 + 14/14;
  calm 0.748 latency ~38 vs direct 0.844 latency 1; graded 0.689
  transmits, sharp 0.500 reflects; no-portal / knowing-off 0.047;
  FAILs W5/W9/W12 kept (+7 tests).
- Fail-closed audit with real adapters (`audit_fail_closed.py`):
  seed 42 PASS, calm 0.7325, latency 38, observer diff exactly 0.0,
  silent/watched hashes identical (+7 tests).
- Playable water avatar game (`water-avatar-game.html`, EN/FR):
  seed 42 graded crystallized 0.710 win, sharp 0.530,
  no-portal / knowing-off 0.0475, observe diff exactly 0 (+3 tests).
- Profile/README audit corrections: current test count 82/82
  everywhere current; historical freeze counts unchanged.

Unchanged measured core: audit gates G1-G5 PASS (junction 0.835 >
scattered 0.797 > clustered 0.345; observer diff exactly 0.0);
CHSH |S| = 2.000 classical bound saturated, never violated;
paired audit n=64 C2 delta 0.351 CI95 [0.338, 0.358],
C3 delta 0.373 CI95 [0.364, 0.377].

No DOI claimed in this release prep: the Zenodo DOI is minted by
publishing this GitHub release (repo already connected in Zenodo
GitHub settings) and is added exactly, everywhere, only after it
is issued and verified. CI is not claimed live until the workflow
(`.github/workflows/setie-audit-gate.yml`, added via GitHub web UI)
is observed green. No claim about water, holograms, consciousness,
life, DNA, quantum entanglement, SETI, teleportation, or any
living system.

## v0.16.0 — 2026-12-19 (freeze, untagged)

Journal-style manuscript (`PAPER.md`), statistical-rigor layer,
reproducibility notes, white paper Rev4, science kit. Root tests
62/62 at freeze. Same-session caveat: PAPER.md section 5.1.
