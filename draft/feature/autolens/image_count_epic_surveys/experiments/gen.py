"""Draw truths and data sets for one lens type, sample the source-plane posterior (full data and every leave-one-out
subset), solve the image plane for every particle, and save everything.  python gen.py TYPE first last"""
import sys, time, numpy as np, lens, smc
T = sys.argv[1]; i0, i1 = int(sys.argv[2]), int(sys.argv[3]); SIG = 0.005; two = T in ("TQ", "TD")
S = lens.Solver(two); TID = dict(Q=1, QF=2, D=3, TQ=4, TD=5, CI=6, CO=7)[T]
def truth_ok(x, u, P, sat):
    a = np.abs(u[np.isfinite(u)]); n = len(a); x = x[np.isfinite(u)]
    if (np.hypot(*x.T) > 2.6).any(): return False
    sep = np.hypot(*(x[:, None] - x[None]).T) + 9 * np.eye(n) if n > 1 else np.array([[9]])
    if T == "Q": return n == 4 and a.min() > 1.0 and a.max() < 40 and sep.min() > .3
    if T == "QF": return n == 4 and .25 < a.min() < 1.0 and np.sort(a)[1] > 1.2 and sep.min() > .3
    if T == "D": return n == 2 and a.min() > .7
    if T == "TQ": return n == 5 and .1 < a.min() < .5 and np.sort(a)[1] > .8 and sep.min() > .15
    if T == "TD": return n == 3 and .1 < a.min() < .5 and np.sort(a)[1] > .8 and sep.min() > .15
    if T == "CI": return n == 4 and a.min() > .7 and .08 < sep.min() < .25
    if T == "CO": return n == 2 and a.min() > .7
def draw_truth(seed):
    r = np.random.default_rng([TID, seed]); 
    while True:
        N = 32; P = np.zeros((N, 8)); P[:, :2] = r.normal(0, .03, (N, 2)); P[:, 2:4] = r.normal(0, .12, (N, 2)); P[:, 4] = r.uniform(1.2, 1.8, N)
        R = {"D": .7, "TD": .8, "CO": .35}.get(T, .3); P[:, 5:7] = r.uniform(-R, R, (N, 2))
        ph, rr = r.uniform(0, 2 * np.pi), r.uniform(.6, 1.4); sat = np.array([rr * np.sin(ph), rr * np.cos(ph)]) if two else None
        if two: P[:, 7] = r.uniform(.2, .6, N)
        X, U, F = S(P, sat)
        for k in range(N):
            if F[k] or not truth_ok(X[k], U[k], P[k], sat): continue
            if T == "CO":      # just outside a caustic: a 0.02" source shift must reach a four-image region
                Q = np.repeat(P[k:k+1], 16, 0); th = np.arange(16) / 16 * 2 * np.pi; Q[:, 5] += .02 * np.sin(th); Q[:, 6] += .02 * np.cos(th)
                n = np.isfinite(S(Q)[1]).sum(1)
                if n.max() < 4: continue
            return P[k], X[k], U[k], sat, r
for seed in range(i0, i1):
    t0 = time.time(); p, X, U, sat, r = draw_truth(seed); ok = np.isfinite(U); x, u = X[ok], U[ok]; a = np.abs(u); obs = x + r.normal(0, SIG, x.shape)
    ds = {}
    if T == "Q":
        rad = np.hypot(*(x - p[:2]).T); big = np.where(a > 2)[0]; j = big[rad[big].argmin()] if len(big) else a.argmax()
        ds["quad_clean"] = obs; ds["quad_bright_missing"] = np.delete(obs, j, 0)
    if T == "QF": ds["quad_faint_missing"] = obs[a > a.min()]
    if T == "D": ds["double_clean"] = obs
    if T in "Q D".split():
        while True:
            z = r.uniform(-2.2, 2.2, 2)
            if .3 < np.hypot(*z) < 2.2 and np.hypot(*(obs - z).T).min() > .3: break
        ds[{"Q": "quad_spurious", "D": "double_spurious"}[T]] = np.vstack([obs, z])
    if two:
        nm = "2gal_quad" if T == "TQ" else "2gal_double"; ds[nm + "_faint_unseen"] = obs[a > a.min()]; ds[nm + "_faint_seen"] = obs
    if T == "CI": ds["caustic_inside_quad"] = obs
    if T == "CO": ds["caustic_outside_double"] = obs
    # generic wrong models: prior draws and truth + jitter at three scales
    R = smc.prior_draw(r, 1500, two); J = np.repeat(p[None], 1500, 0); s = np.repeat([.003, .01, .05], 500)[:, None]
    J = J + r.normal(size=J.shape) * s * np.array([1, 1, 2, 2, 1, 1, 1, 2 if two else 0]); J[:, 7] = np.maximum(J[:, 7], .01) if two else 0
    G = np.vstack([p[None], R, J]); GX, GU, GF = S(G, sat)
    for name, d in ds.items():
        n = len(d); subs = [np.arange(n)] + ([np.delete(np.arange(n), i) for i in range(n)] if n > 1 else []); Ns = [2400] + [2400 // n] * (len(subs) - 1)
        Pp, lnZ, info = [], [], []
        for k, sb in enumerate(subs):
            q, z, inf = smc.smc(r, d[sb], SIG, sat, max(Ns[k], 800)); q = q[r.permutation(len(q))[:Ns[k]]]; Pp.append(q); lnZ.append(z); info.append((inf["temps"], inf["last_acc"]))
        P = np.vstack(Pp); al = np.array(Ns) / sum(Ns)
        from scipy.special import logsumexp
        chi = np.stack([np.nan_to_num(lens.chi2_source(P, d[sb], SIG, sat), nan=1e30) for sb in subs])
        lnq = logsumexp(np.log(al)[:, None] - .32 * chi - np.array(lnZ)[:, None], axis=0)
        IX, IU, IF = S(P, sat)
        Pf = P[:2400]; sy, sx, c2, mt = lens.solved(Pf, d, SIG, sat); Ps = np.vstack([Pf, p[None]]); ty, tx, tc2, tmt = lens.solved(p[None], d, SIG, sat)
        Ps[:, 5] = np.r_[sy, ty]; Ps[:, 6] = np.r_[sx, tx]; good = np.isfinite(Ps).all(1); Ps[~good] = p; VX, VU, VF = S(Ps, sat); VF |= ~good
        np.savez(f"raw/{name}_{seed}.npz", type=T, truth=p, tX=X, tU=U, sat=np.zeros(0) if sat is None else sat, d=d, sig=SIG, G=G, GX=GX, GU=GU, GF=GF, P=P, X=IX, U=IU, F=IF, lnq=lnq,
                 lnZ=np.array(lnZ), info=np.array(info), Ps=Ps, VX=VX, VU=VU, VF=VF, vchi=np.r_[c2, tc2], vmarg=np.r_[mt, tmt], chi_full=chi[0])
        print(name, seed, "n", n, "mu", np.round(a, 2), "temps/acc", info[0], "lnZ", np.round(lnZ, 1), "flag", IF.mean().round(4), "t %.0f" % (time.time() - t0), flush=True)
