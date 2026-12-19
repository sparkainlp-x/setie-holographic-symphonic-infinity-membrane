# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Hexagons / superposition / junctions: classical toy ONLY.

Superposition here = weighted sum of classical patterns, not quantum
superposition. Sampling frequency = weight by construction
(Born-like metaphor, disclosed), deterministic sign readout always
picks the dominant pattern where they disagree. Junction
entanglement pairs reuse the v0.5 shared-latent toy at junction
sites only; not real quantum entanglement, no signaling.
"""
import numpy as np
from .setie import JUNCTION_DEGREE, N, arm  # kit: relative import (only change vs repo root)


def _patterns():
    h1 = np.ones((N, N)); h1[:, N // 2:] = -1.0
    h2 = np.ones((N, N)); h2[N // 2:, :] = -1.0
    return h1, h2


def superposition_metrics(seed):
    rng = np.random.default_rng(seed)
    h1, h2 = _patterns()
    out = {}
    x = 0.8 * h1 + 0.2 * h2
    out["overlap_dominant"] = float(np.mean(np.sign(x) == h1))
    x_eq = 0.5 * h1 + 0.5 * h2
    out["tie_fraction_equal"] = float(np.mean(x_eq == 0))
    # sampling readout: choose pattern by weight (by construction)
    draws = rng.random(8000) < 0.8
    out["sample_freq_w08"] = float(np.mean(draws))
    out["deterministic_freq"] = 1.0  # sign readout: dominant wins
    # interference: aligned vs opposite second pattern
    xc = 0.5 * h1 + 0.5 * h1
    xd = 0.5 * h1 + 0.5 * (-h1)
    out["overlap_constructive"] = float(np.mean(np.sign(xc) == h1))
    out["overlap_destructive"] = float(np.mean(np.sign(xd) == h1))
    out["destructive_zero_frac"] = float(np.mean(xd == 0))
    # junction entanglement pairs (shared latent at junctions only)
    m = 8000
    theta = rng.uniform(0, 2 * np.pi, m)
    A = np.sign(np.cos(theta - 0.5)); A[A == 0] = 1
    B = -np.sign(np.cos(theta - 0.5)); B[B == 0] = 1
    out["junction_pair_corr"] = float(np.mean(A * B))
    theta2 = rng.uniform(0, 2 * np.pi, m)
    B2 = -np.sign(np.cos(theta2 - 0.5)); B2[B2 == 0] = 1
    out["nonjunction_corr"] = float(np.mean(A * B2))
    margs = [float(np.mean(A > 0))]
    for b in (0.0, 1.0, 2.0):
        Bb = -np.sign(np.cos(theta - b)); Bb[Bb == 0] = 1
        margs.append(float(np.mean(A > 0)))
    out["junction_marginal_shift"] = float(max(margs) - min(margs))
    return out


def hexagon_arm(seeds):
    seeds = list(seeds)
    out = {"degree_cross": JUNCTION_DEGREE["cross"],
           "degree_hex": JUNCTION_DEGREE["hex"],
           "degree_euclid": JUNCTION_DEGREE["euclid"]}
    out["cryst_cross"] = arm(seeds)["crystallized"]
    out["cryst_hex"] = arm(seeds, geometry="hex")["crystallized"]
    out["cryst_hex_rock"] = arm(seeds, geometry="hex",
                                level="rock")["crystallized"]
    out["cryst_cross_rock"] = arm(seeds, level="rock")["crystallized"]
    out["cryst_hex_insect"] = arm(seeds, geometry="hex",
                                  level="insect")["crystallized"]
    out["cryst_euclid_insect"] = arm(seeds, geometry="euclid",
                                     level="insect")["crystallized"]
    out["cryst_junction_layout"] = arm(
        seeds, geometry="hex", layout="junction")["crystallized"]
    out["higher_hex"] = arm(seeds, geometry="hex")["higher_state"]
    out["higher_hex_vib"] = arm(seeds, geometry="hex",
                                inertia=2.0)["higher_state"]
    rows = [superposition_metrics(s) for s in seeds]
    for k in rows[0]:
        out[k] = float(np.mean([r[k] for r in rows]))
    out["n_seeds"] = len(seeds)
    return out
