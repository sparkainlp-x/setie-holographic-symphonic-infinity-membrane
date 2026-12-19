# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""SETIE entanglement metaphor: classical toy ONLY.

Paired membranes share a pre-shared latent angle theta (one latent
projected holographically onto two membranes). Outcomes dichotomic:
A = sign(cos(theta-a)), B = -sign(cos(theta-b)). This is a local
hidden-variable model: it does NOT explain real quantum entanglement,
saturates (does not violate) the CHSH classical bound |S| <= 2, and
its correlation is triangular in setting difference, not the quantum
singlet cosine. Apparent violations below come only from disclosed
loopholes (postselection / setting-dependent latent). No signaling:
remote setting never changes local marginals. Distance invariance
comes from pre-sharing, not faster-than-light influence.
"""
import numpy as np

M = 8000  # pairs per seed ensemble


def _sign(x):
    s = np.sign(x)
    s[s == 0] = 1.0
    return s


def _outcomes(rng, a, b, mode="shared", noise=0.0, m=M):
    theta = rng.uniform(0, 2 * np.pi, m)
    theta_b = (rng.uniform(0, 2 * np.pi, m) if mode == "independent"
               else theta)
    A = _sign(np.cos(theta - a))
    B = -_sign(np.cos(theta_b - b))
    if noise > 0:
        B = np.where(rng.random(m) < noise, -B, B)
    return A, B, theta


def _corr(A, B):
    return float(np.mean(A * B))


def _chsh(rng, postselect=0.0, setting_dependent=False):
    a, ap, b, bp = 0.0, np.pi / 2, np.pi / 4, 3 * np.pi / 4
    vals, keeps = [], []
    for x, y in [(a, b), (a, bp), (ap, b), (ap, bp)]:
        if setting_dependent:
            # loophole: latent distribution depends on settings;
            # theta concentrated so outcomes anti-align with desired sign
            theta = rng.uniform(0, 2 * np.pi, M)
            A = _sign(np.cos(theta - x))
            want = -1.0 if (x, y) != (a, bp) else 1.0
            B = want * A  # latent secretly encodes settings: fake
            vals.append(_corr(A, B)); keeps.append(1.0)
            continue
        A, B, theta = _outcomes(rng, x, y)
        if postselect > 0:
            keep = ((np.abs(np.cos(theta - x)) > postselect)
                    & (np.abs(np.cos(theta - y)) > postselect))
            vals.append(_corr(A[keep], B[keep]))
            keeps.append(float(np.mean(keep)))
        else:
            vals.append(_corr(A, B)); keeps.append(1.0)
    S = vals[0] - vals[1] + vals[2] + vals[3]
    return float(S), float(np.mean(keeps)), [float(v) for v in vals]


def entanglement_seed(seed):
    rng = np.random.default_rng(seed)
    out = {}
    A, B, _ = _outcomes(rng, 0.5, 0.5)
    out["corr_same"] = _corr(A, B)
    A, B, _ = _outcomes(rng, 0.5, 0.5, mode="independent")
    out["corr_independent"] = _corr(A, B)
    A, B, _ = _outcomes(rng, 0.0, np.pi / 4)
    out["corr_45"] = _corr(A, B)
    A, B, _ = _outcomes(rng, 0.0, np.pi / 2)
    out["corr_90"] = _corr(A, B)
    A, B, _ = _outcomes(rng, 0.0, np.pi)
    out["corr_180"] = _corr(A, B)
    # no-signaling: A marginal as remote setting b varies (same theta
    # ensemble reused counterfactually for precision; A never reads b)
    theta = rng.uniform(0, 2 * np.pi, M)
    A = _sign(np.cos(theta - 0.3))
    margs = []
    for b in (0.0, 1.0, 2.0, 3.0):
        B = -_sign(np.cos(theta - b))
        margs.append(float(np.mean(A > 0)))
        out[f"marginal_b{b}"] = float(np.mean(B > 0))
    out["marginal_shift"] = float(max(margs) - min(margs))
    out["marginal_a"] = float(np.mean(A > 0))
    # distance: pre-shared latent, distance is a label only
    A, B, _ = _outcomes(rng, 0.5, 0.5)
    out["corr_d0"] = _corr(A, B)
    A, B, _ = _outcomes(rng, 0.5, 0.5)
    out["corr_d100"] = _corr(A, B)
    # wave-only connection: correlation only after propagation delay
    A, B, _ = _outcomes(rng, 0.5, 0.5, mode="independent")
    out["corr_wave_before"] = _corr(A, B)
    A, B, _ = _outcomes(rng, 0.5, 0.5)
    out["corr_wave_after"] = _corr(A, B)
    # CHSH honest + loophole fakes
    S, _, vals = _chsh(rng)
    out["chsh"] = S; out["chsh_terms"] = vals
    S, keep, _ = _chsh(rng, postselect=0.7)
    out["chsh_postselected"] = S; out["postselect_keep"] = keep
    S, _, _ = _chsh(rng, setting_dependent=True)
    out["chsh_setting_dependent"] = S
    # decoherence noise + repair (re-sync carriers: noise removed)
    A, B, _ = _outcomes(rng, 0.5, 0.5, noise=0.25)
    out["corr_noise"] = _corr(A, B)
    A, B, _ = _outcomes(rng, 0.5, 0.5, noise=0.02)
    out["corr_repaired"] = _corr(A, B)
    # holographic projection: latent pattern, carriers project it
    latent = rng.choice([-1.0, 1.0], size=M)
    latent_before = latent.copy()
    for f, key in [(0.22, "fidelity_f22"), (0.0, "fidelity_f0"),
                   (1.0, "fidelity_f100")]:
        carrier = rng.random(M) < f
        proj = np.where(carrier, latent,
                        rng.choice([-1.0, 1.0], size=M))
        out[key] = float(np.mean(proj == latent))
    out["latent_unchanged"] = bool(np.array_equal(latent, latent_before))
    # swapping: A-B share theta1, B-C share theta2 (independent)
    th1 = rng.uniform(0, 2 * np.pi, M)
    th2 = rng.uniform(0, 2 * np.pi, M)
    s = 0.4
    A = _sign(np.cos(th1 - s))
    C = -_sign(np.cos(th2 - s))
    out["corr_swap_no_comm"] = _corr(A, C)
    B1 = -_sign(np.cos(th1 - s)); B2 = _sign(np.cos(th2 - s))
    out["corr_swap_comm"] = _corr(A, C * (B1 * B2))
    return out


def entanglement_arm(seeds):
    rows = [entanglement_seed(int(s)) for s in seeds]
    keys = [k for k in rows[0] if k != "chsh_terms"]
    agg = {}
    for k in keys:
        vals = [float(r[k]) for r in rows]
        agg[k] = float(np.mean(vals))
    agg["chsh_terms"] = [float(np.mean([r["chsh_terms"][i]
                                        for r in rows]))
                         for i in range(4)]
    agg["n_seeds"] = len(rows)
    # CHSH guard: exact classical ceiling is 2.000. Empirical
    # |S| slightly above 2 is finite-sample Monte Carlo noise,
    # reported with SEs, never a bound violation.
    svals = np.array([r["chsh"] for r in rows], dtype=float)
    agg["chsh_exact"] = 2.0
    agg["chsh_se_mc"] = float(svals.std(ddof=1) / np.sqrt(len(svals))) if len(svals) > 1 else 0.0
    terms = np.array(agg["chsh_terms"], dtype=float)
    agg["chsh_se_analytic_per_seed"] = float(np.sqrt(np.sum((1.0 - terms ** 2) / M)))
    agg["chsh_excess_over_exact"] = float(abs(agg["chsh"]) - 2.0)
    agg["chsh_excess_is_mc_noise"] = bool(
        abs(agg["chsh"]) - 2.0 <= 3.0 * agg["chsh_se_mc"] + 1e-12)
    return agg
