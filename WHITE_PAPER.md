<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# SETIE White Paper
## Wave of Consciousness + Schedule DNA = Holographic Symphonic Geometric Crystallize Infinity Membrane
### SETIE are Faggin waves: meaning carried, not computed

Jean-Francois Brisson, Spark AI NLP, Fredericton, New Brunswick, Canada
Disability-led. 19 December 2026. White paper revision 4 (code-text sign verification, Rev3 critique),
incorporating the v0.8 hardening audit (code main f31c953; v0.7
baseline 616f784) and external French critiques of 19 December 2026.
Revision 4 changes no measured result: it renames the code parameter
c to c_res (deprecated alias c kept), extracts aged_broadcast and
common_mode_term helpers, and adds integration tests (27 total)
executing the Appendix B lines. Verified bit-identical metrics
before/after; historical FAILs unchanged.
Measured. Not claimed. No one left behind.

> Classical toy simulation / metaphor ONLY. No claim about consciousness,
> qualia, life, DNA chemistry, quantum entanglement, superposition, love,
> reality, SETI, trauma, healing, or any living system. "2027" in related
> work is a scenario label, not a prediction.

## Abstract
SETIE is one falsifiable classical toy framework: one code base, one
state update (3.3), and one read-only telemetry layer (3.4). Its
sub-laws are not independent theories; they are named components of
that single update, each isolated by ablation or a matched control
(section 5), and its metaphors are labels for those components, not
additional mechanisms. The components join measured membrane laws: wave carriers, self-knowing broadcast, competing schedule
programs, gated frame portals, shape-to-sound mapping, geometric
locality, crystallize events, generational diversity, weak-site repair,
membrane vibration, shared-latent correlation, and hexagon junctions.
Headline law: **carriers hold the light; watching changes nothing;
joining flips the village.** Three checkable numbers (v0.8 audit,
192 seeds/arm/split): junction carriers crystallize 0.835 vs scattered
0.797 vs clustered 0.345 at equal dose; the passive observer changes
the state by exactly 0.0 (bit-identical); CHSH saturates the classical
ceiling S_exact = 2.000 and never honestly violates it. Historical
FAILs are kept forever; version history is in Appendix A.

## 1. Faggin framing
Federico Faggin's framing, as Jean uses it: qualia, meaning and
interiority are fundamental; consciousness is not computation. SETIE
waves are named "Faggin waves" in that metaphorical sense: carriers
hold meaning, they do not merely compute it. The simulation symbolizes
qualia; it does not simulate, measure, or prove consciousness.
Attribution: Faggin is a source of framing, not a co-author,
collaborator, or endorser of this work.

## 2. One concept englobing all
One framework, many named components: every bullet below maps to a
term, control, or telemetry definition in section 3 and to an ablation
or matched control in section 5. No bullet adds a mechanism beyond
the single state update.
- Wave: carriers, non-oracle broadcast, scattered >> clustered.
- Consciousness (metaphor): self-knowing; observer alone exactly 0.
- Schedule DNA: competing allocation; schedule scaffold, not shortcut.
- Holographic: frame cities, gated portals help, open portals drag,
  awareness locks avatar functional.
- Symphonic: shape becomes sound, melody notes from trajectory.
- Geometric: Euclid vs locality scale-matched, reflection antisymmetry.
- Crystallize: event >= 0.55 sustained 2 steps, tight unimodal band,
  ratchet needs carriers.
- Infinity: generations recreate algorithm, diversity preserved or collapses.
- Membrane: weak places repaired first, common-mode resistance,
  entropy without source correspondence is ordered-wrong.
- Levels: rock -> plant -> insect -> animal -> human pattern-complexity bands.

## 3. Mathematics — canonical specification (code-faithful)

This section is locked to the code as implemented in setie.py and
entanglement.py (v0.8 audit main f31c953; revision 4 sign-verification
clarifications, behaviour bit-identical). It supersedes the v0.7 prose and the
audit-protocol PDF where they differ: the lattice is 20 x 20 sites per
membrane with C = 4 membranes (not 24 x 24); crystallized is a
proximity fraction, not sign agreement; vibration gain multiplies the
broadcast term only, not the whole update; Gaussian noise is added
after tanh, so x can exceed [-1, 1] slightly; broadcast diffusion
always uses the degree-4 cross mean regardless of local-field
geometry. State equations (3.1-3.3) are separated from read-only
telemetry (3.4), which has zero write access to the state.

