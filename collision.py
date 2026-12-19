# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""SETIE cold/hot membrane collision: classical toy metaphor ONLY.

"CERN collision", "cold", "hot", "temperature" and "debris" are
labels for a two-membrane lattice simulation: one ordered low-noise
membrane and one disordered high-noise membrane coupled through an
interface/portal mask after a pre-collision phase. No claim about
CERN, particles, thermodynamics, quantum mechanics, consciousness,
DNA, or any living/physical system. Carriers emit only their own
state (non-oracle broadcast); observer telemetry is read-only.
"""
import numpy as np

from setie import (N, STEPS, city_patterns, cross_mean, hex_mean,
                   crystallize_event, entropy_metrics, common_mode_term)

COLLISION_STEP = 10


def _carrier_mask(rng, f, layout):
    """Carrier mask per membrane (2,N,N), dose-matched layouts."""
    pin = np.zeros((2, N, N), dtype=bool)
    n_car = int(round(f * N * N))
    if not n_car:
        return pin
    if layout == "junction":
        blk = np.zeros((N, N), dtype=bool); blk[::3, ::3] = True
        pin[:] = blk
    elif layout == "clustered":
        side = int(np.ceil(np.sqrt(n_car)))
        blk = np.zeros((N, N), dtype=bool); blk[:side, :side] = True
        extra = int(blk.sum()) - n_car
        if extra > 0:
            blk.flat[np.flatnonzero(blk)[-extra:]] = False
        pin[:] = blk
    elif layout == "interface":
        # carriers concentrated on the interface band (central columns),
        # same total dose as scattered
        cols = [N // 2 - 1, N // 2]
        band = np.zeros((N, N), dtype=bool); band[:, cols] = True
        idx = rng.choice(np.flatnonzero(band), size=min(n_car, band.sum()),
                         replace=False)
        for m in range(2):
            pin[m].flat[idx] = True
    elif layout == "scattered":
        for m in range(2):
            pin[m].flat[rng.choice(N * N, size=n_car, replace=False)] = True
    else:
        raise ValueError(layout)
    return pin


def collision_run(seed, sigma_cold=0.01, sigma_hot=0.30, f=0.11,
                  layout="junction", portal_mode="gated", portals=0.10,
                  portal_gain=1.5, reward="shared", love=1.0,
                  knowing=True, observer=False, cooling=False,
                  collision_step=COLLISION_STEP, inertia=2.0,
                  geometry="hex", repair="weak", c_res=0.05,
                  hot_target="distinct", interface="portal",
                  spin_cold=0.0, spin_hot=0.0):
    """One cold/hot collision run.

    Membrane 0 = cold (ordered, low sigma), membrane 1 = hot
    (disordered, high sigma). Pre-collision steps evolve separately;
    from collision_step the interface couples them (unless
    portal_mode="none"). cooling=True decays sigma_hot toward
    sigma_cold after collision; otherwise it stays hot.
    """
    ss = np.random.SeedSequence(seed).spawn(7)
    (r_init, r_weak, r_car, r_noise, r_portal, r_misc,
     r_hot) = (np.random.default_rng(s) for s in ss)
    pats = city_patterns()
    h = np.stack([pats[0], pats[1] if hot_target == "distinct"
                  else pats[0]])
    if hot_target == "permuted":
        h[1] = r_misc.permutation(h[1].ravel()).reshape(N, N)
    elif hot_target not in ("distinct", "same"):
        raise ValueError(hot_target)
    # cold starts ordered near its pattern; hot starts anti-pattern
    # (disordered debris state), both with small init noise
    x = np.empty((2, N, N))
    x[0] = 0.85 * h[0] + 0.10 * r_init.standard_normal((N, N))
    x[1] = -0.85 * h[1] + 0.10 * r_hot.standard_normal((N, N))
    weak = r_weak.random((2, N, N)) < 0.20
    beta = np.where(weak, 0.6, 1.8).astype(float)
    if repair == "weak":
        beta[weak] = 1.8
    elif repair != "none":
        raise ValueError(repair)
    pin = _carrier_mask(r_car, f, layout)
    if interface == "band":
        portal = np.zeros((N, N), dtype=bool)
        portal[:, N // 2 - 1:N // 2 + 1] = True
    elif interface == "portal":
        portal = r_portal.random((N, N)) < portals
    else:
        raise ValueError(interface)
    mean_fn = {"locality": cross_mean, "hex": hex_mean}[geometry]
    k_pin, G = 3.0, 3.0

    def cryst(xx):
        return float(np.mean(np.abs(xx - h) < 0.20))

    def debris(xx):
        # sites near neither target nor anti-target: intermediate debris
        return float(np.mean((np.abs(xx - h) >= 0.20)
                             & (np.abs(xx + h) >= 0.20)))

    u_hist = np.zeros((2, N, N))
    x_prev = x.copy()
    traj, traj_cold, traj_hot, debris_traj = [], [], [], []
    observed = 0
    for t in range(STEPS):
        if observer:
            observed += 1
        sig_hot_t = sigma_hot
        if cooling and t >= collision_step:
            frac = (t - collision_step + 1) / max(1, STEPS - collision_step)
            sig_hot_t = sigma_hot + frac * (0.03 - sigma_hot)
        sig = np.array([sigma_cold, sig_hot_t])[:, None, None]
        eta = sig * r_noise.standard_normal((2, N, N))
        # non-oracle broadcast: diffuse own buffer, carriers emit own x
        u = cross_mean(u_hist); u[pin] = x[pin]
        u_hist = u
        bcast = G * f * u if knowing else 0.0
        aligned = x * h
        partner = aligned[::-1]  # other membrane's alignment
        if portal_mode == "gated":
            partner = np.maximum(partner, 0.0)
        elif portal_mode == "none":
            partner = np.zeros_like(partner)
        elif portal_mode != "open":
            raise ValueError(portal_mode)
        coupling = 1.0 if t >= collision_step else 0.0
        # Spin phase (toy): cold clockwise (+w), hot counterclockwise
        # (-w). Interface resonance factor depends on relative angular
        # velocity: matched spin (w_c == w_h) -> factor 1 constant;
        # opposite spin -> oscillates through anti-phase, mean ~0
        # (cancellation / drag in negative half-cycles).
        spin_factor = np.cos(
            (spin_cold - spin_hot) * max(0, t - collision_step))
        portal_field = (coupling * spin_factor
                        * np.where(portal, portal_gain * partner * h, 0.0))
        field = (beta * mean_fn(x)
                 + np.where(pin, k_pin * h, 0.0)
                 + bcast + portal_field
                 + common_mode_term(c_res, h))
        if reward == "shared":
            field = field + love * bcast + 0.5 * love * portal_field
        elif reward == "proxy":
            field = field + love * np.sign(mean_fn(x))
        elif reward != "none":
            raise ValueError(reward)
        x_new = np.tanh(field + inertia * (x - x_prev)) + eta
        x_prev, x = x, x_new
        traj.append(cryst(x))
        traj_cold.append(cryst(x[0:1]) if False else
                         float(np.mean(np.abs(x[0] - h[0]) < 0.20)))
        traj_hot.append(float(np.mean(np.abs(x[1] - h[1]) < 0.20)))
        debris_traj.append(debris(x))
    event, latency = crystallize_event(traj[collision_step:])
    ent_c = entropy_metrics(x[0], h[0]); ent_h = entropy_metrics(x[1], h[1])
    return {
        "crystallized": traj[-1],
        "cryst_cold": traj_cold[-1], "cryst_hot": traj_hot[-1],
        "pre_cold": traj_cold[collision_step - 1],
        "pre_hot": traj_hot[collision_step - 1],
        "event": bool(event), "latency": latency,
        "censored_latency": float(latency if event else STEPS + 5),
        "debris_final": debris_traj[-1],
        "debris_peak_post": float(max(debris_traj[collision_step:])),
        "debris_pre": debris_traj[collision_step - 1],
        "interface_debris": float(np.mean(
            (np.abs(x[:, portal] - h[:, portal]) >= 0.20)
            & (np.abs(x[:, portal] + h[:, portal]) >= 0.20))),
        "order_cold": ent_c["order"], "order_hot": ent_h["order"],
        "entropy_cold": ent_c["sign_entropy"],
        "entropy_hot": ent_h["sign_entropy"],
        "gradient_order": ent_c["order"] - ent_h["order"],
        "balanced": min(traj_cold[-1], traj_hot[-1]),
        "spin_factor_mean": float(np.mean([
            np.cos((spin_cold - spin_hot) * k)
            for k in range(STEPS - collision_step)])),
        "observed_steps": observed,
        "traj": traj, "traj_cold": traj_cold, "traj_hot": traj_hot,
        "x": x,
    }


KEYS = ("crystallized", "cryst_cold", "cryst_hot", "pre_cold", "pre_hot",
        "event", "censored_latency", "debris_final", "debris_peak_post",
        "debris_pre", "interface_debris", "order_cold", "order_hot",
        "entropy_cold", "entropy_hot", "gradient_order", "balanced",
        "spin_factor_mean")


def collision_arm(seeds, **kw):
    rs = [collision_run(s, **kw) for s in seeds]
    out = {k: float(np.mean([r[k] for r in rs])) for k in KEYS}
    out["cryst_per_seed"] = [r["crystallized"] for r in rs]
    out["hot_per_seed"] = [r["cryst_hot"] for r in rs]
    out["cold_per_seed"] = [r["cryst_cold"] for r in rs]
    return out
