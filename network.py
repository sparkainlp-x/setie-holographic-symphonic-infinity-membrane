# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""SETIE holographic network: classical toy metaphor ONLY.

"Holographic network", "quantum network", "entanglement", "cities"
and "small town" are labels for coupled lattice membranes (nodes)
linked by gated portal masks. Inspired by the idea that connecting
processors can matter more than building a bigger one; no claim
about quantum computing/networks, entanglement, consciousness, DNA,
cities, or any living/physical system. Carriers emit only their own
state (non-oracle broadcast); observer telemetry is read-only.
Entanglement-metaphor pairs share a classical latent noise component
only: correlation without signaling, classical bound respected.
"""
import numpy as np

from setie import N, STEPS, cross_mean, hex_mean, crystallize_event

K_NODES = 6


def _node_patterns(k, n):
    """Deterministic distinct target pattern per node (city labels)."""
    yy, xx = np.mgrid[0:n, 0:n]
    base = [
        np.where(xx < n // 2, 1.0, -1.0),
        np.where(yy < n // 2, 1.0, -1.0),
        np.where((xx // 5) % 2 == 0, 1.0, -1.0),
        np.where((xx - n / 2) ** 2 + (yy - n / 2) ** 2 < (n / 3) ** 2,
                 1.0, -1.0),
        np.where(((xx // 2) + (yy // 2)) % 2 == 0, 1.0, -1.0),
        np.where((yy // 5) % 2 == 0, 1.0, -1.0),
    ]
    return np.stack([np.roll(base[i % len(base)], shift=(i * 3) % n,
                             axis=i % 2) for i in range(k)])


def adjacency(topology, k=K_NODES):
    """Node graph adjacency (k,k), zero diagonal, symmetric."""
    a = np.zeros((k, k))
    if topology == "isolated":
        pass
    elif topology == "ring":
        for i in range(k):
            a[i, (i + 1) % k] = a[(i + 1) % k, i] = 1.0
    elif topology == "line":
        for i in range(k - 1):
            a[i, i + 1] = a[i + 1, i] = 1.0
    elif topology == "star":
        a[0, 1:] = 1.0; a[1:, 0] = 1.0
    elif topology == "mesh":
        a[:] = 1.0; np.fill_diagonal(a, 0.0)
    elif topology == "smalltown_excluded":
        for i in range(k - 1):
            a[i, (i + 1) % (k - 1)] = a[(i + 1) % (k - 1), i] = 1.0
    else:
        raise ValueError(topology)
    return a


def network_run(seed, topology="ring", k=K_NODES, n=N, f=0.11,
                layout="junction", portal_mode="gated", portals=0.10,
                portal_gain=1.5, reward="shared", love=1.0,
                knowing=True, observer=False, inertia=2.0,
                sigma=0.03, smalltown_sigma=None, c_res=0.05,
                routing="neighbor", fail_node=None, fail_step=15,
                pair_latent=0.0, carrier_boost_node=None,
                steps=STEPS):
    """One holographic-network run: k membrane nodes, portal links.

    routing: neighbor (portal partner = graph neighbours' aligned
    mean), global (all other nodes, multi-hop ideal), random
    (one random other node per node per step, dose-matched count).
    fail_node: from fail_step that node loses carriers and links
    (evolves alone, still measured). pair_latent in [0,1]: paired
    nodes (0,1),(2,3),... share that fraction of noise variance
    (classical latent metaphor). carrier_boost_node: that node gets
    double carrier dose, others share the rest (total dose matched
    approximately by construction of the junction sublattice).
    """
    if routing not in ("neighbor", "global", "random"):
        raise ValueError(routing)
    if portal_mode not in ("gated", "open", "none"):
        raise ValueError(portal_mode)
    ss = np.random.SeedSequence(seed).spawn(6)
    r_init, r_weak, r_car, r_noise, r_portal, r_misc = (
        np.random.default_rng(s) for s in ss)
    h = _node_patterns(k, n)
    x = -0.85 * h + 0.10 * r_init.standard_normal((k, n, n))
    weak = r_weak.random((k, n, n)) < 0.20
    beta = np.where(weak, 1.8, 1.8).astype(float)  # weak repair on
    # carriers
    pin = np.zeros((k, n, n), dtype=bool)
    if layout == "junction":
        blk = np.zeros((n, n), dtype=bool); blk[::3, ::3] = True
        pin[:] = blk
        if carrier_boost_node is not None:
            blk2 = np.zeros((n, n), dtype=bool)
            blk2[1::3, 1::3] = True
            pin[carrier_boost_node] |= blk2
    elif layout == "scattered":
        n_car = int(round(f * n * n))
        for m in range(k):
            pin[m].flat[r_car.choice(n * n, size=n_car,
                                     replace=False)] = True
    elif layout == "clustered":
        n_car = int(round(f * n * n))
        side = int(np.ceil(np.sqrt(n_car)))
        blk = np.zeros((n, n), dtype=bool); blk[:side, :side] = True
        extra = int(blk.sum()) - n_car
        if extra > 0:
            blk.flat[np.flatnonzero(blk)[-extra:]] = False
        pin[:] = blk
    elif layout == "none":
        pass
    else:
        raise ValueError(layout)
    portal = r_portal.random((k, n, n)) < portals
    adj = adjacency(topology, k) if k > 1 else np.zeros((1, 1))
    sig = np.full(k, float(sigma))
    if smalltown_sigma is not None and k > 1:
        sig[-1] = float(smalltown_sigma)
    k_pin, G = 3.0, 3.0
    u = np.zeros((k, n, n))
    x_prev = x.copy()
    traj, observed = [], 0

    def cryst(xx):
        return float(np.mean(np.abs(xx - h) < 0.20))

    for t in range(steps):
        if observer:
            observed += 1
        failed = fail_node is not None and t >= fail_step
        pin_t = pin.copy()
        adj_t = adj.copy()
        if failed:
            pin_t[fail_node] = False
            adj_t[fail_node, :] = 0.0; adj_t[:, fail_node] = 0.0
        # noise, optional paired classical latent
        eta = r_noise.standard_normal((k, n, n))
        if pair_latent > 0 and k > 1:
            shared = r_noise.standard_normal((k // 2, n, n))
            for p in range(k // 2):
                eta[2 * p] = (np.sqrt(pair_latent) * shared[p]
                              + np.sqrt(1 - pair_latent) * eta[2 * p])
                eta[2 * p + 1] = (np.sqrt(pair_latent) * shared[p]
                                  + np.sqrt(1 - pair_latent)
                                  * eta[2 * p + 1])
        eta = eta * sig[:, None, None]
        # non-oracle broadcast: carriers emit own state, diffuses locally
        u = cross_mean(u)
        u[pin_t] = x[pin_t]
        bcast = G * f * u if knowing else np.zeros_like(x)
        # portal partner: aligned coordinates x*h are comparable
        aligned = x * h
        if routing == "neighbor":
            deg = adj_t.sum(axis=1)
            partner = np.einsum("ij,jab->iab", adj_t, aligned)
            partner = partner / np.maximum(deg, 1.0)[:, None, None]
            partner[deg == 0] = 0.0
        elif routing == "global":
            total = aligned.sum(axis=0, keepdims=True)
            partner = (total - aligned) / max(k - 1, 1)
            if failed:
                partner[fail_node] = 0.0
        else:  # random routing, one source node each
            src = r_misc.integers(0, k, size=k)
            partner = aligned[src]
            partner[np.arange(k) == src] = 0.0
            if failed:
                partner[fail_node] = 0.0
        if portal_mode == "gated":
            partner = np.maximum(partner, 0.0)
        elif portal_mode == "none":
            partner = np.zeros_like(partner)
        portal_field = np.where(portal, portal_gain * partner * h, 0.0)
        field = (beta * hex_mean(x)
                 + np.where(pin_t, k_pin * h, 0.0)
                 + bcast + portal_field
                 - 4.0 * c_res * h)
        if reward == "shared":
            field = field + love * bcast + 0.5 * love * portal_field
        elif reward == "proxy":
            field = field + love * np.sign(hex_mean(x))
        elif reward != "none":
            raise ValueError(reward)
        x_new = np.tanh(field + inertia * (x - x_prev)) + eta
        x_prev, x = x, x_new
        traj.append(cryst(x))
    event, latency = crystallize_event(traj)
    per_node = np.mean(np.abs(x - h) < 0.20, axis=(1, 2))
    aligned = x * h
    # paired-node aligned correlation (entanglement metaphor telemetry)
    pair_corr = 0.0
    if k > 1:
        cs = []
        for p in range(k // 2):
            a, b = aligned[2 * p].ravel(), aligned[2 * p + 1].ravel()
            cs.append(float(np.corrcoef(a, b)[0, 1]))
        pair_corr = float(np.mean(cs))
    return {"crystallized": traj[-1], "traj": traj, "event": bool(event),
            "latency": latency,
            "censored_latency": float(latency if event else steps + 5),
            "per_node": per_node, "min_node": float(per_node.min()),
            "smalltown": float(per_node[-1]),
            "hub": float(per_node[0]),
            "pair_corr": pair_corr,
            "observed_steps": observed, "x": x,
            "carrier_frac": float(pin.mean())}


NET_KEYS = ("crystallized", "event", "censored_latency", "min_node",
            "smalltown", "hub", "pair_corr", "carrier_frac")


def network_arm(seeds, **kw):
    rs = [network_run(s, **kw) for s in seeds]
    out = {key: float(np.mean([r[key] for r in rs])) for key in NET_KEYS}
    out["cryst_per_seed"] = [r["crystallized"] for r in rs]
    out["per_node"] = [float(v) for v in
                       np.mean([r["per_node"] for r in rs], axis=0)]
    return out
