# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Water-travel contract tests. Classical toy only."""
import numpy as np
import pytest

from water_travel import relay_mask, speed_profile, water_run


def test_observer_exact_null():
    a = water_run(8500000, observer=False)
    b = water_run(8500000, observer=True)
    assert np.max(np.abs(a["x_dest"] - b["x_dest"])) == 0.0
    assert b["observed_steps"] == 60


def test_no_portal_no_travel():
    r = water_run(8500001, portal_mode="none")
    assert r["crystallized"] < 0.15 and not r["event"]


def test_knowing_off_no_travel():
    r = water_run(8500002, knowing=False)
    assert r["crystallized"] < 0.15 and not r["event"]


def test_calm_travels_and_delayed_vs_direct():
    calm = water_run(8500003)
    direct = water_run(8500003, direct=True)
    assert calm["event"] and direct["event"]
    assert calm["censored_latency"] > direct["censored_latency"] + 10


def test_speed_profile_refraction():
    sharp = speed_profile(24, refraction="sharp")
    graded = speed_profile(24, refraction="graded")
    assert sharp[0] == graded[0] and sharp[-1] == graded[-1]
    assert np.max(np.abs(np.diff(graded))) < np.max(np.abs(np.diff(sharp)))
    with pytest.raises(ValueError):
        speed_profile(24, refraction="bogus")


def test_relay_dose_matched():
    rng = np.random.default_rng(0)
    counts = {}
    for layout in ("scattered", "clustered", "junction"):
        mask, per_layer = relay_mask(layout, 24, 20, 0.11, rng)
        counts[layout] = int(mask.sum())
        assert per_layer == 44
    assert len(set(counts.values())) == 1  # 2 layers x 44


def test_invalid_modes_raise():
    with pytest.raises(ValueError):
        water_run(1, portal_mode="bogus")
    with pytest.raises(ValueError):
        water_run(1, layout="bogus")
