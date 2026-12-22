# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""SETIE holographic symphonic infinity membrane: classical toy ONLY.

SETIE = Wave of Consciousness + Schedule DNA, as metaphor labels only.
No claim about consciousness, life, DNA, quantum entanglement, love,
reality, SETI, or any living system. Levels rock..human are pattern-
complexity bands. Melody = notes quantized from a trajectory. Avatar
lock = awareness-threshold ratchet. Observer is read-only. Carriers
emit only their own state (non-oracle broadcast).
"""
import numpy as np

C, N, STEPS = 4, 20, 30
WEAK_FRAC, EVENT_THETA = 0.20, 0.55
LEVELS = ["rock", "plant", "insect", "animal", "human"]


def city_patterns():
    h = np.empty((C, N, N))
    h[0] = 1.0; h[0][:, N // 2:] = -1.0
    h[1] = 1.0; h[1][N // 2:, :] = -1.0
    yy, xx = np.mgrid[0:N, 0:N]
    h[2] = np.where((xx // 5) % 2 == 0, 1.0, -1.0)
    h[3] = np.where((xx - N / 2) ** 2 + (yy - N / 2) ** 2 < (N / 3) ** 2,
                    1.0, -1.0)
    return h


def level_pattern(level):
    yy, xx = np.mgrid[0:N, 0:N]
    if level == "rock":
        return np.ones((N, N))
    if level == "plant":
        return np.where((xx // 10) % 2 == 0, 1.0, -1.0)
    if level == "insect":
        return np.where(((xx // 2) + (yy // 2)) % 2 == 0, 1.0, -1.0)
    if level == "animal":
        return np.where((xx - N / 2) ** 2 + (yy - N / 2) ** 2
                        < (N / 3) ** 2, 1.0, -1.0)
    if level == "human":
        h = np.ones((N, N)); h[:, N // 2:] = -1.0
        inner = (xx - N / 2) ** 2 + (yy - N / 2) ** 2 < (N / 5) ** 2
        h[inner] = -h[inner]
        return h
    raise ValueError(level)


def shape_metrics(h):
    boundary = float(np.mean(np.abs(np.diff(h, axis=0)) > 0)
                     + np.mean(np.abs(np.diff(h, axis=1)) > 0))
    refl = (1.0 if np.std(h) == 0 else
            float(np.corrcoef(h.ravel(), np.fliplr(h).ravel())[0, 1]))
    return {"boundary": boundary, "reflection_corr": refl}


def cross_mean(x):
    return 0.25 * (np.roll(x, 1, 1) + np.roll(x, -1, 1)
                   + np.roll(x, 1, 2) + np.roll(x, -1, 2))


def hex_mean(x):
    """Hexagonal lattice (axial embedding): 6 neighbours, degree-6
    junctions. Neighbours (dy,dx): (+-1,0),(0,+-1),(1,-1),(-1,1)."""
    return (np.roll(x, 1, 1) + np.roll(x, -1, 1) + np.roll(x, 1, 2)
            + np.roll(x, -1, 2)
            + np.roll(np.roll(x, 1, 1), -1, 2)
            + np.roll(np.roll(x, -1, 1), 1, 2)) / 6.0


JUNCTION_DEGREE = {"cross": 4, "hex": 6, "euclid": 12}


def euclid_mean(x, r=2):
    """Wider Euclidean-radius diffusion (leaks across boundaries)."""
    acc, cnt = np.zeros_like(x), 0
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            if dy * dy + dx * dx <= r * r and (dy or dx):
                acc += np.roll(np.roll(x, dy, 1), dx, 2); cnt += 1
    return acc / cnt


def crystallize_event(traj, theta=EVENT_THETA, dur=2):
    run_ = 0
    for i, v in enumerate(traj):
        run_ = run_ + 1 if v >= theta else 0
        if run_ >= dur:
            return True, i - dur + 2
    return False, None


SCALE = [0, 2, 4, 5, 7, 9, 11, 12]


def melody(traj):
    idx = np.clip((np.asarray(traj) * len(SCALE)).astype(int),
                  0, len(SCALE) - 1)
    notes = [SCALE[i] for i in idx]
    intervals = np.diff(notes)
    _, counts = np.unique(intervals, return_counts=True)
    p = counts / counts.sum()
    ent = float(-np.sum(p * np.log2(p))) if len(p) > 1 else 0.0
    return {"notes": notes, "unique_notes": int(len(set(notes))),
            "interval_entropy": ent, "final_note": int(notes[-1])}


def aged_broadcast(u_hist, age):
    """Broadcast buffer lookup: u(t - age), zero prehistory.

    u_hist[0] is the zero prehistory buffer; u_hist[k] for k >= 1 is
    u(k - 1). The update loop appends u(t) before calling this, so
    len(u_hist) = t + 2 and index len-1-age selects u(t - age):
    age=0 is the current step's buffer, age=1 the previous step's,
    and age > t clamps to the zero prehistory.
    """
    return u_hist[max(0, len(u_hist) - 1 - age)]


GEOMETRY_MEANS = {"locality": cross_mean, "cross": cross_mean,
                  "hex": hex_mean, "euclid": euclid_mean}


def broadcast_term(u_age, f, knowing=True, G=3.0, vib_gain=1.0):
    """Knowing-broadcast term g(t) (paper 3.2, v0.14 audit).

    knowing=False zeroes the term exactly (scalar 0.0), whatever
    G / vib_gain / carrier fraction say: passive watching adds
    no field. Otherwise g = G * f * V(t) * u(t-age).
    """
    return G * f * vib_gain * u_age if knowing else 0.0


def cryst_of(x, h):
    """Crystallized proximity fraction mean(|x_i - h_i| < 0.20).

    Proximity, not sign agreement: a sign-agreeing but far site
    does not count, and the 0.20 boundary is strict.
    """
    return float(np.mean(np.abs(x - h) < 0.20))


def common_mode_term(c_res, h):
    """Common-mode resistance field term: -4 * c_res * h (paper 3.3).

    c_res >= 0 pushes the field against the target pattern h; the
    sign is negative by definition (resistance, not assistance).
    """
    return -4.0 * c_res * h


def entropy_metrics(x, h):
    # sign tie guard: exact zeros are neither source nor wrong source
    signs = np.sign(x)
    p = float(np.mean(signs > 0)); eps = 1e-12
    return {"sign_entropy": float(-(p * np.log2(p + eps)
                                    + (1 - p) * np.log2(1 - p + eps))),
            "source_overlap": float(np.mean(signs == np.sign(h))),
            "wrong_overlap": float(np.mean((signs == -np.sign(h)) & (signs != 0))),
            "sign_tie_frac": float(np.mean(signs == 0)),
            "order": float(np.mean(np.abs(x)))}


# Schedule DNA: intermediate stage patterns (reflection-antisymmetric
# stripes at 3 scales) then final city pattern. Champion allocation =
# short early dwell; long dwell wastes dose (allocation, not order).
def stage_pattern(stage, h):
    yy, xx = np.mgrid[0:N, 0:N]
    if stage == 0:
        s = np.where(xx < N // 2, 1.0, -1.0)
    elif stage == 1:
        s = np.where((xx // 5) % 2 == 0, 1.0, -1.0)
    elif stage == 2:
        s = np.where((xx // 2) % 2 == 0, 1.0, -1.0)
    else:
        return h
    return np.tile(s, (C, 1, 1)).astype(float)


SCHEDULES = {  # (stage order, dwell per stage); total steps = STEPS
    "champion": ((0, 1, 2, 3), (2, 2, 2, 24)),
    "long": ((0, 1, 2, 3), (8, 8, 8, 6)),
    "shuffled": ((2, 0, 1, 3), (2, 2, 2, 24)),
    "static": ((3,), (30,)),
    "none": ((3,), (30,)),
    # dose-matched null: identical total dwell (30) and carrier
    # fraction, dwell allocation randomized away from final stage
    "dose_null": ((0, 1, 2, 3), (24, 2, 2, 2)),
    # uniform dwell: same stages/total as champion, allocation
    # flattened -- isolates allocation credit from ordering (A4)
    "uniform": ((0, 1, 2, 3), (7, 7, 8, 8)),
}


def run(seed, f=0.11, knowing=True, repair="weak", portal_mode="gated",
        portals=0.10, portal_gain=1.5, reward="shared", love=1.0,
        geometry="locality", schedule="champion", age=0,
        avatar_lock=True, layout="scattered", observer=False,
        observer_hook=None, observer_fault=0.0,
        f_against=0.0, c_res=0.05, det=0.0, level=None, remove_after=False,
        extra_steps=10, sigma=0.03, rho=0.5, k_pin=3.0, G=3.0,
        depth=0.85, lock_theta=0.55, lock_det=0.35,
        vib_amp=0.0, vib_freq=0.10, vib_damping=0.0, inertia=0.0,
        permute_target=False, c=None, broadcast_geometry="cross",
        noise_placement="post_tanh", steps=STEPS):
    if c is not None:  # deprecated alias: c is c_res (paper 3.1/3.3)
        c_res = c
    # v0.14 audit parameters; defaults are the historical
    # implementation (degree-4 cross broadcast diffusion
    # regardless of local geometry; noise added after tanh, so
    # x can exceed [-1, 1] slightly) and are bit-identical.
    if broadcast_geometry not in GEOMETRY_MEANS:
        raise ValueError(broadcast_geometry)
    if noise_placement not in ("post_tanh", "pre_tanh"):
        raise ValueError(noise_placement)
    if not 0.0 <= rho <= 1.0:
        raise ValueError("rho must be in [0, 1]")
    if observer_fault and not observer:
        raise ValueError("observer_fault requires observer=True")
    ss = np.random.SeedSequence(seed).spawn(9)
    (r_init, r_weak, r_repair, r_car, r_against, r_noise, r_portal,
     r_layout, r_misc) = (np.random.default_rng(s) for s in ss)
    h = (np.tile(level_pattern(level), (C, 1, 1)).astype(float)
         if level else city_patterns())
    h_original = h.copy()
    if permute_target:
        # C3 control: permute target sites within each membrane,
        # preserving marginals (+1/-1 counts), breaking spatial
        # correlation. Dynamics/scoring use permuted h; original
        # overlaps reported separately in the output dict.
        for ci in range(C):
            h[ci] = r_misc.permutation(h[ci].ravel()).reshape(N, N)
    x = -depth * h + 0.10 * r_init.standard_normal((C, N, N))
    weak = r_weak.random((C, N, N)) < WEAK_FRAC
    beta = np.where(weak, 0.6, 1.8).astype(float)
    if repair == "weak":
        beta[weak] = 1.8
    elif repair == "random_dose":
        for ci in range(C):
            idx = r_repair.choice(N * N, size=int(weak[ci].sum()),
                                  replace=False)
            beta[ci].flat[idx] += 1.2
    elif repair != "none":
        raise ValueError(repair)
    pin = np.zeros((C, N, N), dtype=bool)
    n_car = int(round(f * N * N))
    if n_car:
        if layout == "clustered":
            side = int(np.ceil(np.sqrt(n_car)))
            blk = np.zeros((N, N), dtype=bool); blk[:side, :side] = True
            extra = int(blk.sum()) - n_car
            if extra > 0:
                blk.flat[np.flatnonzero(blk)[-extra:]] = False
            pin[:] = blk
        elif layout == "junction":
            # carriers only on junction sublattice (every 3rd site,
            # ~12% of sites, dose-matched to f=0.11 scattered)
            blk = np.zeros((N, N), dtype=bool); blk[::3, ::3] = True
            pin[:] = blk
        elif layout == "scattered":
            for ci in range(C):
                pin[ci].flat[r_car.choice(N * N, size=n_car,
                                          replace=False)] = True
        else:
            raise ValueError(layout)
    pin_ag = np.zeros((C, N, N), dtype=bool)
    n_ag = int(round(f_against * N * N))
    if n_ag:
        for ci in range(C):
            free = np.flatnonzero(~pin[ci])
            pin_ag[ci].flat[r_against.choice(free, size=n_ag,
                                             replace=False)] = True
    portal = r_portal.random((N, N)) < portals
    order, dwell = SCHEDULES[schedule]
    stage_at = []
    for st, d in zip(order, dwell):
        stage_at += [st] * d
    if steps < 1:
        raise ValueError(steps)
    # horizon extension: stage 3 held past STEPS; steps=STEPS
    # (default) is bit-identical to the historical run
    stage_at = (stage_at + [3] * steps)[:steps]
    mean_fn = GEOMETRY_MEANS[geometry]
    bcast_mean_fn = GEOMETRY_MEANS[broadcast_geometry]

    def cryst(xx):
        return cryst_of(xx, h)

    u_hist = [np.zeros((C, N, N))]
    x_prev = x.copy()
    traj, observed = [], 0
    locked, lock_step = False, None
    for t in range(steps):
        eta = sigma * (np.sqrt(rho) * r_noise.standard_normal()
                       + np.sqrt(1 - rho)
                       * r_noise.standard_normal((C, N, N)))
        u = bcast_mean_fn(u_hist[-1]); u[pin] = x[pin]
        u_hist.append(u)
        u_age = aged_broadcast(u_hist, age)
        # Membrane vibration: periodic modulation of knowing-broadcast
        # gain. Amplitude decays with vib_damping; large amplitude is
        # flood (gain reverses sign in troughs), not higher state.
        vib_gain = 1.0 + vib_amp * np.exp(-vib_damping * t) * np.sin(
            2.0 * np.pi * vib_freq * t)
        bcast = broadcast_term(u_age, f, knowing=knowing, G=G,
                               vib_gain=vib_gain)
        target = stage_pattern(stage_at[t], h)
        aligned = x * h
        partner = (aligned.sum(0, keepdims=True) - aligned) / (C - 1)
        if portal_mode == "gated":
            partner = np.maximum(partner, 0.0)
        elif portal_mode == "none":
            partner = np.zeros_like(partner)
        elif portal_mode != "open":
            raise ValueError(portal_mode)
        portal_field = np.where(portal, portal_gain * partner * h, 0.0)
        field = (beta * mean_fn(x)
                 + np.where(pin, k_pin * target, 0.0)
                 + np.where(pin_ag, k_pin * (-h), 0.0)
                 + bcast + portal_field
                 + (lock_det if locked else det) * x
                 + common_mode_term(c_res, h))
        if reward == "shared":
            field = field + love * bcast + 0.5 * love * portal_field
        elif reward == "proxy":
            field = field + love * np.sign(mean_fn(x))
        elif reward == "individual":
            field = field + np.where(pin, love * k_pin * h, 0.0)
        elif reward != "none":
            raise ValueError(reward)
        pre = field + inertia * (x - x_prev)
        x_new = (np.tanh(pre) + eta if noise_placement == "post_tanh"
                 else np.tanh(pre + eta))
        x_prev, x = x, x_new
        if observer:
            observed += 1
            if observer_hook is not None:
                # Shadow read: read-only copy, no RNG access, return
                # value ignored. Defaults (no hook) bit-identical.
                view = x.copy()
                view.flags.writeable = False
                observer_hook(t, view)
            if observer_fault:
                # Injected-fault canary ONLY (default 0.0): simulates
                # a shared-mutation observer bug so audits can prove
                # they catch non-zero backaction.
                x = x + observer_fault
        traj.append(cryst(x))
        if avatar_lock and not locked and traj[-1] >= lock_theta:
            locked, lock_step = True, t + 1
    event, latency = crystallize_event(traj)
    mel = melody(traj); ent = entropy_metrics(x, h)
    out = {"crystallized": traj[-1], "order": ent["order"],
           "traj": traj, "event": bool(event), "latency": latency,
           "censored_latency": float(latency if event else steps + 5),
           "observed_steps": observed, "x": x, "locked": locked,
           "lock_step": lock_step, "unique_notes": mel["unique_notes"],
           "interval_entropy": mel["interval_entropy"],
           "final_note": mel["final_note"],
           "sign_entropy": ent["sign_entropy"],
           "source_overlap": ent["source_overlap"],
           "wrong_overlap": ent["wrong_overlap"],
           "sign_tie_frac": ent["sign_tie_frac"],
           "self_knowing_carriers": float(np.mean(np.abs(x[pin] - h[pin]) < 0.20)) if pin.any() else 0.0,
           "broadcast_norm": float(np.mean(np.abs(u_hist[-1]))),
           # Higher state (toy): crystallized AND melodically coherent
           # (many distinct notes reached, final note high).
           "higher_state": float(traj[-1] * mel["unique_notes"] / 8.0
                                 * mel["final_note"] / 12.0),
           "cryst_vs_original": float(np.mean(np.abs(x - h_original) < 0.20)),
           "overlap_vs_original": float(np.mean(np.sign(x) == np.sign(h_original))),
           "target_marginals_preserved": bool(
               np.array_equal(np.sort(h.ravel()), np.sort(h_original.ravel())))}
    if remove_after:
        post = []
        for _ in range(extra_steps):
            eta = sigma * (np.sqrt(rho) * r_noise.standard_normal()
                           + np.sqrt(1 - rho)
                           * r_noise.standard_normal((C, N, N)))
            keep = locked and avatar_lock
            field = (beta * mean_fn(x)
                     + (lock_det if keep else det) * x
                     + common_mode_term(c_res, h)
                     + (np.where(pin, k_pin * h, 0.0) if keep else 0.0))
            x = (np.tanh(field) + eta
                     if noise_placement == "post_tanh"
                     else np.tanh(field + eta))
            post.append(cryst(x))
        out["post_final"] = post[-1]
        out["dip"] = bool(any(v < EVENT_THETA for v in post))
        out["recovered"] = bool(post[-1] >= EVENT_THETA)
    return out


KEYS = ("crystallized", "order", "event", "censored_latency",
        "unique_notes", "interval_entropy", "final_note",
        "sign_entropy", "source_overlap", "wrong_overlap", "locked",
        "higher_state")


def arm(seeds, **kw):
    rs = [run(s, **kw) for s in seeds]
    out = {k: float(np.mean([r[k] for r in rs])) for k in KEYS}
    out["cryst_per_seed"] = [r["crystallized"] for r in rs]
    if "post_final" in rs[0]:
        out["post_final"] = float(np.mean([r["post_final"] for r in rs]))
        out["post_per_seed"] = [r["post_final"] for r in rs]
        out["dip_rate"] = float(np.mean([r["dip"] for r in rs]))
        out["recovered_rate"] = float(np.mean([r["recovered"]
                                               for r in rs]))
    return out


# Infinity generations: genes (f, portals, love, det); diversity
# preservation by crowding/immigration vs plain tournament collapse.
GENE_BOUNDS = [(0.04, 0.20), (0.0, 0.40), (0.0, 2.0), (0.0, 0.4)]


def gene_fitness(gene, seeds):
    f, portals, love, det = gene
    a = arm(seeds, f=f, portals=portals, love=love, det=det)
    dose = f + 0.25 * portals
    return max(0.0, a["crystallized"] - 0.50) / max(dose, 1e-9), a


def evolve(seed, generations=8, pop_size=24, preserve=False,
           eval_seeds=range(710000, 710012)):
    rng = np.random.default_rng(seed)
    lo = np.array([b[0] for b in GENE_BOUNDS])
    hi = np.array([b[1] for b in GENE_BOUNDS])
    pop = lo + rng.random((pop_size, 4)) * (hi - lo)
    history = []
    for gen in range(generations):
        fits = np.array([gene_fitness(g, eval_seeds)[0] for g in pop])
        history.append({"gen": gen, "best": float(fits.max()),
                        "unique_frac": float(len(np.unique(
                            np.round(pop, 1), axis=0)) / pop_size)})
        order = np.argsort(-fits); elites = pop[order[:4]]
        children = []
        for i in range(pop_size):
            a, b = elites[rng.integers(4)], elites[rng.integers(4)]
            child = np.where(rng.random(4) < 0.5, a, b)
            child = child + rng.normal(0, 0.08, 4) * (hi - lo)
            children.append(np.clip(child, lo, hi))
        pop = np.array(children)
        if preserve:
            pop[pop_size // 2:] = lo + rng.random(
                (pop_size // 2, 4)) * (hi - lo)
    fits = np.array([gene_fitness(g, eval_seeds)[0] for g in pop])
    best = pop[int(np.argmax(fits))]
    return {"champion": [float(v) for v in best],
            "champion_fitness": float(fits.max()),
            "unique_frac": float(len(np.unique(np.round(pop, 1),
                                               axis=0)) / pop_size),
            "history": history}


def distribution_stats(vals):
    v = np.asarray(vals, dtype=float)
    hist, _ = np.histogram(v, bins=np.linspace(0, 1, 9))
    m3 = float(np.mean((v - v.mean()) ** 3)); m4 = float(
        np.mean((v - v.mean()) ** 4))
    sd = float(v.std())
    skew = m3 / sd ** 3 if sd else 0.0
    kurt = m4 / sd ** 4 if sd else 0.0
    bc = (skew ** 2 + 1) / kurt if kurt else 0.0
    return {"mean": float(v.mean()), "sd": sd,
            "median": float(np.median(v)),
            "q05": float(np.quantile(v, 0.05)),
            "q95": float(np.quantile(v, 0.95)),
            "histogram": [int(x) for x in hist],
            "bimodality_coefficient": float(bc)}
