# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)

# SETIE v0.2.0 corrected laws (frozen before scored measuring)

Toy/metaphor only. Fresh seeds primary 1000000-1000095, robustness
1100000-1100095, 96/arm. U1-U5, U8-U14 bars repeat v0.1.0 exactly.
Corrected only where v0.1.0 FAILed (U6, U7); old FAILs stay FAIL.

- U6 corrected (scale-matched geometry): euclid - locality >= 0.005
  on coarse city patterns AND locality - euclid >= 0.01 on fine
  insect pattern. Radius wins coarse, locality wins fine.
- U7 corrected (schedule scaffold, not shortcut): static - champion
  >= 0.02; champion - long_dwell >= 0.20;
  |champion - shuffled_order| <= 0.03.