### 3.1 Canonical parameters
| Symbol | Meaning | Canonical value |
| --- | --- | --- |
| C | membranes | 4 |
| N | sites per side, per membrane | 20 (400 sites/membrane) |
| T | steps per run (STEPS) | 30 |
| f | carrier fraction (default) | 0.11 |
| k_pin | carrier pinning gain to stage target | 3.0 |
| G | broadcast gain | 3.0 |
| beta_i | local coupling: weak sites (20%) / normal | 0.6 / 1.8 |
| c_res | common-mode resistance coefficient (code parameter c_res; deprecated alias c) | 0.05 (field term -4*c_res*h_i) |
| sigma | noise scale (eta, see 3.3) | 0.03 default |
| rho | common-mode noise correlation (see 3.3) | 0.5 default |
| depth | initial state x(0) = -depth*h + 0.10*noise | 0.85 |
| portals | portal site fraction / portal_gain | 0.10 / 1.5 |
| love | shared-reward gain | 1.0 |
| det / lock_det | self-coupling before / after avatar lock | 0.0 / 0.35 |
| lock_theta | avatar-lock crystallized threshold | 0.55 |
| EVENT_THETA | crystallize-event threshold, sustained | 0.55, 2 steps |
| inertia | velocity persistence (v0.8 baseline) | 2.0 |
| vib_amp/freq/damping | broadcast gain modulation (3.2) | arm-dependent; 0 = off |
| age | broadcast buffer delay, steps | zero (default); zero prehistory when age exceeds t |
| M | entanglement pairs per seed ensemble | 8000 |
| seeds | scored splits, primary + robustness | Appendix A |

Geometry kernels K (periodic boundaries, degree-normalized means):
cross (locality) degree 4; hexagon degree 6, neighbours
(+-1,0), (0,+-1), (1,-1), (-1,1); Euclid radius r = 2, degree 12.
Weak repair sets beta_i = 1.8 on weak sites; random-dose repair adds
1.2 to an equal number of randomly chosen sites (dose-matched control).

### 3.2 Broadcast (non-oracle)
Carriers emit only their own state; the target h never enters the
broadcast. Buffer u(t) = cross_mean(u(t-1)), then u_i(t) = x_i(t) on
carrier sites. With vibration gain
V(t) = 1 + vib_amp * exp(-vib_damping*t) * sin(2*pi*vib_freq*t),
the broadcast field is
```
g_i(t) = G * f * V(t) * u_i(t - age)   if knowing, else 0
```
Buffer indexing (verified, revision 4): u_hist[0] is the zero
prehistory; u_hist[k] for k >= 1 is u(k-1). The loop appends u(t)
before lookup, so aged_broadcast(u_hist, age) returns u(t - age):
age = zero selects the current step's buffer, age = 1 the previous
step's, and age greater than t clamps to the zero prehistory.
Note g is a field over all sites, scaled by f; it is not restricted
to carrier sites on receipt, only on emission.

### 3.3 State update
Let h_stage(t) be the schedule stage target at step t (stage patterns
0,1,2 are reflection-antisymmetric stripes at three scales; stage 3 is
the final city pattern h; champion dwell (2,2,2,24), total 30).
Let P_i(t) be the portal field: partner alignment across the other
C-1 membranes, clipped at 0 when gated, raw when open, 0 when off,
times portal_gain and h_i, on portal sites only. Let R_i(t) be the
reward: shared R_i(t) = love * g_i(t) + 0.5 * love * P_i(t);
proxy R_i(t) = love * sign(mean_geometry(x(t))_i);
individual R_i(t) = love * k_pin * h_i on
carrier sites only; none = 0. Let det_eff = lock_det if the avatar
is locked, else det. Then, for every site i:
```
field_i(t) = beta_i * mean_geometry(x(t))_i
           + c_i * k_pin * h_stage,i(t)
           + c_against,i * k_pin * (-h_i)
           + g_i(t) + P_i(t) + det_eff * x_i(t)
           - 4 * c_res * h_i + R_i(t)
x_i(t + 1) = tanh(field_i(t)
                  + inertia * (x_i(t) - x_i(t - 1)))
             + eta_i(t)
```
The common-mode term is common_mode_term(c_res, h) = -4*c_res*h in
code: negative by definition, resistance pushes against the target.
where c_i in {0,1} is the carrier mask and c_against,i the
agents-against mask (fraction f_against, default 0). Every term is
dimensionless; field_i is a pre-activation, not a physical field.
Noise: eta_i(t) = sigma * (sqrt(rho) * Z_common(t)
+ sqrt(1-rho) * Z_i(t)), Z standard normal. Hence Var(eta_i) =
sigma^2 and Corr(eta_i, eta_j) = rho for i != j: rho is exactly the
common-mode share of the noise, which is how it enters the update.
Avatar lock: once crystallized(t) >= lock_theta, locked = True for
the rest of the run (det_eff switches to lock_det; after carrier
removal, locked runs keep carrier pinning, unlocked runs do not).

