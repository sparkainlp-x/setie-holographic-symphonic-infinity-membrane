# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Guard tests: replication invite / v0.17 prereg / field A/B fiche.

These pin the corrected facts so stale copy cannot regress:
tests 62/62 (not 59), DOI placeholder (never invented), fresh
disjoint v0.17 seeds, frozen bars, field/simulation separation.
"""
from pathlib import Path

ROOT = Path(__file__).parent
INVITE = (ROOT / "REPLICATION_INVITE.md").read_text(encoding="utf-8")
PREREG = (ROOT / "prereg_v0.17.0.md").read_text(encoding="utf-8")
FIELD = (ROOT / "FIELD_AB_PROTOCOL.md").read_text(encoding="utf-8")


def test_invite_corrected_numbers_and_doi_placeholder():
    assert "62/62" in INVITE
    assert "59/59" not in INVITE
    assert "[DOI — to insert after Zenodo deposit is verified]" in INVITE
    assert "10.5281" not in INVITE  # no invented DOI
    assert "[0.338, 0.358]" in INVITE and "n=64" in INVITE


def test_prereg_frozen_fresh_seeds_and_bars():
    assert "8100000" in PREREG and "8200000" in PREREG
    assert "disjoint" in PREREG
    for claim in ("S1.", "S2.", "S3.", "S4.", "S5.", "S6.", "S7.", "S8."):
        assert claim in PREREG
    assert "no post-hoc threshold" in PREREG
    assert "FAIL" in PREREG and "62/62" in PREREG


def test_field_fiche_separate_and_complete():
    assert "not" in FIELD and "simulation" in FIELD
    for token in ("lux", "viewing angle", "battery", "H1", "H2", "H3",
                  "50%", "zero cameras", "REB", "inconclusive"):
        assert token in FIELD
