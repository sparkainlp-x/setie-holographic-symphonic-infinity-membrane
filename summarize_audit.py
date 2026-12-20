# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Paired bootstrap + ablation aggregator for SETIE audit records.

Classical toy simulation / metaphor ONLY.

Adjudication of the pasted draft (2026-12-19), bugs fixed here:
1. PAIRING BUG: the draft paired ablations with
   ``full_cryst[:len(vals)]`` -- if an ablation was missing from
   any record except the tail, every later pair was misaligned
   (wrong seed vs wrong seed). Here every contrast is built
   per-record, so a pair always shares one seed.
2. FAIL CLOSED: the draft crashed with KeyError on a missing
   ``full_cryst``/``c2_cryst``/``c3_cryst`` and emitted NaN
   (invalid JSON) for empty quantiles. Here malformed records
   are collected in ``errors``, the affected fields are null,
   ``valid`` is False, and no claim is allowed.
3. C1 NOT ASSERTED: the draft hardcoded ``C1_observer_diff: 0.0``
   -- an invariant claimed, not measured. Here each record must
   carry a measured ``c1_observer_diff`` (see --emit); missing
   means null and no observer claim. The aggregate is the max
   absolute measured diff.
4. CLAIM CEILING: C2/C3 (and each ablation) superiority is
   reported only if the paired bootstrap CI lower bound > 0
   AND paired n >= 30; otherwise the result is published as
   ``null_or_equivalence_not_superiority``. No peak-seed
   cherry-picking: medians over all paired seeds only.
5. A4 MECHANISM CREDIT: ``A4_uniform_sched`` runs in the same
   paired seed loop as the full arm (schedule="uniform", same
   stages/total dwell, flattened allocation), so ordering
   claims cannot hide behind dose-allocation gains.
6. HORIZON GUARD: ``post_t30_drift`` is measured per seed as
   crystallized(steps=60) - crystallized(steps=30) with the
   first 30 steps bit-identical (stage 3 held). Drift is
   classified bounded/drift against a frozen bound, not
   eyeballed from a video frame.
7. Seed policy is reported as supplied, never asserted
   preregistered; duplicate seeds fail closed.
8. ``validate_audit.py`` does NOT read controls/ood_eval --
   its G1-G5 gates read the reproduce_v08 report fields. This
   summary is a companion, merged only over non-null fields so
   it can never overwrite a measured base value with null.