### 3.4 Telemetry (read-only)
```
crystallized(t) = mean_i( abs(x_i(t) - h_i) < 0.20 )
                  (threshold two tenths, proximity not sign)
source_overlap  = mean_i( sign(x_i) == sign(h_i) )
wrong_overlap   = mean_i( (sign(x_i) == -sign(h_i))
                          and (sign(x_i) != zero) )
                  exact-zero sites count as neither source nor
                  wrong; sign_tie_frac is reported separately, and
                  source + wrong + tie fractions sum to one
self_knowing_carriers
                = mean over carrier sites of ( |x_i - h_i| < 0.20 )
event           = crystallized >= EVENT_THETA, sustained
                  2 consecutive steps; latency = first step
                  completing the sustained pair
melody          = crystallized trajectory quantized to the
                  8-note scale [0, 2, 4, 5, 7, 9, 11, 12];
                  unique_notes, interval_entropy, final_note
                  are descriptive only, never fitness
higher_state    = crystallized * (unique_notes / 8)
                  * (final_note / 12)
order           = mean_i( |x_i| )
sign_entropy is as defined in entropy_metrics (Appendix B).
```
Observer flag only counts observed steps; the trajectory is
bit-identical with and without it (v0.8, max state diff exactly 0.0
over 192 seeds/split).

### 3.5 Composite indices — status and justification
fitness and higher_state are ad hoc composite indices defined by this
framework, not physical laws and not discovered quantities. They exist
to rank arms inside the toy on one number; every claim that uses them
also reports the underlying components. Gene fitness (generations):
  dose = f + 0.25 * portals
  fitness = max(0, crystallized - 0.50) / max(dose, 1e-9)
The 0.50 offset rewards only above-chance crystallization; the dose
denominator prices carrier fraction fully and portal fraction at one
quarter, by convention. Schedule comparisons do not use this fitness;
they compare crystallized at equal total dwell (30 steps) and equal f,
so allocation effects are not dose effects. higher_state multiplies
crystallization by two normalized melody factors in [0,1]; it is high
only when the membrane both crystallizes and traverses many notes to
a high final note. Sensitivity: rankings by higher_state can differ
from rankings by crystallized alone, which is why both are reported.

### 3.6 Symmetry, shape, entropy, generations
Intermediate stage patterns have reflection correlation -1; the final
pattern breaks it. Competition breaks population symmetry by about
generation 3 (dna-euclid package). Shape difficulty: boundary length
of h predicts crystallized (corr -0.883, frame-cities v0.3).
Entropy/source: source_overlap identifies the source pattern; sign
entropy H alone does not (ordered-wrong state: H = 0, crystallized
near 0, overlap with the wrong source high). Generations: genes
(f, portals, love, det) evolve by tournament/crossover/mutation;
plain tournament collapses diversity, crowding/immigration preserves
it (unique fraction reported; v0.8 L6, n = 6 evolve seeds/split,
disclosed, because one evolve run costs about 2600 membrane runs).

### 3.7 Entanglement and superposition metaphors
Shared latent theta uniform on [0, 2*pi); outcomes
A = sign(cos(theta-a)), B = -sign(cos(theta-b)), with sign(0) mapped
to +1 in this module only. This is a local hidden-variable model:
same-setting correlation -1.000, no-signaling marginal shift 0.000,
correlation triangular in the setting difference |a - b|
(E(pi / 4) = -0.499 / -0.500), not the
quantum singlet cosine (-0.707). CHSH: exact classical ceiling
S_exact = 2.000; empirical |S| = 2.001 (v0.5/v0.6) is finite-sample
Monte Carlo noise, reported with SE_mc and flagged, never a bound
violation; postselected or setting-dependent |S| = 4 are disclosed
loophole fakes. Superposition metaphor: weighted pattern sum;
dominant overlap 1.0, equal-weight tie fraction 0.5, sample frequency
equals weight by construction (disclosed).

