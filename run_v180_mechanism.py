# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v0.18 rho mechanism, bars frozen in prereg_v0.18.0.md before run."""
import json, multiprocessing as mp, pathlib, statistics
import numpy as np
from setie import run
from stats_rigor import bootstrap_ci
BASE={"geometry":"hex","inertia":2.0,"c_res":0.050}
SIG=[0.03,0.10,0.20,0.30]; RHO=[0.0,0.5,1.0]
SPLITS={"primary":list(range(9100000,9100128)),"robustness":list(range(9200000,9200128))}
def job(a):
    split,s,r=a; vals=[]
    for seed in SPLITS[split]:
        vals.append(float(run(seed,sigma=s,rho=r,**BASE)["crystallized"]))
    return split,s,r,vals
def q(v,p): return float(np.quantile(v,p))
def main():
    jobs=[(sp,s,r) for sp in SPLITS for s in SIG for r in RHO]
    with mp.Pool(4) as pool: res=pool.map(job,jobs)
    cells={}
    for sp,s,r,vals in res:
        cells[f"{sp}|sigma={s:.2f}|rho={r:.1f}"]={
          "split":sp,"sigma":s,"rho":r,"n":len(vals),
          "median":statistics.median(vals),"mean":statistics.fmean(vals),
          "q10":q(vals,.1),"q25":q(vals,.25),"q75":q(vals,.75),"q90":q(vals,.9),
          "iqr":q(vals,.75)-q(vals,.25),"sd":statistics.pstdev(vals),
          "frac_gt_055":float(np.mean([v>0.55 for v in vals])),
          "frac_lt_025":float(np.mean([v<0.25 for v in vals])),
          "per_seed":vals}
    def C(sp,s,r): return cells[f"{sp}|sigma={s:.2f}|rho={r:.1f}"]
    # eta variance Monte Carlo
    rng=np.random.default_rng(180); eta={}
    for r in RHO:
        e=0.30*(np.sqrt(r)*rng.standard_normal((2000,1))+np.sqrt(1-r)*rng.standard_normal((2000,400)))
        eta[str(r)]={"var":float(np.var(e)),"corr_proxy_common_var_share":r}
    # observer canonical
    obs=[]
    for seed in SPLITS["primary"][:16]:
        a=run(seed,sigma=0.03,rho=0.5,**BASE); b=run(seed,sigma=0.03,rho=0.5,observer=True,**BASE)
        obs.append(abs(a["crystallized"]-b["crystallized"]))
    claims={}
    claims["M1_rho_inert_canonical"]=all(abs(C(sp,0.03,1.0)["median"]-C(sp,0.03,0.0)["median"])<=0.01 for sp in SPLITS)
    claims["M2_variance_preserved"]=0.9<=eta["1.0"]["var"]/eta["0.0"]["var"]<=1.1
    claims["M3_flood_spread"]=all(C(sp,0.30,1.0)["iqr"]>=1.5*C(sp,0.30,0.0)["iqr"] for sp in SPLITS)
    claims["M4_flood_bimodal_tails"]=all(C(sp,0.30,1.0)["frac_gt_055"]>=0.10 and C(sp,0.30,1.0)["frac_lt_025"]>=0.10 and C(sp,0.30,0.0)["frac_gt_055"]<=C(sp,0.30,1.0)["frac_gt_055"] for sp in SPLITS)
    claims["M5_distributional_only"]=bool(claims["M3_flood_spread"] and claims["M4_flood_bimodal_tails"])
    claims["M6_observer_zero"]=max(obs)==0.0
    contrasts={}
    for sp in SPLITS:
        for s in SIG:
            a=C(sp,s,1.0)["per_seed"]; b=C(sp,s,0.0)["per_seed"]; d=[x-y for x,y in zip(a,b)]
            contrasts[f"{sp}|sigma={s:.2f}|rho1-rho0"]={
              "median_diff":statistics.median(a)-statistics.median(b),
              "paired_median_delta":statistics.median(d),
              "paired_median_ci95":bootstrap_ci(d,statistics.median),
              "mean_diff":statistics.fmean(a)-statistics.fmean(b)}
    out={"version":"v0.18.0-mechanism","spec":"prereg_v0.18.0.md frozen before measuring",
      "scope":"classical toy/metaphor only; v0.17 S3/S5 FAIL kept",
      "seeds":{"primary":"9100000-9100127","robustness":"9200000-9200127","n":128},
      "claims":claims,"passed":int(sum(claims.values())),"total":len(claims),
      "eta_variance":eta,"observer_max_abs_diff":max(obs),
      "contrasts":contrasts,"cells":cells}
    root=pathlib.Path(__file__).parent
    (root/"results_v0.18.0.json").write_text(json.dumps(out,indent=1))
    print(json.dumps(claims,indent=1))
    for sp in SPLITS:
        for s in SIG:
            print(sp,s,"med rho0/.5/1",[round(C(sp,s,r)["median"],3) for r in RHO],
                  "iqr",[round(C(sp,s,r)["iqr"],3) for r in RHO],
                  "hi/lo rho1",round(C(sp,s,1.0)["frac_gt_055"],3),round(C(sp,s,1.0)["frac_lt_025"],3))
if __name__=="__main__": main()
