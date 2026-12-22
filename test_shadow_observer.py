# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Shadow-read observer: zero clean, canary caught, legacy parity."""
import numpy as np
import pytest

from setie import run
from shadow_observer import BASE, ShadowObserver, shadow_audit

SLICES = [dict(sigma=0.03, rho=r) for r in (0.0, 0.5, 1.0)] + [
    dict(sigma=0.30, rho=1.0)]


def test_shadow_zero_and_legacy_bit_identical():
    for kw in SLICES:
        s = shadow_audit(6100000, **kw)
        assert s["steps"] == 30 and s["observed_steps"] == 30
        assert s["max_t_max_i_abs_diff"] == 0.0
        assert s["digests_equal"] and len(s["digests_shadow"]) == 30
        assert s["legacy_final_bit_identical"]
        assert s["legacy_traj_bit_identical"]


def test_canary_1e6_caught_nonzero():
    s = shadow_audit(6100000, fault=1e-6, sigma=0.03, rho=0.5)
    assert s["max_t_max_i_abs_diff"] > 0.0
    assert not s["digests_equal"]
    assert s["final_state_max_abs_diff"] > 0.0


def test_hook_view_read_only_and_defaults_unchanged():
    def mutate(t, view):
        view[0, 0, 0] = 0.0
    with pytest.raises(ValueError):
        run(6100000, observer=True, observer_hook=mutate, **BASE)
    a = run(6100000, **BASE)
    b = run(6100000, observer=True, **BASE)
    assert np.array_equal(a["x"], b["x"]) and a["traj"] == b["traj"]
    cap = ShadowObserver()
    run(6100000, observer=True, observer_hook=cap, **BASE)
    assert len(cap.digests) == 30


def test_rho_bounds_and_fault_requires_observer():
    with pytest.raises(ValueError):
        run(6100000, rho=1.5, **BASE)
    with pytest.raises(ValueError):
        run(6100000, observer_fault=1e-6, **BASE)
