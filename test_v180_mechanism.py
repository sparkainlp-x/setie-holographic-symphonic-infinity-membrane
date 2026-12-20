# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json, pathlib, statistics
ROOT=pathlib.Path(__file__).parent
D=json.loads((ROOT/"results_v0.18.0.json").read_text())
def C(sp,s,r): return D["cells"][f"{sp}|sigma={s:.2f}|rho={r:.1f}"]
def test_claims_6of6(): assert D["passed"]==6 and D["total"]==6
def test_rho_inert():
    for sp in ("primary","robustness"):
        assert abs(C(sp,0.03,1.0)["median"]-C(sp,0.03,0.0)["median"])<=0.01
def test_flood_bimodal():
    for sp in ("primary","robustness"):
        c=C(sp,0.30,1.0); assert c["iqr"]>=1.5*C(sp,0.30,0.0)["iqr"]
        assert c["frac_gt_055"]>=0.10 and c["frac_lt_025"]>=0.10
        assert abs(statistics.median(c["per_seed"])-c["median"])<1e-9
def test_observer_and_seeds():
    assert D["observer_max_abs_diff"]==0.0
    assert D["seeds"]["n"]==128
