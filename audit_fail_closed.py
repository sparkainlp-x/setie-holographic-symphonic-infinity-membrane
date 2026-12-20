# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Fail-closed audit for the real SETIE / water-travel simulations.

Classical toy / metaphor only. Adjudication of the pasted generic
audit script (2026-12-20): its structure (silent vs watched hash,
append-only JSONL, exit-code gate) is sound and kept; its toy
adapter and gates were not usable as-is:

- ToyDelayedRingMembrane audited itself, not this repo. Replaced
  with adapters over the real water_run() / setie.run().
- "calm = 1/(1+var)" and min_calm=0.70 were invented, with no
  provenance. Calm here is the measured crystallized fraction;
  the gate is EVENT_THETA=0.55 (setie.py crystallize_event),
  the same frozen gate used by every version since v0.1.
- Energy-drift <= 1e-3 is the wrong invariant: the water slab is
  driven and damped, arrival energy starts at 0 and grows by
  design (measured calm peak ~0.15), so endpoint drift would
  FAIL a correct run and PASS a dead one. Replaced with a
  boundedness/finiteness blow-up guard; drift is reported, not
  gated. tau=38 is the measured mean latency, not a delay
  buffer; latency is gated against the 60-step horizon.
- Final-hash-only comparison could miss a mid-run divergence
  that reconverges: full trajectories are compared too.
- Exceptions / NaN previously crashed with no record, and
  json.dumps would emit invalid NaN tokens. Now every outcome,
  including adapter exceptions, appends one strict-JSON record
  (allow_nan=False, non-finite values recorded as null + error)
  and exits 1. That is the fail-closed part.
- Records carry provenance: threshold sources, adapter params,
  and SHA-256 of the audited source files.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import platform
import sys
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


@dataclass(frozen=True)
class AuditThresholds:
    min_calm_final: float = 0.55      # EVENT_THETA, setie.py:15
    max_latency: int = 60             # water horizon STEPS_W=60
    max_peak_energy: float = 1.0      # blow-up guard, not physics

    def validate(self):
        if not (0.0 < self.min_calm_final <= 1.0):
            raise ValueError("min_calm_final out of (0,1]")
        if self.max_latency < 1:
            raise ValueError("max_latency < 1")
        if not (math.isfinite(self.max_peak_energy)
                and self.max_peak_energy > 0):
            raise ValueError("max_peak_energy not positive finite")

    def provenance(self):
        return {
            "min_calm_final": "EVENT_THETA=0.55 crystallize gate "
                              "(setie.py), frozen since v0.1",
            "max_latency": "water horizon STEPS_W=60 "
                           "(water_travel.py); measured calm "
                           "latency ~38, w0.2.0",
            "max_peak_energy": "numerical blow-up guard only; "
                               "measured calm peak ~0.15, w0.2.0; "
                               "driven/damped system, energy "
                               "conservation does not apply",
        }


def _sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _file_sha256(name: str):
    p = HERE / name
    return _sha256_bytes(p.read_bytes()) if p.exists() else None


def water_adapter(seed: int, observer: bool) -> dict:
    from water_travel import water_run
    r = water_run(seed, observer=observer)
    state = (np.ascontiguousarray(r["x_dest"], dtype=np.float64)
             .tobytes()
             + np.asarray(r["traj"], dtype=np.float64).tobytes())
    return {"state_bytes": state, "traj": list(r["traj"]),
            "calm_final": float(r["crystallized"]),
            "event": bool(r["event"]),
            "latency": r["latency"],
            "peak_energy": float(r["peak_energy"]),
            "arrival_energy_late": float(r["arrival_energy"]),
            "observed_steps": int(r["observed_steps"]),
            "params": {"target": "water", "depth": 24, "steps": 60,
                       "layout": "junction", "portal_mode": "gated"}}


def setie_adapter(seed: int, observer: bool) -> dict:
    from setie import run
    r = run(seed, observer=observer)
    state = (np.ascontiguousarray(r["x"], dtype=np.float64).tobytes()
             + np.asarray(r["traj"], dtype=np.float64).tobytes())
    return {"state_bytes": state, "traj": list(r["traj"]),
            "calm_final": float(r["crystallized"]),
            "event": bool(r["event"]), "latency": r["latency"],
            "peak_energy": float(np.mean(np.asarray(r["x"]) ** 2)),
            "arrival_energy_late": None,
            "observed_steps": int(r["observed_steps"]),
            "params": {"target": "setie", "steps": 30}}


