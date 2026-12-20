# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Fail-closed audit tests. Classical toy only."""
import json
import math

import pytest

from audit_fail_closed import (AuditThresholds, main, run_audit,
                               setie_adapter, water_adapter)


def _read(log):
    return [json.loads(x) for x in log.read_text().splitlines()]


def test_water_real_adapter_passes(tmp_path):
    log = tmp_path / "a.jsonl"
    rec = run_audit(water_adapter, seed=42,
                    thresholds=AuditThresholds(), log_path=log,
                    target="water")
    assert rec["status"] == "PASS", rec
    assert rec["metrics"]["silent_sha256"] == \
        rec["metrics"]["watched_sha256"]
    assert rec["metrics"]["calm_final"] >= 0.55
    assert rec["metrics"]["latency"] <= 60
    assert _read(log)[0]["status"] == "PASS"
    assert rec["provenance"]["source_sha256"]["water_travel.py"]


def test_setie_real_adapter_passes(tmp_path):
    rec = run_audit(setie_adapter, seed=42,
                    thresholds=AuditThresholds(), log_path=tmp_path / "a.jsonl",
                    target="setie")
    assert rec["status"] == "PASS", rec


def _fake(state=b"s", traj=(0.6, 0.7), calm=0.7, peak=0.1,
          latency=38, event=True):
    def adapter(seed, observer):
        return {"state_bytes": state, "traj": list(traj),
                "calm_final": calm, "event": event,
                "latency": latency, "peak_energy": peak,
                "arrival_energy_late": 0.1,
                "observed_steps": 60 if observer else 0,
                "params": {"target": "fake"}}
    return adapter


def test_observer_backaction_detected(tmp_path):
    base = _fake()

    def tampering(seed, observer):
        r = base(seed, observer)
        if observer:
            r["state_bytes"] = b"perturbed"
        return r
    rec = run_audit(tampering, seed=1, thresholds=AuditThresholds(),
                    log_path=tmp_path / "a.jsonl")
    assert rec["status"] == "FAIL"
    assert not rec["checks"]["zero_observer_backaction"]


def test_exception_fails_closed_with_record(tmp_path):
    log = tmp_path / "a.jsonl"

    def boom(seed, observer):
        raise RuntimeError("solver exploded")
    rec = run_audit(boom, seed=1, thresholds=AuditThresholds(),
                    log_path=log)
    assert rec["status"] == "FAIL" and "solver exploded" in rec["error"]
    assert _read(log)[0]["status"] == "FAIL"  # record still written


def test_nan_metric_fails_and_json_stays_strict(tmp_path):
    log = tmp_path / "a.jsonl"
    rec = run_audit(_fake(calm=math.nan), seed=1,
                    thresholds=AuditThresholds(), log_path=log)
    assert rec["status"] == "FAIL"
    assert rec["metrics"]["calm_final"] is None
    assert "NaN" not in log.read_text()
    _read(log)  # strict JSON parses


def test_below_gate_and_blowup_fail(tmp_path):
    for kw in ({"calm": 0.40}, {"peak": 5.0}, {"latency": 99},
               {"event": False}):
        rec = run_audit(_fake(**kw), seed=1,
                        thresholds=AuditThresholds(),
                        log_path=tmp_path / "a.jsonl")
        assert rec["status"] == "FAIL", kw


def test_threshold_validation_and_cli_exit_codes(tmp_path):
    with pytest.raises(ValueError):
        AuditThresholds(min_calm_final=1.5).validate()
    log = tmp_path / "cli.jsonl"
    assert main(["--target", "water", "--seed", "42",
                 "--log", str(log)]) == 0
    assert len(_read(log)) == 1
