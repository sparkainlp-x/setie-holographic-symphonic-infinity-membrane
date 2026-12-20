<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# SETIE water-travel w0.1.0 frozen internal specification

Frozen BEFORE measuring w0.1 scored seeds. Classical toy/metaphor
ONLY: "avatar travel", "water", "portal", "refraction", "relay
carriers" are labels for a damped variable-coefficient wave-equation
slab (depth 24 layers, 20x20 sites, 60 steps) between a crystallized
source membrane and a destination membrane starting at -0.85*h.
Source carriers emit only their own state (diffused broadcast field,
h never enters the signal; h appears only in the disclosed
antagonistic resistance term and scoring). No claim about water,
holograms, consciousness, teleportation, quantum mechanics, or any
living/physical system. Same-session frozen-spec caveat (PAPER.md
section 5.1) applies; no registered preregistration claimed. This
module does not consume the frozen v0.17 sensitivity seeds.

Pilot disclosed, unscored (seeds 930000-930047, 48/arm): calm cryst
0.744 overlap 0.813 event 1.00 latency 37.8; direct 0.843 latency
1.0; no-portal / knowing-off 0.047 event 0; open 0.745; murky
(damping 0.08) 0.696 latency 49.1; turbulent (noise 0.05, lateral
kappa 0.05) 0.398, turbulent-open 0.397; sharp refraction 0.517,
graded 0.686, lens 0.743 latency 43.8; shallow depth 12 latency
18.9, deep depth 48 event 0; slow c=0.4 cryst 0.161, fast c=0.95
latency 27.7; relay none 0.742, clustered 0.730, junction 0.745,
scattered (=calm) 0.744; permuted source 0.322; proxy order 0.980
overlap 0.777; source scattered 0.721, clustered 0.402.
Calibration disclosed: defaults (portals 0.40, gain 8, beta_dest
1.8, kappa 0.01, gate_theta 0.05) were set from pilot exploration
including failed regimes (kappa 0.05 collapses destination to a
uniform attractor, overlap ~0.51); pilot numbers above are from
the final defaults.

Scored: primary 8300000-8300095, robustness 8400000-8400095,
96/arm/split, paired seeds across arms. Baseline calm: depth 24,
c 0.7, damping 0.01, gated portals 0.40, junction source carriers
f=0.11, scattered relays f_relay 0.11.

- W1 travel works: calm cryst >= 0.65 AND event >= 0.90
- W2 water costs time/fidelity: calm latency >= direct + 20 AND
  calm cryst <= direct - 0.03
- W3 portals necessary: no_portal cryst <= calm - 0.40 AND
  no_portal event == 0
- W4 controls: knowing_off cryst <= 0.10 AND observer state
  diff == 0.0 exactly
- W5 gated beats open in turbulence: turb cryst >= turb_open + 0.02
- W6 murky water: murky cryst <= calm - 0.03 AND murky latency
  >= calm latency + 5
- W7 turbulence erodes: turb cryst <= calm - 0.20
- W8 graded refraction beats sharp: graded cryst >= sharp + 0.08
- W9 lens helps: lens cryst >= calm + 0.02
- W10 depth is delay: shallow latency <= calm latency - 10 AND
  deep event <= 0.10
- W11 speed is latency: fast latency <= calm latency - 5 AND
  slow cryst <= calm - 0.30
- W12 relay carriers regenerate: scattered (calm) cryst
  >= relay_none + 0.02 AND >= relay_clustered + 0.01
- W13 source layout: junction (calm) cryst >= src_scattered
  + 0.01 AND >= src_clustered + 0.20
- W14 specificity + proxy trap: permute cryst <= calm - 0.25 AND
  proxy order >= calm order + 0.03 AND proxy overlap
  <= calm overlap - 0.02
