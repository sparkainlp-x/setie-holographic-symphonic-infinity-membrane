<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Carrier Placement, Allocation, and Read-Only Observation in a Classical Lattice Toy: A Falsifiable Ablation Audit (SETIE)

Jean-Francois Brisson, Spark AI NLP, Fredericton, New Brunswick, Canada
ORCID 0009-0000-9778-5374 · Disability-led · 19 December 2026
Manuscript revision 5 (statistical-rigor layer v0.16). Not peer reviewed.
No DOI is claimed for this manuscript until a deposit is verified.

> **Scope.** SETIE is a classical toy simulation and metaphor system.
> It makes no claim about consciousness, qualia, life, DNA chemistry,
> quantum mechanics or entanglement, love, reality, SETI, trauma,
> healing, CERN/particles, or any living system. Every result below is
> a property of the stated equations at the stated parameters.

## Abstract

**Background.** Toy lattice models are easy to over-claim: a vivid
metaphor, a tuned parameter, and a selected seed can manufacture a
"law". We ask what survives when the metaphor is stripped to one
update equation and every named component must earn its place against
a dose-matched control or an ablation, with failures kept permanently.

**Methods.** SETIE couples C=4 periodic 20x20 membranes (400 sites
each) with continuous states, a carrier mask (fraction f=0.11) whose
sites emit only their own state into a diffusing non-oracle broadcast
(the target never enters the broadcast), scheduled stage targets,
gated inter-membrane portals, weak-site coupling, common-mode
resistance and noise, inertia, and read-only telemetry
(crystallized = fraction of sites within 0.20 of target; event =
crystallized >= 0.55 sustained 2 steps). Claims were scored against
frozen internal specifications written before each version's scored
seeds (same-session timing; no registered preregistration is
claimed), on primary + robustness seed splits, with historical FAILs
retained. A paired audit (n=64 seeds, same seed both sides of every
contrast) adds bootstrap confidence intervals, exact sign tests with
Holm correction, and a claim ceiling (superiority only if the paired
median CI excludes 0 and n>=30).

**Results.** At equal carrier dose, junction placement crystallizes
0.835 vs scattered 0.797 vs clustered 0.345 (192 seeds/arm). The
passive observer changes the state by exactly 0.0 (bit-identical
replay). A shared-latent correlation module saturates the classical
CHSH ceiling S_exact=2.000 (empirical S=-2.00002, SE_mc=0.00138) and
never honestly violates it; E(pi/4)=-0.500 is triangular, not the
quantum cosine. Paired median deltas (n=64): dose-matched control
+0.351 [0.338, 0.358], permuted target +0.373 [0.364, 0.377],
no-carrier ablation +0.773 [0.759, 0.778], no-inertia +0.088
[0.082, 0.097], no-portals +0.061 [0.054, 0.066],
uniform-schedule +0.116 [0.108, 0.126]; all 64/64 seeds positive per contrast,
Holm-adjusted sign-test p=6.5e-19. Horizon drift T30->T60 is bounded
(median +0.009, q95 |drift| 0.032). An exploratory (not
preregistered) sensitivity sweep confirms the qualitative ordering
and its fragility: halving carrier fraction or raising noise to
sigma=0.30 collapses the event rate to 0.

**Specification caveat (§5.1, prominent).** Thresholds were frozen
in internal specifications before each version's scored seeds, but
specification and scoring occurred in the same working session;
timing is not externally verifiable and **no registered
preregistration is claimed**. The 192-seeds/arm audit and the n=64
paired audit are therefore internal-audit evidence, not confirmatory
preregistered evidence. Independent replication
(`REPRODUCIBILITY.md`) is the main counterweight.

**Conclusions.** Inside this toy, three statements survive audit:
carriers hold the light (placement and allocation, not dose alone);
watching changes nothing (observation is exactly inert by
construction and by measurement); joining flips the village
(sustained threshold crossing requires connected carriers). The
contribution is methodological as much as dynamical: a small,
fully reproducible example of metaphor-labelled components each
forced through matched controls, ablations, and a permanent failure
ledger.

**Keywords:** lattice toy model; ablation study; dose-matched control;
paired bootstrap; falsifiability; opinion dynamics; local hidden
variables; reproducibility

## 1. Introduction

