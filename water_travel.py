# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""SETIE water-medium avatar travel: classical toy metaphor ONLY.

"Avatar travel", "water", "portal" and "refraction" are labels for a
classical coupled-lattice simulation: a crystallized source membrane
emits its carrier state into a damped wave-equation slab (the "water"
medium, depth layers between the two avatars), and a destination
membrane must re-crystallize the source pattern from what arrives.
Wave speed varying with depth is the refraction metaphor (a sharp
speed step reflects, a graded profile transmits); it is a variable-
coefficient wave equation, not optics. No claim about water, holograms,
consciousness, teleportation, quantum mechanics, or any living or
physical system. Carriers emit only their own state (non-oracle:
the target pattern h never enters the emitted signal; h appears only
in the disclosed antagonistic resistance term and in scoring, as in
setie.py). Observer telemetry is read-only.
"""
import numpy as np

from setie import N, cryst_of, crystallize_event, level_pattern

STEPS_W = 60
DEPTH = 24


def _lap_z(w):
    """Second difference along depth axis 0, Neumann ends."""
    lap = np.empty_like(w)
    lap[1:-1] = w[:-2] - 2.0 * w[1:-1] + w[2:]
    lap[0] = w[1] - w[0]
    lap[-1] = w[-2] - w[-1]
    return lap


def _lap_lat(w):
    """Lateral (site-plane) Laplacian, periodic, axes 1-2."""
    return (np.roll(w, 1, 1) + np.roll(w, -1, 1)
            + np.roll(w, 1, 2) + np.roll(w, -1, 2) - 4.0 * w)


def _cross_mean2(x):
    return 0.25 * (np.roll(x, 1, 0) + np.roll(x, -1, 0)
                   + np.roll(x, 1, 1) + np.roll(x, -1, 1))


def speed_profile(depth, c=0.7, refraction="uniform"):
    """Wave speed per depth layer (refraction metaphor).

    uniform: constant c. sharp: step c_hi -> c_lo at mid-depth
    (impedance mismatch, reflects). graded: linear c_hi -> c_lo
    over the whole slab (same endpoints as sharp, smooth).
    lens: uniform in depth; lateral variation handled in run().
    """
    if refraction == "uniform" or refraction == "lens":
        return np.full(depth, float(c))
    c_hi, c_lo = 0.95, 0.35
    if refraction == "sharp":
        prof = np.where(np.arange(depth) < depth // 2, c_hi, c_lo)
        return prof.astype(float)
    if refraction == "graded":
        return np.linspace(c_hi, c_lo, depth)
    raise ValueError(refraction)


def relay_mask(layout, depth, n, f_relay, rng):
    """Relay-carrier sites in the water slab, dose-matched count.

    Relays sit on two mid-slab layers (depth//3, 2*depth//3) and
    re-emit their own state amplified (regeneration). Layouts:
    scattered (random sites), clustered (corner block), junction
    (every-3rd sublattice, count trimmed to dose), none.
    Returns bool mask (depth, n, n) and the per-layer site count.
    """
    mask = np.zeros((depth, n, n), dtype=bool)
    if layout == "none" or f_relay <= 0:
        return mask, 0
    layers = [depth // 3, 2 * depth // 3]
    n_sites = int(round(f_relay * n * n))
    for z in layers:
        if layout == "scattered":
            idx = rng.choice(n * n, size=n_sites, replace=False)
            mask[z].flat[idx] = True
        elif layout == "clustered":
            side = int(np.ceil(np.sqrt(n_sites)))
            blk = np.zeros((n, n), dtype=bool)
            blk[:side, :side] = True
            extra = int(blk.sum()) - n_sites
            if extra > 0:
                blk.flat[np.flatnonzero(blk)[-extra:]] = False
            mask[z] = blk
        elif layout == "junction":
            blk = np.zeros((n, n), dtype=bool)
            blk[::3, ::3] = True
            idx = np.flatnonzero(blk)
            if len(idx) > n_sites:  # trim to dose, evenly spaced
                idx = idx[np.linspace(0, len(idx) - 1,
                                      n_sites).astype(int)]
            mask[z].flat[idx] = True
        else:
            raise ValueError(layout)
    return mask, n_sites


def water_run(seed, depth=DEPTH, steps=STEPS_W, c=0.7,
              refraction="uniform", damping=0.01, turbulence=0.0,
              portal_mode="gated", portals=0.40, portal_gain=1.5,
              gate_theta=0.05, f=0.11, layout="junction",
              knowing=True, observer=False, relay="scattered",
              f_relay=0.11, relay_gain=1.6, kappa=0.01,
              direct=False, permute_source=False, reward="shared",
              sigma=0.03, c_res=0.05, level="human", gain=8.0,
              beta_dest=1.8, broadcast_iters=12, absorb=0.1,
              return_frames=False):
    """One avatar-to-avatar travel run through the water slab.

    Source avatar: crystallized membrane x_s ~ 0.85*h (its own
    identity pattern); its carriers emit u = x_s at carrier sites,
    zero elsewhere (non-oracle). Destination starts at -0.85*h and
    updates with the SETIE core form, driven by the received wave
    signal at exit-portal sites instead of a broadcast term.
    direct=True bypasses the slab (instant coupling control).
    Metrics: dest crystallized vs h, event/latency (gate 0.55 x2),
    arrival energy, order. Classical toy only.
    """
    if portal_mode not in ("gated", "open", "none"):
        raise ValueError(portal_mode)
    if reward not in ("shared", "proxy", "none"):
        raise ValueError(reward)
    ss = np.random.SeedSequence(seed).spawn(6)
    r_init, r_car, r_portal, r_relay, r_noise, r_misc = (
        np.random.default_rng(s) for s in ss)
    h = level_pattern(level).astype(float)
    h_emit = h.copy()
    if permute_source:  # specificity control: emit scrambled identity
        h_emit = r_misc.permutation(h.ravel()).reshape(N, N)
    x_s = 0.85 * h_emit + 0.05 * r_init.standard_normal((N, N))
    x_d = -0.85 * h + 0.10 * r_init.standard_normal((N, N))
    # source carriers
    pin = np.zeros((N, N), dtype=bool)
    n_car = int(round(f * N * N))
    if n_car:
        if layout == "junction":
            blk = np.zeros((N, N), dtype=bool)
            blk[::3, ::3] = True
            pin = blk
        elif layout == "scattered":
            pin.flat[r_car.choice(N * N, size=n_car,
                                  replace=False)] = True
        elif layout == "clustered":
            side = int(np.ceil(np.sqrt(n_car)))
            blk = np.zeros((N, N), dtype=bool)
            blk[:side, :side] = True
            extra = int(blk.sum()) - n_car
            if extra > 0:
                blk.flat[np.flatnonzero(blk)[-extra:]] = False
            pin = blk
        else:
            raise ValueError(layout)
    # source broadcast field: carriers emit own state, field diffuses
    # laterally and carriers refresh it (as in setie.py u_hist), so the
    # emitted signal is the diffused carrier field, never h itself.
    u_s = np.where(pin & knowing, x_s, 0.0)
    for _ in range(broadcast_iters):
        u_s = _cross_mean2(u_s)
        u_s[pin & knowing] = x_s[pin & knowing]
    portal = r_portal.random((N, N)) < portals
    if portal_mode == "none":
        portal[:] = False
    relays, relay_count = relay_mask(relay, depth, N, f_relay, r_relay)
    c_prof = speed_profile(depth, c=c, refraction=refraction)
    c2 = (c_prof ** 2)[:, None, None]
    if refraction == "lens":
        # lateral graded index: slower centre (higher n), phase lens
        yy, xx = np.mgrid[0:N, 0:N]
        r2 = ((xx - N / 2) ** 2 + (yy - N / 2) ** 2) / (N / 2) ** 2
        c2 = c2 * (1.0 - 0.45 * np.exp(-r2))[None, :, :]
    w = np.zeros((depth, N, N))
    v = np.zeros_like(w)
    dt = 0.5
    traj, frames, observed = [], [], 0
    arrival_energy = []
    for t in range(steps):
        if observer:
            observed += 1
        if direct:
            received = u_s.copy()
        else:
            for _ in range(2):  # wave substeps, CFL c*dt <= 0.5
                acc = c2 * _lap_z(w) + kappa * _lap_lat(w) - damping * v
                v = v + dt * acc
                # entry portal: soft forcing toward emitted carrier
                # state; gated portals open only for strong signal
                drive = portal_gain * (u_s - w[0])
                if portal_mode == "gated":
                    drive = np.where(np.abs(u_s) >= gate_theta,
                                     drive, 0.0)
                v[0] += dt * np.where(portal, drive, 0.0)
                # absorbing exit boundary (honest sink, no free gain)
                v[-1] -= dt * absorb * v[-1]
                w = w + dt * v
                if turbulence > 0:
                    w = w + turbulence * r_noise.standard_normal(w.shape)
                if relays.any():
                    # relay carriers re-emit own state, amplified
                    w[relays] = np.tanh(relay_gain * w[relays])
            received = np.where(portal, w[-1], 0.0)
            if portal_mode == "gated":
                received = np.where(np.abs(received) >= gate_theta,
                                    received, 0.0)
        arrival_energy.append(float(np.mean(received ** 2)))
        eta = sigma * r_noise.standard_normal((N, N))
        field = (beta_dest * _cross_mean2(x_d)
                 + gain * _cross_mean2(received)
                 - 4.0 * c_res * h)
        if reward == "proxy":
            field = field + 1.0 * np.sign(_cross_mean2(x_d))
        x_d = np.tanh(field) + eta
        traj.append(cryst_of(x_d, h))
        if return_frames and t % 2 == 0:
            frames.append((t, w.copy(), x_d.copy()))
    event, latency = crystallize_event(traj)
    out = {"crystallized": traj[-1], "traj": traj,
           "event": bool(event), "latency": latency,
           "censored_latency": float(latency if event else steps + 5),
           "order": float(np.mean(np.abs(x_d))),
           "arrival_energy": float(np.mean(arrival_energy[-10:])),
           "peak_energy": float(np.max(arrival_energy)),
           "observed_steps": observed, "x_dest": x_d, "h": h,
           "relay_count_per_layer": relay_count,
           "carrier_count": int(pin.sum()),
           "overlap": float(np.mean(np.sign(x_d) == np.sign(h)))}
    if return_frames:
        out["frames"] = frames
        out["x_source"] = x_s
    return out


KEYS_W = ("crystallized", "event", "censored_latency", "order", "overlap",
          "arrival_energy", "peak_energy")


def water_arm(seeds, **kw):
    rs = [water_run(s, **kw) for s in seeds]
    out = {k: float(np.mean([r[k] for r in rs])) for k in KEYS_W}
    out["cryst_per_seed"] = [r["crystallized"] for r in rs]
    out["latency_per_seed"] = [r["censored_latency"] for r in rs]
    return out