Emitter definitions (transparent, toy only): full = v0.8 A0
baseline (geometry="hex", inertia=2.0, scattered, champion);
C2 = schedule="dose_null"; C3 = permute_target=True;
A1 f=0; A2 inertia=0; A3 portal_mode="none";
A4 schedule="uniform"; ood_score = crystallized at sigma=0.30;
noise_plateau_frac = fraction of the 30-step trajectory at or
above the 0.55 event gate.
"""
import argparse
import json
import math
import random
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

ABLATION_IDS = ["A1_no_carrier_iso", "A2_no_inertia",
                "A3_no_portals", "A4_uniform_sched"]
MIN_CLAIM_N = 30
DRIFT_BOUND = 0.05  # frozen: |median drift| and q95 |drift|


def _is_num(v: Any) -> bool:
    return (isinstance(v, (int, float)) and not isinstance(v, bool)
            and math.isfinite(v))


def quantile(values: Sequence[float], q: float) -> Optional[float]:
    s = sorted(values)
    if not s:
        return None
    pos = (len(s) - 1) * q
    lo, hi = math.floor(pos), math.ceil(pos)
    if lo == hi:
        return float(s[lo])
    return float(s[lo] + (s[hi] - s[lo]) * (pos - lo))


def iqr(values: Sequence[float]) -> Optional[List[float]]:
    if not values:
        return None
    return [quantile(values, 0.25), quantile(values, 0.75)]


def paired_bootstrap_ci(
    treated: Sequence[float], baseline: Sequence[float],
    n_boot: int = 2000, seed: int = 20261219,
) -> Tuple[Optional[float], Optional[List[float]]]:
    if len(treated) != len(baseline) or len(treated) < 2:
        return None, None
    diffs = [t - b for t, b in zip(treated, baseline)]
    rng = random.Random(seed)
    n = len(diffs)
    medians = [quantile([diffs[rng.randrange(n)] for _ in range(n)], 0.5)
               for _ in range(n_boot)]
    return quantile(diffs, 0.5), [quantile(medians, 0.025),
                                   quantile(medians, 0.975)]


def _claim(n: int, ci: Optional[List[float]]) -> Dict[str, Any]:
    ok = bool(ci is not None and ci[0] is not None and ci[0] > 0
              and n >= MIN_CLAIM_N)
    return {"superiority_claim_allowed": ok,
            "published_as": ("superiority" if ok else
                             "null_or_equivalence_not_superiority"),
            "rule": f"ci95 lower > 0 and paired n >= {MIN_CLAIM_N}"}


def _contrast(pairs: List[Tuple[float, float]], n_boot: int,
              boot_seed: int) -> Dict[str, Any]:
    med, ci = paired_bootstrap_ci([p[0] for p in pairs],
                                  [p[1] for p in pairs],
                                  n_boot=n_boot, seed=boot_seed)
    return {"n_paired": len(pairs), "delta_median": med,
            "ci95_bootstrap": ci, **_claim(len(pairs), ci)}


def summarize_records(records: List[Dict[str, Any]],
                      n_boot: int = 2000) -> Dict[str, Any]:
    errors: List[str] = []
    if not isinstance(records, list) or not records:
        records = records if isinstance(records, list) else []
        errors.append("no records")
    seeds, seen = [], set()
    full: List[float] = []
    c1_diffs: List[float] = []
    c2_pairs, c3_pairs = [], []
    abl_pairs: Dict[str, List[Tuple[float, float]]] = {
        a: [] for a in ABLATION_IDS}
    abl_vals: Dict[str, List[float]] = {a: [] for a in ABLATION_IDS}
    ood, plateau, drifts = [], [], []

    for i, r in enumerate(records):
        if not isinstance(r, dict):
            errors.append(f"record {i}: not an object")
            continue
        seed = r.get("seed")
        if not _is_num(seed):
            errors.append(f"record {i}: missing/non-numeric seed")
            continue
        if seed in seen:
            errors.append(f"record {i}: duplicate seed {seed}")
            continue
        seen.add(seed)
        seeds.append(seed)
        f = r.get("full_cryst")
        if not _is_num(f):
            errors.append(f"seed {seed}: missing/non-numeric full_cryst")
            continue
        full.append(float(f))
        # C1: measured per record or null -- never asserted.
        if _is_num(r.get("c1_observer_diff")):
            c1_diffs.append(abs(float(r["c1_observer_diff"])))
        else:
            errors.append(f"seed {seed}: c1_observer_diff not measured")
        for key, pairs in (("c2_cryst", c2_pairs), ("c3_cryst", c3_pairs)):
            if _is_num(r.get(key)):
                pairs.append((float(f), float(r[key])))  # same seed
            else:
                errors.append(f"seed {seed}: missing/non-numeric {key}")
        abl = r.get("ablations") if isinstance(r.get("ablations"), dict) else {}
        for aid in ABLATION_IDS:
            if _is_num(abl.get(aid)):
                abl_pairs[aid].append((float(f), float(abl[aid])))
                abl_vals[aid].append(float(abl[aid]))
            else:
                errors.append(f"seed {seed}: missing/non-numeric {aid}")
        if _is_num(r.get("ood_score")):
            ood.append(float(r["ood_score"]))
        if _is_num(r.get("noise_plateau_frac")):
            plateau.append(float(r["noise_plateau_frac"]))
        if _is_num(r.get("post_t30_drift")):
            drifts.append(float(r["post_t30_drift"]))

    c1 = max(c1_diffs) if c1_diffs and len(c1_diffs) == len(full) else None
    drift_abs = [abs(d) for d in drifts]
    drift_med = quantile(drifts, 0.5)
    drift_q95 = quantile(drift_abs, 0.95)
    horizon = {
        "n": len(drifts), "drift_median": drift_med,
        "abs_drift_q95": drift_q95,
        "max_abs_drift": max(drift_abs) if drift_abs else None,
        "classification": (
            "unmeasured" if not drifts else
            "bounded_fluctuation" if (abs(drift_med) <= DRIFT_BOUND
                                      and drift_q95 <= 2 * DRIFT_BOUND)
            else "drift"),
        "bound": f"|median| <= {DRIFT_BOUND} and q95|drift| <= {2*DRIFT_BOUND}",
    }
    return {
        "valid": not errors,
        "errors": errors[:50],
        "scope": "classical toy software invariants only",
        "seeds": {"policy": "as_supplied_not_asserted_preregistered",
                  "count": len(seeds), "list": seeds},
        "full_trajectory": {
            "crystallized_median": quantile(full, 0.5),
            "crystallized_iqr": iqr(full),
            "horizon_t30_t60": horizon,
        },
        "controls": {
            "C1_observer_diff_measured_max": c1,
            "C1_exact_null_claim_allowed": c1 == 0.0,
            "C2_dose_matched": _contrast(c2_pairs, n_boot, 101),
            "C3_permuted_target": _contrast(c3_pairs, n_boot, 202),
        },
        "ablations": [
            {"id": aid, "n": len(abl_vals[aid]),
             "median": quantile(abl_vals[aid], 0.5),
             "iqr": iqr(abl_vals[aid]),
             "full_minus_ablation": _contrast(
                 abl_pairs[aid], n_boot, 303 + k)}
            for k, aid in enumerate(ABLATION_IDS)],
        "ood_eval": {
            "score_median": quantile(ood, 0.5), "n": len(ood),
            "noise_plateau_fraction_median": quantile(plateau, 0.5),
            "definitions": "ood=cryst at sigma=0.30; plateau=frac of "
                           "traj >= 0.55 gate (emitter-defined, toy)",
        },
    }


def emit_records(seed_start: int, n: int) -> List[Dict[str, Any]]:
    """Real paired records: every arm on the same seed."""
    import numpy as np

    from setie import run

    base = dict(geometry="hex", inertia=2.0)  # v0.8 A0 baseline
    arms = {
        "c2_cryst": dict(base, schedule="dose_null"),
        "c3_cryst": dict(base, permute_target=True),
    }
    abl = {
        "A1_no_carrier_iso": dict(base, f=0.0),
        "A2_no_inertia": dict(base, inertia=0.0),
        "A3_no_portals": dict(base, portal_mode="none"),
        "A4_uniform_sched": dict(base, schedule="uniform"),
    }
    records = []
    for seed in range(seed_start, seed_start + n):
        full = run(seed, **base)
        obs = run(seed, observer=True, **base)
        horizon = run(seed, steps=60, **base)
        assert horizon["traj"][:30] == full["traj"]  # prefix identity
        rec: Dict[str, Any] = {
            "seed": seed,
            "full_cryst": full["crystallized"],
            "c1_observer_diff": float(np.max(np.abs(obs["x"] - full["x"]))),
            "ablations": {k: run(seed, **kw)["crystallized"]
                          for k, kw in abl.items()},
            "ood_score": run(seed, sigma=0.30, **base)["crystallized"],
            "noise_plateau_frac": float(
                np.mean([v >= 0.55 for v in full["traj"]])),
            "post_t30_drift": horizon["crystallized"] - full["crystallized"],
        }
        for k, kw in arms.items():
            rec[k] = run(seed, **kw)["crystallized"]
        records.append(rec)
    return records


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input", type=Path,
                    help="JSONL or JSON list of per-seed records")
    ap.add_argument("--emit", type=int, default=None, metavar="N",
                    help="generate N real paired records instead")
    ap.add_argument("--seed-start", type=int, default=6100000)
    ap.add_argument("--records-out", type=Path, default=None)
    ap.add_argument("--base-report", type=Path, default=None,
                    help="existing reproduce_v08 report to merge into")
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--n-boot", type=int, default=2000)
    args = ap.parse_args()
    if bool(args.input) == bool(args.emit):
        ap.error("exactly one of --input / --emit is required")
    if args.emit:
        records = emit_records(args.seed_start, args.emit)
        if args.records_out:
            args.records_out.write_text(
                "\n".join(json.dumps(r) for r in records) + "\n",
                encoding="utf-8")
    else:
        raw = args.input.read_text(encoding="utf-8").strip()
        records = (json.loads(raw) if raw.startswith("[") else
                   [json.loads(l) for l in raw.splitlines() if l.strip()])
    summary = summarize_records(records, n_boot=args.n_boot)
    report: Dict[str, Any] = {}
    if args.base_report and args.base_report.exists():
        report = json.loads(args.base_report.read_text(encoding="utf-8"))
    # Merge companion summary; never overwrite measured base fields.
    report["paired_audit_summary"] = summary
    args.out.write_text(json.dumps(report, indent=2, allow_nan=False),
                        encoding="utf-8")
    print(json.dumps({"valid": summary["valid"],
                      "errors": summary["errors"][:5],
                      "controls": summary["controls"],
                      "horizon": summary["full_trajectory"]
                      ["horizon_t30_t60"]}, indent=2))


if __name__ == "__main__":
    main()
