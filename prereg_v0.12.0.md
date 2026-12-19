<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# SETIE v0.12.0 frozen internal specification — holographic network

Frozen BEFORE measuring v0.12 scored seeds. Classical toy/metaphor
ONLY: "holographic network", "quantum network", "entanglement",
"cities", "small town" and "routing" are labels for coupled lattice
membranes (6 nodes, 20x20 each, 30 steps) linked by gated portal
masks (30% of sites). Inspired by a quantum-network headline
(connecting processors vs building bigger ones); no claim about
quantum computing/networks, entanglement, consciousness, DNA,
cities, or any living/physical system. Carriers emit only their own
state (non-oracle broadcast); observer read-only. Entanglement-
metaphor pairs share a classical latent noise component only.

Pilot disclosed, unscored (seeds 900000-900047, 48/arm, portals
0.30): isolated 0.675, ring 0.749, star 0.766, mesh 0.751, open
0.734, global routing 0.751, random routing 0.737; small-town
(sigma 0.20) included 0.462 vs excluded 0.417, carrier-boosted
0.546; hub failure at step 5: star 0.620, mesh 0.683, ring 0.683;
proxy 0.329, clustered 0.356; bigger single node (49x49, simple
half pattern, ~equal total sites) 0.927; pair-latent correlation
gain small (~+0.01 at sigma 0.2).

Scored: primary 4700000-4700095, robustness 4800000-4800095,
96/arm/split, paired. Baseline: ring/star/mesh/isolated, portals
0.30, portal_gain 1.5, gated, shared reward, junction carriers,
hex, inertia 2.0, sigma 0.03.

- N1 network beats isolated: ring >= isolated + 0.04
- N2 hub helps: star >= ring + 0.005
- N3 mesh no better than hub: mesh <= star + 0.01 AND
  mesh >= ring - 0.01
- N4 gated portals beat open: ring gated >= ring open + 0.005
- N5 global routing beats neighbour routing: global >= ring + 0.02
- N6 neighbour routing beats random routing: ring >= random + 0.005
- N7 small-town inclusion: smalltown node included >= excluded
  + 0.02 (smalltown_sigma 0.20)
- N8 routing carriers to small town: carrier-boosted smalltown
  >= included + 0.04
- N9 mesh resilience: mesh hub-fail (step 5) >= star hub-fail + 0.03
- N10 ring resilience: ring node-fail (step 5) >= star hub-fail + 0.03
- N11 network beats bigger single: ring >= big single (49x49)
- N12 entanglement-metaphor pairs: pair_latent 0.8 correlation
  >= independent + 0.05 (isolated, sigma 0.20)
- N13 controls: observer state diff == 0.0 exactly AND f=0
  event == 0
- N14 proxy/clustered traps: proxy <= ring - 0.20 AND
  clustered <= ring - 0.20
