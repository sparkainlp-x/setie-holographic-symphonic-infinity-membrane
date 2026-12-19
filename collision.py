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

v0.11 audit extensions (defaults reproduce v0.9/v0.10 exactly):
grid size n, dt substeps (relaxation refinement of the discrete
map), spin-factor controls (constant-mean / constant-RMS /
phase-scrambled), portal coupling delay separated from observer
telemetry latency, shear / high-frequency telemetry, and an exact
energy/momentum ledger. The toy is dissipative and externally
driven (pinning, portals, noise): energy and momentum are NOT
conserved; the ledger accounts every change as deterministic work
plus noise work with machine-precision residual, and the periodic
boundary leak is measured (neighbour means preserve the site sum).
"""
import numpy as np

from setie import (N, STEPS, cross_mean, hex_mean,
                   crystallize_event, entropy_metrics, common_mode_term)

COLLISION_STEP = 10


def _patterns(n):
    """Cold/hot target patterns at grid size n (n=20 = v0.9/v0.10)."""
    h = np.empty((2, n, n))
    h[0] = 1.0; h[0][:, n // 2:] = -1.0
    h[1] = 1.0; h[1][n // 2:, :] = -1.0
    return h


def _carrier_mask(rng, f, layout, n=N):
    """Carrier mask per membrane (2,n,n), dose-matched layouts."""
    pin = np.zeros((2, n, n), dtype=bool)
    n_car = int(round(f * n * n))
    if not n_car:
        return pin
    if layout == "junction":
        blk = np.zeros((n, n), dtype=bool); blk[::3, ::3] = True
        pin[:] = blk
    elif layout == "junction_dose":
        # junction sublattice subsampled evenly to exactly f dose,
        # so grid-refinement arms are not confounded by the
        # sublattice density drifting with n (49/400 at n=20)
        blk = np.zeros((n, n), dtype=bool); blk[::3, ::3] = True
        sites = np.flatnonzero(blk)
        pick = sites[np.linspace(0, len(sites) - 1, n_car).astype(int)]
        blk2 = np.zeros((n, n), dtype=bool); blk2.flat[pick] = True
        pin[:] = blk2
    elif layout == "clustered":
        side = int(np.ceil(np.sqrt(n_car)))
        blk = np.zeros((n, n), dtype=bool); blk[:side, :side] = True
        extra = int(blk.sum()) - n_car
        if extra > 0:
            blk.flat[np.flatnonzero(blk)[-extra:]] = False
        pin[:] = blk
    elif layout == "interface":
        # carriers concentrated on the interface band (central columns),
        # same total dose as scattered
        cols = [n // 2 - 1, n // 2]
        band = np.zeros((n, n), dtype=bool); band[:, cols] = True
        idx = rng.choice(np.flatnonzero(band), size=min(n_car, band.sum()),
                         replace=False)
        for m in range(2):
            pin[m].flat[idx] = True
    elif layout == "scattered":
        for m in range(2):
            pin[m].flat[rng.choice(n * n, size=n_car, replace=False)] = True
    else:
        raise ValueError(layout)
    return pin


def shear_metrics(x):
    """Read-only shear / high-frequency telemetry for state (2,n,n).

    grad_energy: mean squared neighbour difference (shear proxy).
    hf_frac: fraction of non-DC Fourier power at radial frequency
    > 0.25 cycles/site (high-frequency instability proxy).
    checker_amp: |mean(x * (-1)^(i+j))| checkerboard amplitude.
    """
    n = x.shape[-1]
    dx = np.roll(x, -1, axis=2) - x
    dy = np.roll(x, -1, axis=1) - x
    grad = np.mean(dx ** 2 + dy ** 2, axis=(1, 2))
    power = np.abs(np.fft.fft2(x, axes=(1, 2))) ** 2
    freq = np.fft.fftfreq(n)
    fy, fx = np.meshgrid(freq, freq, indexing="ij")
    hf_mask = (fx ** 2 + fy ** 2) > 0.25 ** 2
    non_dc = power.sum(axis=(1, 2)) - power[:, 0, 0]
    hf = np.where(non_dc > 0,
                  power[:, hf_mask].sum(axis=1) / np.maximum(non_dc, 1e-30),
                  0.0)
    yy, xx = np.mgrid[0:n, 0:n]
    checker = np.abs(np.mean(x * (1.0 - 2.0 * ((xx + yy) % 2)),
                             axis=(1, 2)))
    return {"grad": grad, "hf_frac": hf, "checker": checker}


def collision_run(seed, sigma_cold=0.01, sigma_hot=0.30, f=0.11,
                  layout="junction", portal_mode="gated", portals=0.10,
                  portal_gain=1.5, reward="shared", love=1.0,
                  knowing=True, observer=False, cooling=False,
                  collision_step=COLLISION_STEP, inertia=2.0,
                  geometry="hex", repair="weak", c_res=0.05,
                  hot_target="distinct", interface="portal",
                  spin_cold=0.0, spin_hot=0.0,
                  n=N, substeps=1, inertia_dt_scale=True,
                  spin_mode="phase", portal_delay=0,
                  observer_latency=0,
                  hf_probe_amp=0.0, hf_probe_step=25):
    """One cold/hot collision run.

    Membrane 0 = cold (ordered, low sigma), membrane 1 = hot
    (disordered, high sigma). Pre-collision steps evolve separately;
    from collision_step the interface couples them (unless
    portal_mode="none"). cooling=True decays sigma_hot toward
    sigma_cold after collision; otherwise it stays hot.

    Audit knobs (v0.11, defaults = v0.10): n grid size; substeps
    m splits each macro step into m relaxation substeps
    x <- x + (1/m)(tanh(field + inertia*(x-x_prev)*m) - x)
    + sigma/sqrt(m) noise (m=1 is the original discrete map);
    spin_mode phase|constant_mean|constant_rms|scrambled replaces
    the spin factor sequence by controls with matched mean/RMS or
    scrambled order; portal_delay delays the coupling partner by
    whole macro steps while observer_latency only delays read-only
    telemetry (state untouched); hf_probe_amp injects a
    checkerboard perturbation into the hot membrane at
    hf_probe_step to probe high-frequency response.
    """
    if substeps < 1:
        raise ValueError(substeps)
    ss = np.random.SeedSequence(seed).spawn(7)
    (r_init, r_weak, r_car, r_noise, r_portal, r_misc,
     r_hot) = (np.random.default_rng(s) for s in ss)
    h = _patterns(n)
    if hot_target == "permuted":
        h[1] = r_misc.permutation(h[1].ravel()).reshape(n, n)
    elif hot_target not in ("distinct", "same"):
        raise ValueError(hot_target)
    if hot_target == "same":
        h[1] = h[0]
    # cold starts ordered near its pattern; hot starts anti-pattern
    # (disordered debris state), both with small init noise
    x = np.empty((2, n, n))
    x[0] = 0.85 * h[0] + 0.10 * r_init.standard_normal((n, n))
    x[1] = -0.85 * h[1] + 0.10 * r_hot.standard_normal((n, n))
    weak = r_weak.random((2, n, n)) < 0.20
    beta = np.where(weak, 0.6, 1.8).astype(float)
    if repair == "weak":
        beta[weak] = 1.8
    elif repair != "none":
        raise ValueError(repair)
    pin = _carrier_mask(r_car, f, layout, n)
    if interface == "band":
        portal = np.zeros((n, n), dtype=bool)
        portal[:, n // 2 - 1:n // 2 + 1] = True
    elif interface == "portal":
        portal = r_portal.random((n, n)) < portals
    else:
        raise ValueError(interface)
    mean_fn = {"locality": cross_mean, "hex": hex_mean}[geometry]
    k_pin, G = 3.0, 3.0

    # spin factor controls: sequence over post-collision macro steps
    post = STEPS - collision_step
    seq = np.cos((spin_cold - spin_hot) * np.arange(post, dtype=float))
    if spin_mode == "phase":
        spin_seq = None  # continuous phase, evaluated per substep
    elif spin_mode == "constant_mean":
        spin_seq = np.full(post, seq.mean())
    elif spin_mode == "constant_rms":
        spin_seq = np.full(post, float(np.sqrt(np.mean(seq ** 2))))
    elif spin_mode == "scrambled":
        spin_seq = r_misc.permutation(seq)
    else:
        raise ValueError(spin_mode)

    def cryst(xx):
        return float(np.mean(np.abs(xx - h) < 0.20))

    def debris(xx):
        # sites near neither target nor anti-target: intermediate debris
        return float(np.mean((np.abs(xx - h) >= 0.20)
                             & (np.abs(xx + h) >= 0.20)))

    yy, xxg = np.mgrid[0:n, 0:n]
    checker_sign = 1.0 - 2.0 * ((xxg + yy) % 2)

    u_hist = np.zeros((2, n, n))
    x_prev = x.copy()
    aligned_hist = [x * h]  # prehistory = initial alignment
    traj, traj_cold, traj_hot, debris_traj = [], [], [], []
    velocity_traj = []
    observed = 0
    # conservation ledger (exact accounting, not conservation):
    # E = 0.5*mean(x^2), P = mean(x); per substep x_new = y + eta
    energy0 = 0.5 * float(np.mean(x ** 2))
    momentum0 = float(np.mean(x))
    det_work = noise_work = det_impulse = noise_impulse = 0.0
    boundary_leak = 0.0
    portal_input = 0.0
    alpha = 1.0 / substeps
    for t in range(STEPS):
        if observer:
            observed += 1
        if hf_probe_amp and t == hf_probe_step:
            # external probe injection: ledgered as deterministic
            # work / impulse so the residual stays machine-exact
            x_new_probe = x.copy()
            x_new_probe[1] = x[1] + hf_probe_amp * checker_sign
            det_work += 0.5 * float(np.mean(x_new_probe ** 2 - x ** 2))
            det_impulse += float(np.mean(x_new_probe - x))
            x = x_new_probe
        aligned_hist.append(x * h)
        # delayed coupling partner (macro-step delay, initial
        # alignment as prehistory); delay 0 = current alignment
        aligned_delayed = aligned_hist[max(0, len(aligned_hist) - 1
                                           - portal_delay)]
        x_macro_prev = x.copy()
        for sub in range(substeps):
            tf = t + sub * alpha
            sig_hot_t = sigma_hot
            if cooling and tf >= collision_step:
                frac = (tf - collision_step + alpha) / max(
                    1, STEPS - collision_step)
                sig_hot_t = sigma_hot + frac * (0.03 - sigma_hot)
            sig = np.array([sigma_cold, sig_hot_t])[:, None, None]
            eta = sig * np.sqrt(alpha) * r_noise.standard_normal((2, n, n))
            # non-oracle broadcast: diffuse own buffer, carriers emit own x
            u = cross_mean(u_hist); u[pin] = x[pin]
            u_hist = u
            bcast = G * f * u if knowing else 0.0
            aligned = aligned_delayed if portal_delay else x * h
            partner = aligned[::-1]  # other membrane's alignment
            if portal_mode == "gated":
                partner = np.maximum(partner, 0.0)
            elif portal_mode == "none":
                partner = np.zeros_like(partner)
            elif portal_mode != "open":
                raise ValueError(portal_mode)
            coupling = 1.0 if tf >= collision_step else 0.0
            # Spin phase (toy): cold clockwise (+w), hot
            # counterclockwise (-w). Interface resonance factor
            # depends on relative angular velocity: matched spin
            # (w_c == w_h) -> factor 1 constant; opposite spin ->
            # oscillates through anti-phase, mean ~0 (cancellation /
            # drag in negative half-cycles). Controls replace the
            # sequence by its mean / RMS / a scrambled order.
            if spin_seq is None:
                spin_factor = np.cos(
                    (spin_cold - spin_hot) * max(0.0, tf - collision_step))
            else:
                k = min(post - 1, max(0, t - collision_step))
                spin_factor = spin_seq[k]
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
            vel = (x - x_prev) * (substeps if inertia_dt_scale else 1.0)
            target_state = np.tanh(field + inertia * vel)
            if substeps == 1:
                y = target_state  # original discrete map, bit-exact
            else:
                y = x + alpha * (target_state - x)
            # ledger: exact decomposition of this substep
            det_work += 0.5 * float(np.mean(y ** 2 - x ** 2))
            noise_work += float(np.mean(y * eta)
                                + 0.5 * np.mean(eta ** 2))
            det_impulse += float(np.mean(y - x))
            noise_impulse += float(np.mean(eta))
            boundary_leak = max(
                boundary_leak,
                abs(float(np.mean(mean_fn(x))) - float(np.mean(x))),
                abs(float(np.mean(cross_mean(x))) - float(np.mean(x))))
            portal_input += float(np.mean(np.abs(portal_field)))
            x_prev, x = x, y + eta
        velocity_traj.append(float(np.mean(np.abs(x - x_macro_prev))))
        traj.append(cryst(x))
        traj_cold.append(float(np.mean(np.abs(x[0] - h[0]) < 0.20)))
        traj_hot.append(float(np.mean(np.abs(x[1] - h[1]) < 0.20)))
        debris_traj.append(debris(x))
    event, latency = crystallize_event(traj[collision_step:])
    ent_c = entropy_metrics(x[0], h[0]); ent_h = entropy_metrics(x[1], h[1])
    shear = shear_metrics(x)
    energy1 = 0.5 * float(np.mean(x ** 2))
    momentum1 = float(np.mean(x))
    # observer telemetry latency: delayed read-only view of traj,
    # never fed back into the state
    if observer_latency:
        tele = [traj[max(0, i - observer_latency)]
                for i in range(len(traj))]
    else:
        tele = traj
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
        "telemetry_final_cryst": tele[-1],
        # v0.11 audit telemetry (read-only)
        "shear_grad": float(np.mean(shear["grad"])),
        "shear_grad_hot": float(shear["grad"][1]),
        "hf_frac": float(np.mean(shear["hf_frac"])),
        "hf_frac_hot": float(shear["hf_frac"][1]),
        "checker_amp_hot": float(shear["checker"][1]),
        "velocity_post": float(np.mean(velocity_traj[collision_step:])),
        "energy_initial": energy0, "energy_final": energy1,
        "energy_delta": energy1 - energy0,
        "det_work": det_work, "noise_work": noise_work,
        "ledger_energy_residual": (energy1 - energy0)
        - (det_work + noise_work),
        "momentum_delta": momentum1 - momentum0,
        "ledger_momentum_residual": (momentum1 - momentum0)
        - (det_impulse + noise_impulse),
        "boundary_leak": boundary_leak,
        "portal_input": portal_input / (STEPS * substeps),
        "traj": traj, "traj_cold": traj_cold, "traj_hot": traj_hot,
        "x": x,
    }


KEYS = ("crystallized", "cryst_cold", "cryst_hot", "pre_cold", "pre_hot",
        "event", "censored_latency", "debris_final", "debris_peak_post",
        "debris_pre", "interface_debris", "order_cold", "order_hot",
        "entropy_cold", "entropy_hot", "gradient_order", "balanced",
        "spin_factor_mean",
        "shear_grad", "shear_grad_hot", "hf_frac", "hf_frac_hot",
        "checker_amp_hot", "velocity_post", "energy_initial",
        "energy_final", "energy_delta", "det_work", "noise_work",
        "ledger_energy_residual", "momentum_delta",
        "ledger_momentum_residual", "boundary_leak", "portal_input",
        "telemetry_final_cryst")


def collision_arm(seeds, **kw):
    rs = [collision_run(s, **kw) for s in seeds]
    out = {k: float(np.mean([r[k] for r in rs])) for k in KEYS}
    out["cryst_per_seed"] = [r["crystallized"] for r in rs]
    out["hot_per_seed"] = [r["cryst_hot"] for r in rs]
    out["cold_per_seed"] = [r["cryst_cold"] for r in rs]
    out["debris_per_seed"] = [r["debris_final"] for r in rs]
    out["interface_debris_per_seed"] = [r["interface_debris"] for r in rs]
    out["shear_per_seed"] = [r["shear_grad"] for r in rs]
    out["ledger_energy_residual_max"] = float(
        np.max(np.abs([r["ledger_energy_residual"] for r in rs])))
    out["ledger_momentum_residual_max"] = float(
        np.max(np.abs([r["ledger_momentum_residual"] for r in rs])))
    out["boundary_leak_max"] = float(
        np.max([r["boundary_leak"] for r in rs]))
    return out
