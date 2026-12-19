# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""SETIE science kit: classical toy simulation / metaphor ONLY.

Real API names from the measured code (repo main 632479f, v0.8 audit
f31c953 + white paper Rev4). No claim about consciousness, life, DNA,
quantum entanglement, love, reality, SETI, or any living system.
"""
from .setie import (
    C, N, STEPS, EVENT_THETA, SCALE, LEVELS, JUNCTION_DEGREE, SCHEDULES,
    aged_broadcast, arm, city_patterns, common_mode_term, cross_mean,
    crystallize_event, distribution_stats, entropy_metrics, euclid_mean,
    evolve, gene_fitness, hex_mean, level_pattern, melody, run,
    shape_metrics, stage_pattern,
)
from .entanglement import entanglement_arm, entanglement_seed
from .hexagons import hexagon_arm, superposition_metrics

__all__ = [
    "C", "N", "STEPS", "EVENT_THETA", "SCALE", "LEVELS",
    "JUNCTION_DEGREE", "SCHEDULES", "aged_broadcast", "arm",
    "city_patterns", "common_mode_term", "cross_mean",
    "crystallize_event", "distribution_stats", "entropy_metrics",
    "euclid_mean", "evolve", "gene_fitness", "hex_mean",
    "level_pattern", "melody", "run", "shape_metrics", "stage_pattern",
    "entanglement_arm", "entanglement_seed", "hexagon_arm",
    "superposition_metrics",
]
__version__ = "0.8.0"
