<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# SETIE Science Kit — v0.8 audit + white paper Rev4

**Classical toy simulation / metaphor ONLY.** No claim about
consciousness, life, DNA, quantum entanglement, love, reality,
SETI, or any living system. "Faggin waves", "Schedule DNA",
"melody", "avatar lock", and "levels" are formal metaphor labels
for components of one lattice update.

SETIE = Wave of Consciousness + Schedule DNA = Holographic
Symphonic Geometric Crystallize Infinity Membrane.
Jean-Francois Brisson, Spark AI NLP, Fredericton, NB, Canada.
Licence AGPL-3.0-only. Measured. Not claimed.

Kit label "v0.8.4" = v0.8 hardening audit (repo main `f31c953`)
+ white paper revision 4 (repo main `632479f`). It is packaging
of the actual measured code, not a new measured version.

## Quickstart

```bash
pip install -e ".[dev]"   # or: make install
make test                 # 27 unit + integration tests
make reproduce            # full 192-seed headline, exact match
make reproduce-quick      # 24 seeds, sampling difference disclosed
```

Without installing: `PYTHONPATH=src python3 reproduce_v08.py`.

## Headline measured laws (v0.8 audit, 192 seeds/arm/split)

- **Carriers hold the light:** junction carriers crystallize at
  0.835 vs scattered 0.797 vs clustered 0.345 (primary; robustness
  0.835 / 0.795 / 0.340), equal carrier dose f = 0.11,
  geometry hex, inertia 2.0.
- **Watching changes nothing:** passive observer telemetry alters
  the trajectory by exactly 0.0 (bit-identical state diff).
- **Joining flips the village:** shared reward + gated portals;
  proxy reward 0.162 and open portals 0.435 (v0.2), open-portal
  leave-one-out drop 0.087/0.090 (v0.8). Dose-matched null 0.447,
  permuted target 0.427 (v0.8 primary).
- **Classical CHSH ceiling:** shared-latent pairs saturate
  S_exact = 2.000 (empirical S = -2.00002, SE_mc 0.00138, excess
  flagged Monte Carlo noise), E(pi/4) = -0.500 triangular,
  no-signaling marginal shift 0.000. Never an honest Bell
  violation; loophole fakes are disclosed as fakes.

Full numbers: `results/v0.8_summary.json` (extracted from the
verbatim `results/results_v0.8.0.json`), `results/results_v0.8.0.md`.

## Layout

- `src/setie/setie.py` — canonical lattice update (C = 4
  membranes, N = 20 sites/side, STEPS = 30), non-oracle broadcast
  (`aged_broadcast`), common-mode resistance (`common_mode_term`,
  -4*c_res*h), read-only telemetry (`entropy_metrics`,
  wrong_overlap sign-tie guard `signs != 0`). Verbatim copy of the
  repo-root module; real generators are `city_patterns()` and the
  junction sublattice `blk[::3, ::3]` in `run()`.
- `src/setie/entanglement.py` — local hidden-variable CHSH
  baseline with exact-ceiling/SE guard, no-signaling checks,
  disclosed loopholes. Verbatim copy.
- `src/setie/hexagons.py` — hexagon geometry, weighted-pattern
  superposition metaphor, junction pairs. Verbatim except one
  relative-import line for the src layout (marked in file).
- `src/setie/__init__.py` — real API names (`run`, `arm`,
  `entanglement_arm`, ...). No invented aliases.
- `tests/test_setie.py` — the actual 27-test suite; only import
  paths and the Appendix-B excerpt source path adapted to the
  src layout.
- `reproduce_v08.py` — deterministic headline reproduction;
  full mode must match the reference to floating-point identity.
- `specs/prereg_v0.8.md` — frozen internal specification for the
  v0.8 audit (same-session timing not externally verifiable; no
  registry claim).
- `FAILS.md` — permanent ledger of historical falsifications.
- `CITATION.cff`, `pyproject.toml`, `Makefile`, `LICENSE`.

## Provenance and honesty notes

This kit replaces an outside scaffold that contained syntax and
packaging bugs (`from future`, `init.py`, `all` for `__all__`,
`se002`, broken FAILS table, invented API names and generators
that would not reproduce 0.835). Everything here is built from
the actual measured code in the parent repository; the white
paper is `../WHITE_PAPER.md` there. No SETIE DOI is claimed:
Zenodo deposit/DOI confirmation is pending, and Zenodo record
23644437 is the separate Spark AI Matrix record.