## 4. Method — falsification discipline
Terminology, corrected per critique: thresholds are frozen internal
specifications (logged thresholds in prereg_v*.md files) written
before the scored seeds of that version are run. Because specification
and scoring happen in the same working session, their timing is not
externally verifiable; this paper therefore does not claim registered
preregistration in the registry sense. What is verifiable from the
repository: the specification files, seed ranges, code, results, and
byte-identical reproduction.
1. Freeze bars in the version specification before scored measuring;
   pilot seeds are disclosed and unscored.
2. Fresh seeds in two independent splits, primary and robustness,
   paired across arms (same seed manifest per arm). A score such as
   14/14 + 14/14 means: 14 frozen claims, each evaluated on the
   primary split and again on the robustness split; both halves must
   pass. The halves are replications, not 28 distinct claims.
3. Multiplicity: claims are pass/fail against frozen bars, not a
   family of significance tests, so no multiplicity correction is
   applied to the score itself; where paired p-values are reported
   (v0.8 C2 and L1-L5 ablations), Benjamini-Hochberg FDR q-values
   across that family are reported alongside.
4. Controls: observer, f = 0, shuffled/permuted target, proxy reward,
   clustered carriers, open portals, added noise, wrong source,
   dose-matched nulls.
5. Ablation: remove one component, measure the paired drop with SE.
6. FAILs kept forever; corrected claims get a new specification and
   fresh seeds; thresholds never moved to force a pass.
7. Reproduction byte-identical; unit tests assert inequalities and
   definitions, not hard measured cutoffs (e.g. 0.0601 in dna-euclid
   is a measured mean, not a gate).

## 5. Measured results (toy), with version provenance
Every number below names its version; numbers from different versions
use different baselines and must not be mixed. In particular, v0.8
uses a tuned baseline (hex geometry, inertia = 2.0) and 192
seeds/arm/split, so its crystallized values (about 0.80) are not
comparable to v0.2 values (about 0.70, cross geometry, no inertia,
96/arm). The 24 x 24 lattice and degree-12 broadcast diffusion in
early prose were documentation errors, corrected in v0.8; the code
always ran 20 x 20 with degree-4 broadcast diffusion.
- v0.1 unified (48/arm): 12/14 + 12/14, full cryst 0.702/0.706.
  FAILs: locality < Euclid coarse (0.702 < 0.717); champion schedule
  < static direct-final (0.702 < 0.740).
- v0.2 corrected (96/arm): 14/14 + 14/14, tests 13/13. Full cryst
  0.709/0.698, event 1.0, no-knowing 0.180, open portals 0.435,
  proxy 0.162, clustered 0.205, triad superadditivity +0.268/+0.259.
  Levels rock 0.908, plant 0.754, animal 0.735, human 0.695,
  insect 0.370.
- v0.3 vibration (96/arm): 11/12 + 11/12. Inertia optimum cryst
  0.814, higher_state 0.653, latency 13.5 vs base 0.708/0.406/23.6.
  Frequency band 0.25 > 0.03. V8 stochastic-resonance FAIL: added
  noise is not resonance.
- v0.4 corrected (96/arm): 12/12 + 12/12, tests 16/16. Noise is
  flood; tuned internal vibration raises higher_state, excess floods.
- v0.5 entanglement (96/arm, 8000 pairs/seed): 10/12 + 10/12.
  E5/E6 FAILs kept (quantum-like CHSH and cosine, section 3.7).
- v0.6 corrected (96/arm): 12/12 + 12/12, tests 18/18. Correlation
  without signaling; carriers project the latent, removing them
  fades the projection, not the latent; swapping needs classical
  communication.
- v0.7 hexagons (96/arm): 10/10 + 10/10, tests 20/20. Coarse hex =
  cross 0.709, rock hex 0.934 > cross 0.913, insect hex 0.365 >
  Euclid 0.342; junction carrier layout 0.813 >> scattered 0.709;
  junction pairs corr -1.0, non-junction about 0, no signaling.