ADAPTERS = {"water": water_adapter, "setie": setie_adapter}


def _finite_or_none(v):
    return v if (isinstance(v, (int, float))
                 and math.isfinite(v)) else None


def run_audit(adapter, *, seed, thresholds, log_path,
              target="custom") -> dict:
    """Silent vs watched; always appends one JSONL record.

    Any adapter exception, non-finite metric, or missing field is
    a FAIL record, never a crash without a record.
    """
    thresholds.validate()
    checks = {"zero_observer_backaction": False,
              "trajectory_identical": False,
              "calm_above_gate": False,
              "event_fired": False,
              "latency_within_horizon": False,
              "energy_bounded_finite": False}
    metrics, error = {}, None
    try:
        silent = adapter(seed, False)
        watched = adapter(seed, True)
        s_hash = _sha256_bytes(silent["state_bytes"])
        w_hash = _sha256_bytes(watched["state_bytes"])
        calm = _finite_or_none(silent["calm_final"])
        peak = _finite_or_none(silent["peak_energy"])
        latency = silent["latency"]
        checks["zero_observer_backaction"] = s_hash == w_hash
        checks["trajectory_identical"] = (
            list(silent["traj"]) == list(watched["traj"])
            and len(silent["traj"]) > 0
            and all(math.isfinite(v) for v in silent["traj"]))
        checks["calm_above_gate"] = (
            calm is not None and calm >= thresholds.min_calm_final)
        checks["event_fired"] = silent["event"] is True
        checks["latency_within_horizon"] = (
            isinstance(latency, int)
            and 1 <= latency <= thresholds.max_latency)
        checks["energy_bounded_finite"] = (
            peak is not None
            and peak <= thresholds.max_peak_energy)
        metrics = {"silent_sha256": s_hash, "watched_sha256": w_hash,
                   "calm_final": calm,
                   "calm_traj_last10_mean": _finite_or_none(
                       float(np.mean(silent["traj"][-10:]))),
                   "latency": latency if isinstance(latency, int)
                   else None,
                   "peak_energy": peak,
                   "arrival_energy_late": _finite_or_none(
                       silent.get("arrival_energy_late")),
                   "observed_steps_watched":
                       watched.get("observed_steps"),
                   "params": silent.get("params")}
    except Exception as exc:  # fail closed: record, do not raise
        error = f"{type(exc).__name__}: {exc}"
    status = "PASS" if (error is None
                         and all(checks.values())) else "FAIL"
    record = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "status": status, "target": target, "seed": seed,
        "checks": checks, "metrics": metrics, "error": error,
        "thresholds": asdict(thresholds),
        "threshold_provenance": thresholds.provenance(),
        "provenance": {
            "python": platform.python_version(),
            "numpy": np.__version__,
            "source_sha256": {
                n: _file_sha256(n) for n in
                ("audit_fail_closed.py", "water_travel.py",
                 "setie.py")}},
        "scope": "classical toy simulation / metaphor only; "
                 "measured, not claimed",
    }
    log_path = Path(log_path)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    line = json.dumps(record, sort_keys=True, allow_nan=False)
    with log_path.open("a", encoding="utf-8") as fh:
        fh.write(line + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    return record


def main(argv=None) -> int:
    p = argparse.ArgumentParser(
        description="Fail-closed audit, real SETIE/water adapters.")
    p.add_argument("--target", choices=sorted(ADAPTERS),
                   default="water")
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--log", type=Path,
                   default=Path("logs/audit_fail_closed.jsonl"))
    args = p.parse_args(argv)
    rec = run_audit(ADAPTERS[args.target], seed=args.seed,
                    thresholds=AuditThresholds(),
                    log_path=args.log, target=args.target)
    print(f"[{rec['status']}] target={rec['target']} "
          f"seed={rec['seed']} checks={rec['checks']}"
          + (f" error={rec['error']}" if rec["error"] else ""))
    return 0 if rec["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
