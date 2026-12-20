# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Paired statistical rigor layer for SETIE audit records.

Classical toy software invariants only. Reads paired_audit_records.jsonl
(per-seed, same seed both sides of every contrast) and reports, per
contrast: n, mean/median paired delta, SD of deltas, Cohen's dz,
bootstrap 95% CI (mean and median), exact two-sided sign-test p-value,
and Holm-adjusted p across the contrast family. Also runs an explicitly
EXPLORATORY (not preregistered, not confirmatory) one-at-a-time
sensitivity sweep around canonical parameters on disclosed fresh seeds.

No peak-seed selection: every supplied seed enters every contrast it
has data for; missing data fails that contrast closed (null fields).
"""
import argparse
import json
import math
import random
from pathlib import Path

CONTRASTS = [
    ("C2_dose_matched", lambda r: r.get("c2_cryst")),
    ("C3_permuted_target", lambda r: r.get("c3_cryst")),
    ("A1_no_carrier_iso", lambda r: r.get("ablations", {}).get("A1_no_carrier_iso")),
    ("A2_no_inertia", lambda r: r.get("ablations", {}).get("A2_no_inertia")),
    ("A3_no_portals", lambda r: r.get("ablations", {}).get("A3_no_portals")),
    ("A4_uniform_sched", lambda r: r.get("ablations", {}).get("A4_uniform_sched")),
]


def quantile(values, q):
    s = sorted(values)
    if not s:
        return None
    pos = (len(s) - 1) * q
    lo, hi = math.floor(pos), math.ceil(pos)
    if lo == hi:
        return s[lo]
    return s[lo] + (s[hi] - s[lo]) * (pos - lo)


def bootstrap_ci(diffs, stat, n_boot=4000, seed=20261220):
    rng = random.Random(seed)
    n = len(diffs)
    vals = []
    for _ in range(n_boot):
        sample = [diffs[rng.randrange(n)] for _ in range(n)]
        vals.append(stat(sample))
    return [quantile(vals, 0.025), quantile(vals, 0.975)]


def sign_test_p(diffs):
    """Exact two-sided sign test, ties dropped."""
    nz = [d for d in diffs if d != 0]
    n = len(nz)
    if n == 0:
        return None, 0, 0
    k = sum(1 for d in nz if d > 0)
    tail = sum(math.comb(n, i) for i in range(0, min(k, n - k) + 1)) / 2 ** n
    return min(1.0, 2 * tail), k, n


def holm(pvals):
    """Holm step-down adjusted p-values, input order preserved."""
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    adj = [None] * m
    running = 0.0
    for rank, i in enumerate(order):
        running = max(running, (m - rank) * pvals[i])
        adj[i] = min(1.0, running)
    return adj


def contrast_stats(records, get_baseline, n_boot=4000, seed=20261220):
    diffs = []
    for r in records:
        base = get_baseline(r)
        if base is None or r.get("full_cryst") is None:
            continue
        diffs.append(r["full_cryst"] - base)
    if len(diffs) < 2:
        return {"n_paired": len(diffs), "valid": False}
    n = len(diffs)
    mean = sum(diffs) / n
    var = sum((d - mean) ** 2 for d in diffs) / (n - 1)
    sd = math.sqrt(var)
    p, k, n_nz = sign_test_p(diffs)
    return {
        "n_paired": n,
        "valid": True,
        "delta_mean": mean,
        "delta_median": quantile(diffs, 0.5),
        "delta_sd": sd,
        "cohens_dz": (mean / sd) if sd > 0 else None,
        "ci95_bootstrap_mean": bootstrap_ci(diffs, lambda s: sum(s) / len(s), n_boot, seed),
        "ci95_bootstrap_median": bootstrap_ci(diffs, lambda s: quantile(s, 0.5), n_boot, seed + 1),
        "frac_positive": k / n_nz if n_nz else None,
        "sign_test_p": p,
        "superiority_claim_allowed": bool(
            n >= 30 and bootstrap_ci(diffs, lambda s: quantile(s, 0.5), 200, seed)[0] > 0),
    }


def analyze_records(records, n_boot=4000):
    out = {}
    for idx, (name, getter) in enumerate(CONTRASTS):
        out[name] = contrast_stats(records, getter, n_boot=n_boot, seed=20261220 + 10 * idx)
    names = [n for n, _ in CONTRASTS if out[n].get("sign_test_p") is not None]
    for name, adj in zip(names, holm([out[n]["sign_test_p"] for n in names])):
        out[name]["sign_test_p_holm"] = adj
    return {
        "scope": "classical toy software invariants only; paired per-seed contrasts",
        "n_records": len(records),
        "family": "6 contrasts, Holm step-down on exact sign-test p-values",
        "claim_ceiling": "superiority only if paired median CI lower > 0 and n >= 30; "
                         "effect sizes describe this toy at canonical parameters only",
        "contrasts": out,
    }


def sensitivity_sweep(n_seeds=24, seed0=6200000):
    """EXPLORATORY one-at-a-time sweep. Not preregistered; hypothesis-
    generating only. Fresh disclosed seeds seed0..seed0+n_seeds-1."""
    from setie import arm
    seeds = range(seed0, seed0 + n_seeds)
    base = dict(geometry="hex", inertia=2.0)
    grid = {
        "canonical": {},
        "f_0.05": {"f": 0.05}, "f_0.22": {"f": 0.22},
        "sigma_0.10": {"sigma": 0.10}, "sigma_0.30": {"sigma": 0.30},
        "inertia_0": {"inertia": 0.0}, "inertia_4": {"inertia": 4.0},
        "geometry_cross": {"geometry": "cross"},
        "geometry_euclid": {"geometry": "euclid"},
        "layout_junction": {"layout": "junction"},
        "layout_clustered": {"layout": "clustered"},
        "knowing_off": {"knowing": False},
        "reward_none": {"reward": "none"},
        "reward_proxy": {"reward": "proxy"},
        "portal_open": {"portal_mode": "open"},
        "portal_none": {"portal_mode": "none"},
    }
    rows = {}
    for name, kw in grid.items():
        merged = dict(base)
        merged.update(kw)
        a = arm(seeds, **merged)
        rows[name] = {"crystallized": a["crystallized"], "event": a["event"]}
    return {
        "status": "EXPLORATORY — not preregistered, not confirmatory; "
                  "one-at-a-time around canonical, paired seeds",
        "seeds": [seed0, seed0 + n_seeds - 1],
        "n_seeds": n_seeds,
        "rows": rows,
    }


def forest_svg(stats, path):
    """Deterministic forest plot of paired median deltas + bootstrap CI."""
    rows = [(n, c) for n, c in stats["contrasts"].items() if c.get("valid")]
    w, h = 900, 90 + 56 * len(rows)
    x0, x1 = 300, 840
    lo = min(c["ci95_bootstrap_median"][0] for _, c in rows + [("z", {"ci95_bootstrap_median": [0, 0]})])
    hi = max(c["ci95_bootstrap_median"][1] for _, c in rows)
    pad = 0.08 * (hi - lo or 1)
    lo, hi = lo - pad, hi + pad
    def X(v):
        return x0 + (v - lo) / (hi - lo) * (x1 - x0)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="SETIE paired contrast forest plot">',
        '<rect width="100%" height="100%" fill="#0b1530"/>',
        '<text x="30" y="38" fill="#f1f5ff" font-family="system-ui" font-size="20" '
        'font-weight="700">SETIE paired contrasts — median delta, bootstrap 95% CI</text>',
        '<text x="30" y="62" fill="#c3cfe8" font-family="system-ui" font-size="13">'
        'n=64 paired seeds · classical toy only · full minus control/ablation</text>',
        f'<line x1="{X(0):.1f}" y1="76" x2="{X(0):.1f}" y2="{h - 34}" '
        'stroke="#facc15" stroke-dasharray="5 4"/>',
        f'<text x="{X(0):.1f}" y="{h - 14}" fill="#facc15" font-family="system-ui" '
        'font-size="12" text-anchor="middle">0 (null)</text>',
    ]
    for i, (name, c) in enumerate(rows):
        y = 112 + 56 * i
        ci = c["ci95_bootstrap_median"]
        parts += [
            f'<text x="30" y="{y + 5}" fill="#f1f5ff" font-family="system-ui" '
            f'font-size="15">{name}</text>',
            f'<line x1="{X(ci[0]):.1f}" y1="{y}" x2="{X(ci[1]):.1f}" y2="{y}" '
            'stroke="#38bdf8" stroke-width="4" stroke-linecap="round"/>',
            f'<circle cx="{X(c["delta_median"]):.1f}" cy="{y}" r="7" fill="#facc15"/>',
            f'<text x="{x1 + 8}" y="{y + 5}" fill="#c3cfe8" font-family="system-ui" '
            f'font-size="13">{c["delta_median"]:.3f}</text>',
        ]
    parts.append("</svg>")
    Path(path).write_text("\n".join(parts) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input", type=Path, default=Path("paired_audit_records.jsonl"))
    ap.add_argument("--out", type=Path, default=Path("stats_rigor_v0.16.json"))
    ap.add_argument("--sensitivity", action="store_true",
                    help="also run exploratory sensitivity sweep")
    ap.add_argument("--figure", type=Path, default=Path("figures/forest_paired_contrasts.svg"))
    args = ap.parse_args()
    records = [json.loads(line) for line in
               args.input.read_text(encoding="utf-8").splitlines() if line.strip()]
    report = analyze_records(records)
    if args.sensitivity:
        report["sensitivity_exploratory"] = sensitivity_sweep()
    args.out.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n",
                        encoding="utf-8")
    args.figure.parent.mkdir(exist_ok=True)
    forest_svg(report, args.figure)
    for name, c in report["contrasts"].items():
        print(name, "n", c["n_paired"], "median", round(c["delta_median"], 3),
              "dz", round(c["cohens_dz"], 2), "p_holm", c["sign_test_p_holm"])
    print("wrote", args.out, "and", args.figure)


if __name__ == "__main__":
    main()
