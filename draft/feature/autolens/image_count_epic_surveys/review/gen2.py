"""Reviewer's extra scenario: ordinary asymmetric doubles whose fainter image (0.1<|mu|<0.5) IS observed.
Same machinery as gen.py (lens.Solver, smc.smc), nothing else changed."""
import sys, time, numpy as np, lens, smc
from scipy.special import logsumexp
i0, i1 = int(sys.argv[1]), int(sys.argv[2]); SIG = 0.005
S = lens.Solver(False)
def draw(seed, stats):
    r = np.random.default_rng([99, seed])
    while True:
        N = 32; P = np.zeros((N, 8)); P[:, :2] = r.normal(0, .03, (N, 2)); P[:, 2:4] = r.normal(0, .12, (N, 2)); P[:, 4] = r.uniform(1.2, 1.8, N)
        P[:, 5:7] = r.uniform(-1.5, 1.5, (N, 2))       # wide box: unbiased sample of all two-image sources
        X, U, F = S(P, None)
        for k in range(N):
            if F[k]: continue
            a = np.abs(U[k][np.isfinite(U[k])]); 
            if len(a) != 2: continue
            stats.append(a.min())
            if .1 < a.min() < .5: return P[k], X[k], U[k], r
stats = []
for seed in range(i0, i1):
    t0 = time.time(); p, X, U, r = draw(seed, stats); ok = np.isfinite(U); x, u = X[ok], U[ok]; a = np.abs(u); d = x + r.normal(0, SIG, x.shape); sat = None
    n = len(d); subs = [np.arange(n)] + [np.delete(np.arange(n), i) for i in range(n)]; Ns = [2400] + [2400 // n] * n
    R = smc.prior_draw(r, 1500, False); J = np.repeat(p[None], 1500, 0); s = np.repeat([.003, .01, .05], 500)[:, None]
    J = J + r.normal(size=J.shape) * s * np.array([1, 1, 2, 2, 1, 1, 1, 0]); J[:, 7] = 0
    G = np.vstack([p[None], R, J]); GX, GU, GF = S(G, sat)
    Pp, lnZ = [], []
    for k, sb in enumerate(subs):
        q, z, inf = smc.smc(r, d[sb], SIG, sat, max(Ns[k], 800)); q = q[r.permutation(len(q))[:Ns[k]]]; Pp.append(q); lnZ.append(z)
    P = np.vstack(Pp); al = np.array(Ns) / sum(Ns)
    chi = np.stack([np.nan_to_num(lens.chi2_source(P, d[sb], SIG, sat), nan=1e30) for sb in subs])
    lnq = logsumexp(np.log(al)[:, None] - .32 * chi - np.array(lnZ)[:, None], axis=0)
    IX, IU, IF = S(P, sat)
    Pf = P[:2400]; sy, sx, c2, mt = lens.solved(Pf, d, SIG, sat); Ps = np.vstack([Pf, p[None]]); ty, tx, tc2, tmt = lens.solved(p[None], d, SIG, sat)
    Ps[:, 5] = np.r_[sy, ty]; Ps[:, 6] = np.r_[sx, tx]; good = np.isfinite(Ps).all(1); Ps[~good] = p; VX, VU, VF = S(Ps, sat); VF |= ~good
    np.savez(f"raw/double_asym_{seed}.npz", type="DA", truth=p, tX=X, tU=U, sat=np.zeros(0), d=d, sig=SIG, G=G, GX=GX, GU=GU, GF=GF, P=P, X=IX, U=IU, F=IF, lnq=lnq,
             lnZ=np.array(lnZ), Ps=Ps, VX=VX, VU=VU, VF=VF, vchi=np.r_[c2, tc2], vmarg=np.r_[mt, tmt], chi_full=chi[0])
    print("double_asym", seed, "mu", np.round(u, 2), "t %.0f" % (time.time() - t0), flush=True)
st = np.array(stats); print("unbiased two-image sources drawn:", len(st), "frac |mu|min<0.5: %.2f" % (st < .5).mean(), "<0.7: %.2f" % (st < .7).mean(), "<0.1: %.2f" % (st < .1).mean())