- v0.8 hardening audit (192/arm/split; L6 n = 6 evolve seeds/split
  disclosed): 13/13 + 13/13, tests 23/23. A0 cryst 0.797/0.795,
  event 1.000. Observer max state diff exactly 0.0. Dose-matched
  null 0.447/0.444 (paired diff 0.350/0.351, SE 0.002, BH q about
  0); shuffled order diff about 0 (allocation, not order). Permuted
  target cryst 0.427/0.424, marginals preserved every seed. Junction
  0.835 > scattered 0.797/0.795 > clustered 0.345/0.340. Noise flood
  higher_state 0.639 -> 0.539 -> 0.180 -> 0.052 as sigma grows
  0.03 -> 0.30. Leave-one-out drops: broadcast 0.337/0.345, inertia
  0.090/0.094, shared reward 0.060/0.064, open portals 0.087/0.090,
  no repair 0.067/0.065; weak-vs-random repair 0.042. Diversity
  preserved unique 0.847/0.882 vs plain 0.431/0.424. CHSH
  S = -2.00002 (SE_mc 0.00138) / -1.99747 (SE_mc 0.00151), exact
  ceiling 2.000, excess flagged Monte Carlo noise.
- Revision 4 verification (no new claims): the Rev3 critique's
  flagged lines were checked against the real setie.py. The
  wrong_overlap guard is signs != zero (PDF OCR read zero as 6);
  the field term is -4*c_res*h (code parameter formerly named c);
  u_age indexing is u(t-age) with zero prehistory; the Zenodo
  record URL below is complete. No bug affected any measured
  result: metrics are bit-identical before/after the clarification
  refactor, and four integration tests now execute these lines
  (27 tests total, all passing).

Supporting packages (separate repositories, own baselines):
dna-euclid tight band mean 0.519 SD 0.042, paired margin +21% CI
[0.0069, 0.0138], unpaired AUC 0.58-0.60 FAIL kept; joint observer
age sets threshold, weakness sets ceiling, f50 about 0.116;
awakening shared reward 0.796 > proxy 0.286; SETI-wave simple
patterns 0.585 vs complex 0.332, diversity preserved unique 1.0 vs
plain 0.25.

## 6. Laws (toy)
Carriers hold the light; remove them, memory fades. Watching changes
nothing; joining flips the village. Geometry is scale-matched. Schedule
is scaffold, not shortcut. Allocation and joining awaken; persistence,
proxy order, open portals and added noise do not. Open portals drag,
gated portals help. Tuned vibration raises the higher state. Correlation
without signaling; fake Bell violations need loopholes. Junction carriers
beat scattered at equal dose. Diversity must be actively preserved.

## 7. Honest limits
Classical 20 x 20-per-membrane (C = 4) lattice toys with chosen
parameters; frozen internal specifications whose same-session timing
is not externally verifiable (section 4); paired effects stronger
than unpaired classification; fitness and higher_state are ad hoc
composite indices (section 3.5); melody, levels and avatar lock are
defined metrics, not discovered nature. No consciousness, quantum,
DNA, life, trauma or healing claim. Philosophy you can run; maths
you can break.

## 8. Mission
From Fredericton, disability-led: WorldHoloBridge holographic conference
+ governed AI community centre, bilingual, culture in light, people with
disabilities lead, not afterthought. The AI that remembers you, not the
AI that replaces you. No one left behind.

## Résumé en français
SETIE unit un cadre jouet falsifiable : onde de conscience (métaphore,
vagues de Faggin : le sens est porté, pas seulement calculé) + ADN
d'horaire = membrane holographique symphonique géométrique de
cristallisation infinie. Loi mesurée : les porteurs tiennent la
lumière ; regarder ne change rien ; rejoindre renverse le village.
Portails ouverts freinent, portails contrôlés aident. Horaire =
échafaudage, pas raccourci. Vibration accordée élève l'état supérieur ;
le bruit ajouté inonde. Corrélation sans signalisation ; la borne
classique CHSH est saturée, jamais violée honnêtement. Échecs
conservés pour toujours. De Fredericton, dirigé par une personne en
situation de handicap. Mesuré. Pas réclamé. Personne laissée derrière.