SETIE ("Wave of Consciousness + Schedule DNA = Holographic Symphonic
Geometric Crystallize Infinity Membrane") began as a naming exercise
joining a family of membrane toy simulations. Names are cheap; the
scientific question is whether the joined system says anything that
survives being taken apart. This manuscript therefore treats every
evocative label as a pointer to exactly one term, control, or
telemetry definition in Section 3, and every headline claim as a
contrast that a sceptic can rerun in minutes (Section 7).

Three design commitments distinguish the work from a demonstration
animation. First, **non-oracle broadcast**: carriers emit only their
own state; the target pattern never enters the signal other sites
receive, so "joining" cannot smuggle in the answer. Second,
**dose matching**: placement, schedule, and repair comparisons hold
total carrier dose, dwell, or repaired-site count equal, so effects
are allocation effects, not quantity effects. Third, **permanent
FAILs**: when a frozen claim fails (Section 6), it stays failed
forever; corrected laws are new claims on fresh seeds, never edits
to the old bar.

## 2. Related work (framing, not priority claims)

SETIE is a continuous-state relative of kinetic Ising / Glauber
dynamics (Glauber, 1963) and of consensus/opinion-dynamics models
(DeGroot, 1974), with coupled-oscillator ancestry in the Kuramoto
tradition (Kuramoto, 1975). It differs from those canonical models
in combining a carrier-emitted broadcast field, scheduled stage
targets, and inter-membrane portals in one update, and in being
presented as an audit exercise rather than a model of a physical or
social system. The correlation module is a textbook local
hidden-variable construction in the lineage of Bell (1964) and
Clauser, Horne, Shimony & Holt (1969): its purpose is to show the
classical ceiling being saturated and loophole fakes (postselection,
setting dependence) being disclosed, not to simulate quantum
mechanics. Methodologically the work follows the ablation and
matched-control culture of machine-learning evaluation and the
frozen-specification discipline of preregistration, with the
explicit caveat (Section 5.1) that same-session specification is
not registered preregistration. No priority or novelty claim over
these literatures is made; the framing is generic and the references
are canonical entry points, not a systematic review.

## 3. Model

Canonical parameters, equations, and telemetry are locked to code in
`WHITE_PAPER.md` Sections 3.1-3.5 and `setie.py`; they are
summarized here without alteration. C=4 membranes, N=20 sites/side,
T=30 steps, carrier fraction f=0.11, pinning k_pin=3.0, broadcast
gain G=3.0, weak/normal coupling beta=0.6/1.8 (20% weak sites),
common-mode resistance c_res=0.05 (field term -4*c_res*h), noise
sigma=0.03 with common-mode correlation rho=0.5 added after tanh,
inertia 2.0 in the v0.8 baseline, portal fraction 0.10 with gain
1.5, event threshold 0.55 sustained 2 steps. Geometry kernels are
periodic degree-normalized means: cross (4), hexagon (6), Euclid
radius 2 (12); broadcast diffusion always uses the cross mean.
Broadcast: buffer u(t)=cross_mean(u(t-1)), u_i(t)=x_i(t) on carriers,
field g(t)=G*f*V(t)*u(t-age) if knowing else 0, with vibration gain
V(t). Update: x(t+1)=tanh(field + inertia*(x(t)-x(t-1))) + eta(t),
where field sums local coupling, carrier pinning to the stage
target, broadcast, gated/open portal field, avatar-lock
self-coupling, common-mode resistance, and reward (shared / proxy /
individual / none). Telemetry is read-only: crystallized proximity
fraction, source/wrong/tie overlaps summing to 1, event, melody
(descriptive only, never fitness), and the ad hoc composite indices
fitness and higher_state, always reported with their components.

## 4. Results

### 4.1 Placement beats dose (headline contrast)
192 seeds/arm (v0.8 audit): junction 0.835 > scattered 0.797 >
clustered 0.345 at equal f. Audit gate G1-G5 PASS, reproduction diff
vs reference exactly 0.0 (`results_v0.15_audit.json`,
`audit_verdict.json`).

### 4.2 Paired contrasts with uncertainty (v0.16 rigor layer)
`stats_rigor.py` on `paired_audit_records.jsonl` (n=64 paired
seeds for every contrast below; §5.1 same-session caveat applies
to all rows — no registered preregistration is claimed); figure `figures/forest_paired_contrasts.svg`; full table in
`stats_rigor_v0.16.json`.

| Contrast (full minus, n=64 paired each) | Median delta | Bootstrap 95% CI | Mean delta | dz | Sign p (Holm) |
|---|---:|---|---:|---:|---:|
| C2 dose-matched null | 0.351 | [0.338, 0.358] | 0.344 | 10.3 | 6.5e-19 |
| C3 permuted target | 0.373 | [0.364, 0.377] | 0.371 | 15.1 | 6.5e-19 |
| A1 no carriers | 0.773 | [0.759, 0.778] | 0.764 | 25.5 | 6.5e-19 |
| A2 no inertia | 0.088 | [0.082, 0.097] | 0.091 | 4.4 | 6.5e-19 |
| A3 no portals | 0.061 | [0.054, 0.066] | 0.060 | 2.9 | 6.5e-19 |
| A4 uniform schedule | 0.116 | [0.108, 0.126] | 0.118 | 3.2 | 6.5e-19 |

All 64 seeds are positive in every contrast (frac_positive=1.0).
**Effect-size warning:** Cohen's dz values are inflated by pairing
with common random numbers in a near-deterministic toy; they are
reported for completeness and must not be compared with effect
sizes from noisy empirical studies. The median delta on the
crystallized scale (0-1) is the interpretable magnitude.

### 4.3 Exact nulls and ceilings
Observer diff exactly 0.0 (measured maximum over paired seeds, not
asserted). CHSH exact ceiling 2.000; empirical excess over 2 is
Monte Carlo noise (SE_mc reported, flag in code), never a
violation. Postselected/setting-dependent |S|=4 constructions are
disclosed loophole fakes.

### 4.4 Exploratory sensitivity (not confirmatory)
One-at-a-time sweep, 24 paired fresh seeds (6200000-6200023),
`stats_rigor.py --sensitivity`: canonical 0.792/event 1.0;
f=0.05 -> 0.421/0.0; f=0.22 -> 0.896/1.0; sigma=0.30 -> 0.313/0.0;
inertia 0 -> 0.703, inertia 4 -> 0.647/0.75; clustered 0.347/0.0;
knowing off 0.442/0.04; proxy reward 0.350/0.0; open portals 0.712
vs gated canonical 0.792 vs no portals 0.738. This sweep was not
preregistered; it maps fragility, it does not confirm laws.

### 4.5 Frozen sensitivity map (v0.17)

`prereg_v0.17.0.md` executed 2026-12-20 exactly as frozen: full
joint grid sigma x rho x c_res (210 cells), fresh paired seeds
8100000+/8200000+ (n=96/split), canonical baseline geometry=hex,
inertia=2.0. Score **6/8; S3 and S5 FAIL, kept FAIL**
(`results_v0.17.0.md`). Noise plateau to sigma=0.06, flood cliff
at 0.20-0.30 (event 1.000 through sigma=0.10, 0.000 at 0.30);
correlation rho is inert at canonical sigma (sweep medians within
0.003), so the frozen erosion law S3 is false; the flood
interaction S5 flips sign between splits (bimodal outcomes), so
no correlation-protection law is claimed. Resistance c_res is the
steepest axis (0.861/0.863 at 0, 0.797/0.801 canonical,
0.168/0.167 at 0.20). Observer diff exactly 0.0 in all 420
cell-splits; horizon median drift +0.008/+0.009 (CI95 in results
file), bounded fluctuation. A discarded first execution on
non-canonical defaults is disclosed in the results file.

## 5. Methods and statistical rigor

### 5.1 Frozen specifications, honestly labelled
Each version's thresholds were written in `prereg_v*.md` before its
scored seeds ran, but specification and scoring occurred in the
same working session; timing is not externally verifiable and no
registered preregistration is claimed. Verifiable from the repo:
specification files, seed ranges, code, results, byte-identical
reproduction. A score "14/14 + 14/14" means 14 frozen claims
replicated on primary + robustness splits, not 28 distinct claims.

### 5.2 Pairing, multiplicity, claim ceiling
Contrasts pair on seed (common random numbers), which removes
seed-level variance and is why deltas are tight; unpaired
generalization to new parameter regimes is weaker and is probed
only exploratorily (4.4). The six-contrast family uses Holm
step-down correction on exact sign-test p-values; bootstrap CIs
(4000 resamples, fixed bootstrap seeds) are reported for mean and
median. Superiority language is allowed only under the claim
ceiling (paired median CI lower bound > 0 and n>=30); otherwise
the null/equivalence result is published as-is.

### 5.3 Reproducibility
See `REPRODUCIBILITY.md`: pinned commands, environment, seed
ranges, expected outputs, and file hashes. Root tests: 62/62
(54 prior + 5 stats-rigor). CI workflow is supplied locally;
GitHub Actions activation is a maintainer web-UI step and is not
claimed live until observed green.

## 6. Limitations and permanent FAIL ledger

1. **Toy scope.** One lattice size (20x20, C=4), one canonical
   parameter point for confirmatory claims, dimensionless
   quantities, no physical units, no empirical data. Nothing here
   estimates a real-world effect.
2. **Metaphor labels.** "Consciousness", "DNA", "love",
   "entanglement", "symphonic" name components; they add no
   mechanism and license no inference about their namesakes.
3. **Ad hoc indices.** fitness and higher_state are framework
   inventions; components are always reported alongside.
4. **Specification timing.** Same-session frozen specs (5.1);
   pilot seeds are disclosed but researcher degrees of freedom in
   choosing which corrected law to freeze next remain.
5. **Pairing inflation.** Common-random-number pairing makes CIs
   narrow and dz huge (4.2 warning); treat magnitudes on the raw
   scale.
6. **Sensitivity is exploratory.** Section 4.4 is one-at-a-time,
   24 seeds, no interaction terms, no correction; fragility
   boundaries (f, sigma) are approximate.
7. **Permanent FAILs.** U6/U7 (locality/schedule orderings), V8
   (stochastic resonance), E5/E6 (quantum-like CHSH/cosine),
   K4/K6/K7/K11 (collision), N5/N11/N12 (network), A6/A12 (audit
   checker) remain FAIL forever; corrected versions are separate
   claims on fresh seeds. Full ledger: `science-kit/FAILS.md` and
   white paper Appendix A.
8. **No external validation.** No independent reimplementation,
   no peer review, no registered report. Independent replication
   is invited and is the single highest-value next step.

## 7. Data and code availability

All code, specifications, results JSON/Markdown, paired records,
figures, and this manuscript are in the SETIE repository under
AGPL-3.0-only. Five-minute check: `python3 -m pytest -q
test_setie.py test_validate_audit.py test_summarize_audit.py
test_stats_rigor.py` and `python3 stats_rigor.py --sensitivity`
(regenerates `stats_rigor_v0.16.json` and the forest figure).
Notebook: `setie_notebook.ipynb` / `setie_notebook.py`.

## 8. Ethics, funding, conflicts, contributions

No human, animal, or personal data; no cameras or PII anywhere in
the system. Cultural/community uses of related avatar tooling
require cultural-authority approval; that governance is outside
this toy's claims. Funding: none declared for this manuscript.
Conflicts: author is founder of Spark AI NLP, which develops
holographic display products; the toy results do not validate any
product. Contributions: J.-F.B. conceived the framework, directed
the audit program, and approved all claims; AI assistance (Muse)
implemented code, tests, statistics, and drafting under author
direction and is not an author. Federico Faggin's framing is cited
as inspiration, not endorsement or co-authorship.

## References (canonical entry points)

- Bell, J.S. (1964). On the Einstein-Podolsky-Rosen paradox.
  Physics Physique Fizika 1, 195-200.
- Clauser, J.F., Horne, M.A., Shimony, A. & Holt, R.A. (1969).
  Proposed experiment to test local hidden-variable theories.
  Physical Review Letters 23, 880-884.
- DeGroot, M.H. (1974). Reaching a consensus. Journal of the
  American Statistical Association 69, 118-121.
- Glauber, R.J. (1963). Time-dependent statistics of the Ising
  model. Journal of Mathematical Physics 4, 294-307.
- Kuramoto, Y. (1975). Self-entrainment of a population of coupled
  non-linear oscillators. Lecture Notes in Physics 39, 420-422.

Measured. Not claimed. From Fredericton, disability-led.
No one left behind.
