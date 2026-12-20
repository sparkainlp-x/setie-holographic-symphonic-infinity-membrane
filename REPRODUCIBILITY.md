<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Reproducibility checklist — SETIE v0.16 rigor layer

Classical toy software invariants only. Everything below was run
locally on 2026-12-19; CI is not claimed live until observed green
(workflow activation is a maintainer GitHub web-UI step).

## Environment (verified)
- Python 3.11.10, numpy 2.4.6, pytest 9.2.0
- No network, no GPU, no personal data required.

## Five-minute verification
```bash
python3 -m pytest -q test_setie.py test_validate_audit.py \
  test_summarize_audit.py test_stats_rigor.py \
  test_results_v016_audit.py   # expect 62 passed
python3 stats_rigor.py --sensitivity
# expect: 6 contrasts, all n=64, median deltas
# C2 0.351 [0.338,0.358] / C3 0.373 [0.364,0.377] /
# A4 0.116 [0.108,0.126] (all n=64 paired), Holm p 6.5e-19;
# regenerates stats_rigor_v0.16.json + figures/forest_paired_contrasts.svg
PYTHONPATH=science-kit/src python3 science-kit/reproduce_v08.py \
  --out results_v0.15_audit.json
# expect junction 0.835 > scattered 0.797 > clustered 0.345,
# reproduction diff 0.0, observer diff 0.0, CHSH S -2.00002
```

## Seeds and pairing
- Paired audit: seeds 6100000-6100063 (n=64), same seed both sides
  of every contrast; records in `paired_audit_records.jsonl`.
- v0.8 audit: 192 seeds/arm/split (see `results_v0.8.0.md`).
- Exploratory sensitivity: seeds 6200000-6200023 (n=24), labelled
  exploratory everywhere it appears; never confirmatory.
- Bootstrap: 4000 resamples, fixed bootstrap seeds in
  `stats_rigor.py`; reruns are bit-identical.

## Claim discipline
- Frozen internal specifications (`prereg_v*.md`) precede scored
  seeds within the same session; no registered preregistration is
  claimed (PAPER.md Section 5.1).
- Superiority only if paired median CI lower > 0 and n>=30.
- Historical FAILs stay FAIL; corrected laws use fresh seeds.
- Cohen's dz is pairing-inflated; interpret raw median deltas.

## SHA-256 (2026-12-19 snapshot; regenerate after any edit)
```
6eaa12532213d0f383ecf2f015f0930fe6c9db7b0f7027fa27d67725adb82e91  setie.py
513b0733b8ca0dfe73c1b844658ceff1729a521c201deb1aa1b66dd9790d2912  entanglement.py
90c7dff44ee82faa0bd11a6ea18b9bfaa58c9f36637a72d07492f9f5abe35c68  stats_rigor.py
893cdf5cfd2f2e6c522e9c9842904c2837bf8606fa5381ad382d2d90eb4512a2  paired_audit_records.jsonl
002f0ab37cdc9a9776621acaf28b7fa9acb894e060a2769278f6d7ba7f515dfa  stats_rigor_v0.16.json
15146e78f0e88928d8b9e1e0985cec86407aa5d3dae65fe2671cc2e667181874  PAPER.md
d30e1aebe16e78015db268dc0909be0cac65c7149416bea936e073ce8d000ee2  WHITE_PAPER.md
```

## Independent replication invitation
The highest-value next step is an independent reimplementation
from PAPER.md Section 3 + WHITE_PAPER.md Section 3 alone, scored
against the frozen bars. Discrepancies should be reported as
issues with seed, parameters, and expected vs observed values;
they will be kept in the FAIL ledger if confirmed.

`results_v0.16_audit.json` (built by `build_results_v016_audit.py`)
is the compact v0.16 summary: gate verdict, every paired delta
with CI95 + n=64, horizon classification, and the §5.1
same-session / no-registered-preregistration caveat.
