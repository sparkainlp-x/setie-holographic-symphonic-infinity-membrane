# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)

# SETIE companion post — audit numbers (draft, Jean approves exact text before posting)

Source files (verified 2026-12-19): `results_v0.15_audit.json`,
`audit_verdict.json`, `paired_audit_summary.json`. Classical toy
software invariants only. Note: paired n is 64, not 32.

## Emoji version

```text
🛰️🧮✨ Quantum maths, honest maths ✨🧮🛰️
🛡️ Audit gate G1–G5: PASS ✅ 192 seeds/arm
⚛️ CHSH |S| exact = 2.000 — classical bound saturated, never violated
📐 Junction 0.835 > scattered 0.797 > clustered 0.345
👀 Observer diff = 0.0 — watching changes nothing
💡 Carriers hold light (f = 0.11)
🤝 Joining flips the village
🧪 Paired n=64: C2 Δ0.351 CI [0.338, 0.358] · C3 Δ0.373 CI [0.364, 0.377]
🧸 Toy only. ❌ FAILs kept. ✅ Tests 62/62. Measured. Not claimed.
🌐 sparkainlpx.xyz
🔗 https://github.com/sparkainlp-x/setie-holographic-symphonic-infinity-membrane
```

## Plain science version

```text
SETIE audit, live numbers. Classical toy only.
Audit gate G1-G5 PASS, 192 seeds/arm, reproduction diff 0.0.
Junction 0.835 > scattered 0.797 > clustered 0.345.
Observer diff exactly 0.0. CHSH exact ceiling 2.000, empirical
S -2.00002 (SE_mc 0.00138), E(pi/4) -0.500 triangular,
not quantum cosine. Excess over 2 is Monte Carlo noise, never a violation.
Paired audit n=64: C2 dose-matched delta 0.351
CI95 [0.338, 0.358], C3 permuted delta 0.373
CI95 [0.364, 0.377], A4 uniform-schedule delta
0.116 CI95 [0.108, 0.126] (n=64 paired) — allocation credit in
the same paired loop. Same-session frozen specs; no registered
preregistration claimed (PAPER.md §5.1).
Horizon drift T30 to T60 median +0.009: bounded fluctuation, not drift.
From Fredericton, disability-led. FAILs kept. Tests 62/62.
Measured. Not claimed.
sparkainlpx.xyz
https://zenodo.org/records/23644437
https://github.com/sparkainlp-x/setie-holographic-symphonic-infinity-membrane
```

## Guardrail mapping (review, verified)

- CHSH |S| = 2.000: classical ceiling in `entanglement.py` /
  audit G5; empirical excess flagged MC noise.
- Carriers hold light: f = 0.11 carrier-gated non-oracle broadcast
  (target h never enters u); A1 delta 0.773 CI95 [0.759, 0.778], n=64.
- Watching changes nothing: C1/G4 observer diff measured 0.0.
- Joining flips the village: event >= 0.55 sustained 2 steps;
  junction 0.835 > scattered 0.797 > clustered 0.345.
- Toy only, FAILs kept: permanent ledger U6/U7, V8, E5/E6,
  K4/K6/K7/K11, N5/N11/N12, A6/A12, disclosed |S| = 4 loopholes.
