# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Shadow-read observer audit. Classical toy simulation only.

Upgrades the counter-only observer: the hook actually reads x each
step (read-only copy, no RNG access), records a per-step SHA-256
digest, and the audit compares full per-step states, not only the
>=0.55 event / crystallized summary. An injected-fault canary
(observer_fault=1e-6) must be caught non-zero, proving the audit
is not vacuous. portal_gain=1.5, rho in [0, 1].
"""
import hashlib

import numpy as np

from setie import run

BASE = {"geometry": "hex", "inertia": 2.0, "portal_gain": 1.5}


def digest_state(x):
    x = np.ascontiguousarray(x, dtype=np.float64)
    h = hashlib.sha256()
    h.update(str(x.shape).encode())
    h.update(x.tobytes())
    return h.hexdigest()


class ShadowObserver:
    """Read-only per-step capture: states + digests, no RNG."""

    def __init__(self):
        self.states = []
        self.digests = []

    def __call__(self, t, view):
        assert t == len(self.states)
        assert not view.flags.writeable
        self.states.append(np.array(view, dtype=np.float64))
        self.digests.append(digest_state(view))


def shadow_audit(seed, fault=0.0, **kw):
    """Legacy vs shadow vs shadow+fault, same seed, per-step diff."""
    kw = {**BASE, **kw}
    legacy = run(seed, **kw)
    cap_a, cap_b = ShadowObserver(), ShadowObserver()
    shadow = run(seed, observer=True, observer_hook=cap_a, **kw)
    other = run(seed, observer=True, observer_hook=cap_b,
                observer_fault=fault, **kw)
    per_step = [float(np.max(np.abs(a - b)))
                for a, b in zip(cap_a.states, cap_b.states)]
    return {
        "seed": seed, "fault": fault,
        "sigma": kw.get("sigma", 0.03), "rho": kw.get("rho", 0.5),
        "portal_gain": kw["portal_gain"],
        "steps": len(per_step),
        "per_step_max_abs_diff": per_step,
        "max_t_max_i_abs_diff": max(per_step) if per_step else 0.0,
        "digests_shadow": cap_a.digests,
        "digests_other": cap_b.digests,
        "digests_equal": cap_a.digests == cap_b.digests,
        "final_state_max_abs_diff":
            float(np.max(np.abs(shadow["x"] - other["x"]))),
        "traj_max_abs_diff": float(max(
            abs(a - b) for a, b in zip(shadow["traj"], other["traj"]))),
        "crystallized_shadow": shadow["crystallized"],
        "crystallized_other": other["crystallized"],
        "event_shadow": shadow["event"], "event_other": other["event"],
        "observed_steps": shadow["observed_steps"],
        # Cross-version parity: shadow read changes nothing vs legacy.
        "legacy_final_bit_identical":
            bool(np.array_equal(legacy["x"], shadow["x"])),
        "legacy_traj_bit_identical": legacy["traj"] == shadow["traj"],
        "legacy_crystallized": legacy["crystallized"],
        "legacy_event": legacy["event"],
    }
