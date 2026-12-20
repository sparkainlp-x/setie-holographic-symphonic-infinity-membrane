# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
from pathlib import Path

from stats_rigor import analyze_records, holm, sign_test_p

ROOT = Path(__file__).parent


def test_sign_test_exact():
    p, k, n = sign_test_p([1.0] * 10)
    assert (k, n) == (10, 10)
    assert abs(p - 2 / 1024) < 1e-12
    p, k, n = sign_test_p([1.0, -1.0, 0.0])
    assert (k, n) == (1, 2) and p == 1.0


def test_holm_monotone_and_bounded():
    adj = holm([0.01, 0.04, 0.03])
    assert adj == [0.03, 0.06, 0.06]
    assert all(0 <= a <= 1 for a in adj)


def test_missing_data_fails_closed():
    recs = [{"seed": i, "full_cryst": 0.8} for i in range(5)]
    out = analyze_records(recs, n_boot=50)
    assert all(not c["valid"] for c in out["contrasts"].values())


def test_paired_records_all_contrasts_positive():
    recs = [json.loads(line) for line in
            (ROOT / "paired_audit_records.jsonl").read_text().splitlines() if line.strip()]
    out = analyze_records(recs, n_boot=200)
    assert out["n_records"] == 64
    for c in out["contrasts"].values():
        assert c["valid"] and c["n_paired"] == 64
        assert c["frac_positive"] == 1.0
        assert c["ci95_bootstrap_median"][0] > 0
        assert c["sign_test_p_holm"] < 1e-15


def test_forest_figure_exists_and_is_svg():
    svg = (ROOT / "figures" / "forest_paired_contrasts.svg").read_text()
    assert svg.startswith("<svg") and "C2_dose_matched" in svg