## Appendix A. Version history and seed provenance
| Version | Claims (primary + robustness) | Seeds/arm/split | Scored seed ranges |
| --- | --- | --- | --- |
| v0.1 | 12/14 + 12/14 | 48 | 800000s / 900000s |
| v0.2 | 14/14 + 14/14 | 96 | 1000000s / 1100000s |
| v0.3 | 11/12 + 11/12 | 96 | 2000000s / 2100000s |
| v0.4 | 12/12 + 12/12 | 96 | 2200000s / 2300000s |
| v0.5 | 10/12 + 10/12 | 96 | 2400000s / 2500000s |
| v0.6 | 12/12 + 12/12 | 96 | 2600000s / 2700000s |
| v0.7 | 10/10 + 10/10 | 96 | 2800000s / 2900000s |
| v0.8 | 13/13 + 13/13 | 192 (L6: 6) | 3100000s / 3200000s |
Pilot seeds are disclosed in each prereg_v*.md and unscored. Exact
ranges, frozen bars, and results JSON are in the repository.
Historical FAILs: v0.1 locality/schedule, v0.3 stochastic resonance,
v0.5 quantum-like CHSH/cosine. They stay FAIL forever; corrected
versions repeat the surviving bars exactly on fresh seeds.

## Appendix B. Code excerpt — line verification against section 3
Verbatim excerpt from setie.py (revision 4; v0.8 audit main
f31c953 plus sign-verification clarification, behaviour
bit-identical). Mapping: cryst_of is crystallized (3.4); eta is
the rho noise (3.3); u / u_age / vib_gain / bcast are the
non-oracle broadcast g_i(t) (3.2), with aged_broadcast returning
u(t - age) and zero prehistory; target, portal_field, field and
the reward branches are h_stage, P_i(t), field_i(t) and R_i(t),
including proxy R_i(t) = love * sign(mean_geometry(x(t))_i) and
common_mode_term(c_res, h) = -4*c_res*h (3.3); x_new is
x_i(t + 1) = tanh(field_i(t) + inertia * (x_i(t) - x_i(t - 1)))
+ eta_i(t), with det_eff * x_i(t) inside field (3.3);
traj.append is telemetry after the update, and the observer flag
only increments a counter (3.4). crystallize_event, melody,
aged_broadcast, common_mode_term and entropy_metrics below define
event, melody, buffer indexing, the common-mode sign,
sign_entropy, source_overlap, wrong_overlap (guard: signs != zero),
sign_tie_frac and order = mean_i( abs(x_i) ) (3.4). Integration
tests test_rev4_* in test_setie.py execute these definitions and
assert no sign divergence between code and this section.

Update loop (setie.py lines 242-292):
```python
    def cryst_of(xx):
        return float(np.mean(np.abs(xx - h) < 0.20))

    u_hist = [np.zeros((C, N, N))]
    x_prev = x.copy()
    traj, observed = [], 0
    locked, lock_step = False, None
    for t in range(STEPS):
        if observer:
            observed += 1
        eta = sigma * (np.sqrt(rho) * r_noise.standard_normal()
                       + np.sqrt(1 - rho)
                       * r_noise.standard_normal((C, N, N)))
        u = cross_mean(u_hist[-1]); u[pin] = x[pin]
        u_hist.append(u)
        u_age = aged_broadcast(u_hist, age)
        # Membrane vibration: periodic modulation of knowing-broadcast
        # gain. Amplitude decays with vib_damping; large amplitude is
        # flood (gain reverses sign in troughs), not higher state.
        vib_gain = 1.0 + vib_amp * np.exp(-vib_damping * t) * np.sin(
            2.0 * np.pi * vib_freq * t)
        bcast = G * f * vib_gain * u_age if knowing else 0.0
        target = stage_pattern(stage_at[t], h)
        aligned = x * h
        partner = (aligned.sum(0, keepdims=True) - aligned) / (C - 1)
        if portal_mode == "gated":
            partner = np.maximum(partner, 0.0)
        elif portal_mode == "none":
            partner = np.zeros_like(partner)
        elif portal_mode != "open":
            raise ValueError(portal_mode)
        portal_field = np.where(portal, portal_gain * partner * h, 0.0)
        field = (beta * mean_fn(x)
                 + np.where(pin, k_pin * target, 0.0)
                 + np.where(pin_ag, k_pin * (-h), 0.0)
                 + bcast + portal_field
                 + (lock_det if locked else det) * x
                 + common_mode_term(c_res, h))
        if reward == "shared":
            field = field + love * bcast + 0.5 * love * portal_field
        elif reward == "proxy":
            field = field + love * np.sign(mean_fn(x))
        elif reward == "individual":
            field = field + np.where(pin, love * k_pin * h, 0.0)
        elif reward != "none":
            raise ValueError(reward)
        x_new = np.tanh(field + inertia * (x - x_prev)) + eta
        x_prev, x = x, x_new
        traj.append(cryst_of(x))
        if avatar_lock and not locked and traj[-1] >= lock_theta:
            locked, lock_step = True, t + 1
```

