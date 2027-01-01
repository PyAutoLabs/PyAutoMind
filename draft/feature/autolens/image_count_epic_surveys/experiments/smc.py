import numpy as np, lens
# prior: cy,cx ~ N(0,0.05); e1,e2 ~ N(0,0.2); RE ~ U(0.5,3); source ~ U(-1.5,1.5)^2; Rsat ~ U(0.01,1.2)
LO = np.array([-1, -1, -.7, -.7, .5, -1.5, -1.5, .01]); HI = np.array([1, 1, .7, .7, 3., 1.5, 1.5, 1.2])
SD = np.array([.05, .05, .2, .2])
def prior_draw(r, N, two):
    P = np.zeros((N, 8)); P[:, :2] = r.normal(0, .05, (N, 2)); P[:, 2:4] = np.clip(r.normal(0, .2, (N, 2)), -.69, .69)
    P[:, 4:] = r.uniform(LO[4:], HI[4:], (N, 4)); 
    if not two: P[:, 7] = 0
    return P
def lnprior(P, two):
    ok = ((P[:, :7] > LO[:7]) & (P[:, :7] < HI[:7])).all(1) & (np.hypot(P[:, 2], P[:, 3]) < .8)
    if two: ok &= (P[:, 7] > LO[7]) & (P[:, 7] < HI[7])
    return np.where(ok, -.5 * ((P[:, :4] / SD) ** 2).sum(1), -np.inf)
def smc(r, d, sig, sat, N, temper=0.64, max_mc=60):
    """Tempered SMC on exp(-temper/2 chi2_source) x prior. Returns particles, ln Z (of the unnormalised tempered likelihood)."""
    two = sat is not None; dims = np.arange(8 if two else 7); nd = len(dims)
    chi = lambda P: np.nan_to_num(lens.chi2_source(P, d, sig, sat), nan=1e30, posinf=1e30)
    P = prior_draw(r, N, two); lp = lnprior(P, two); c = chi(P); b = 0.; lnZ = 0.; steps = 0
    while b < temper:
        lo, hi = b, temper
        def ess(bb): w = np.exp(-.5 * (bb - b) * (c - c.min())); return w.sum() ** 2 / (w**2).sum()
        if ess(temper) < .5 * N:
            lo = 0.; hi = temper - b
            for _ in range(60):
                m = .5 * (lo + hi) if lo > 0 else hi * 1e-1 if ess(b + hi) < .5 * N else .5 * (lo + hi)
                if ess(b + m) < .5 * N: hi = m
                else: lo = m
                if lo > 0 and hi / lo < 1.02: break
            bn = b + max(lo, 1e-14)
        else: bn = temper
        l = -.5 * (bn - b) * c; m = l.max(); w = np.exp(l - m); lnZ += m + np.log(w.mean()); w /= w.sum(); b = bn
        k = np.searchsorted(np.cumsum(w), (r.random() + np.arange(N)) / N).clip(0, N - 1); P, lp, c = P[k], lp[k], c[k]
        acc = np.zeros(N); steps += 1
        for it in range(max_mc):
            a, e = r.integers(0, N, (2, N)); g = 2.38 / np.sqrt(2 * nd) * r.choice([1, .4, .1, .02], N, p=[.4, .3, .2, .1])
            Q = P.copy(); Q[:, dims] += g[:, None] * (P[a] - P[e])[:, dims] * (1 + .1 * r.normal(size=(N, nd)))
            lq = lnprior(Q, two); cq = np.full(N, 1e30); o = np.isfinite(lq); cq[o] = chi(Q[o])
            u = np.log(r.random(N)) < lq - lp - .5 * b * (cq - c); P[u], lp[u], c[u] = Q[u], lq[u], cq[u]; acc += u
            if it >= 12 and acc.mean() > 6: break
    return P, lnZ, dict(temps=steps, last_acc=acc.mean())