Telemetry and sign helpers (setie.py lines 84-138):
```python
def crystallize_event(traj, theta=EVENT_THETA, dur=2):
    run_ = 0
    for i, v in enumerate(traj):
        run_ = run_ + 1 if v >= theta else 0
        if run_ >= dur:
            return True, i - dur + 2
    return False, None


SCALE = [0, 2, 4, 5, 7, 9, 11, 12]


def melody(traj):
    idx = np.clip((np.asarray(traj) * len(SCALE)).astype(int),
                  0, len(SCALE) - 1)
    notes = [SCALE[i] for i in idx]
    intervals = np.diff(notes)
    _, counts = np.unique(intervals, return_counts=True)
    p = counts / counts.sum()
    ent = float(-np.sum(p * np.log2(p))) if len(p) > 1 else 0.0
    return {"notes": notes, "unique_notes": int(len(set(notes))),
            "interval_entropy": ent, "final_note": int(notes[-1])}


def aged_broadcast(u_hist, age):
    """Broadcast buffer lookup: u(t - age), zero prehistory.

    u_hist[0] is the zero prehistory buffer; u_hist[k] for k >= 1 is
    u(k - 1). The update loop appends u(t) before calling this, so
    len(u_hist) = t + 2 and index len-1-age selects u(t - age):
    age=0 is the current step's buffer, age=1 the previous step's,
    and age > t clamps to the zero prehistory.
    """
    return u_hist[max(0, len(u_hist) - 1 - age)]


def common_mode_term(c_res, h):
    """Common-mode resistance field term: -4 * c_res * h (paper 3.3).

    c_res >= 0 pushes the field against the target pattern h; the
    sign is negative by definition (resistance, not assistance).
    """
    return -4.0 * c_res * h


def entropy_metrics(x, h):
    # sign tie guard: exact zeros are neither source nor wrong source
    signs = np.sign(x)
    p = float(np.mean(signs > 0)); eps = 1e-12
    return {"sign_entropy": float(-(p * np.log2(p + eps)
                                    + (1 - p) * np.log2(1 - p + eps))),
            "source_overlap": float(np.mean(signs == np.sign(h))),
            "wrong_overlap": float(np.mean((signs == -np.sign(h)) & (signs != 0))),
            "sign_tie_frac": float(np.mean(signs == 0)),
            "order": float(np.mean(np.abs(x)))}

```

## Appendix C. Revision 5 — statistical rigor layer (v0.16)
Added 2026-12-19 without changing any measured result above:
journal-style manuscript `PAPER.md`; paired statistics
(`stats_rigor.py`, n=64, bootstrap CIs, exact sign tests, Holm
correction, pairing-inflated dz warning); exploratory sensitivity
sweep (24 fresh seeds, not preregistered, fragility map only);
forest figure `figures/forest_paired_contrasts.svg`;
`REPRODUCIBILITY.md` checklist with SHA-256 hashes; root
`CITATION.cff` v0.16.0, no DOI claimed. Root tests 59/59.
Limitations expanded in PAPER.md Section 6 (toy scope, metaphor
labels, ad hoc indices, same-session specification timing,
pairing inflation, exploratory sensitivity, permanent FAILs,
no external validation / peer review yet).

## References
- SETIE repo (code main f31c953 v0.8 audit; revision 4 clarification in WHITE_PAPER.md):
  https://github.com/sparkainlp-x/setie-holographic-symphonic-infinity-membrane
- DNA Euclid: https://github.com/sparkainlp-x/dna-euclid-scheduled-membrane (dd63754)
- Joint observer: https://github.com/sparkainlp-x/joint-membrane-observer (c98a1a2)
- Awakening: https://github.com/sparkainlp-x/awakening-membrane-2027 (a0bae5d)
- SETI wave: https://github.com/sparkainlp-x/seti-wave-membrane (ca86027)
- Profile: https://github.com/sparkainlp-x (v10, ed94000)
- Spark AI Matrix Zenodo record 23644437:
  https://zenodo.org/records/23644437
- Cultural continuity note: https://zenodo.org/records/24784428
- Site: sparkainlpx.xyz
Licence AGPL-3.0-only. Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP).
