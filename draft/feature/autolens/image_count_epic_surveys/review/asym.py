import glob, numpy as np, score, lens, warnings
warnings.filterwarnings("ignore")
M = score.menu(); from repdet_fn import repeat_det
L = {"Repeat_ignore": M["Repeat_ignore"], "PairAll (solver 0.1)": M["PairAll"], "PairAll (solver 0.5, workspace now)": M["PairAll_t0.5"], "Repeat+(1-p)": lambda *a: repeat_det(*a)[0],
     "Det mu_lim 0.1": M["Det_mulim0.1"], "Det (default, mu_lim 0.5)": M["Det"], "Det mu_lim 1.0": M["Det_mulim1.0"]}
res = {k: [] for k in L}; cost = []
for f in sorted(glob.glob("rawA/*.npz")):
    z = np.load(f); d, sig, p = z["d"], float(z["sig"]), z["truth"]; ok = ~z["F"]; U = z["U"]; n = (np.abs(U) > .5).sum(1); tu = z["tU"][np.isfinite(z["tU"])]
    cost.append((np.abs(tu).min(), -np.log(score.pdet(np.abs(tu).min(), .99, .5, 4.)), -np.log(score.pdet(np.abs(tu).min(), .99, 1., 4.))))
    base = None
    for k, fn in L.items():
        l = np.where(ok, fn(z["X"], z["U"], d, sig), np.nan); lt = fn(z["GX"][:1], z["GU"][:1], d, sig)[0]
        lw = np.where(np.isfinite(l), l - z["lnq"], -np.inf); w = np.exp(lw - lw.max()); w /= w.sum(); RE = z["P"][:, 4]; m = (w*RE).sum(); s = np.sqrt((w*(RE-m)**2).sum())
        # model |mu| of the image matched to the faint datum (nearest image to datum with the smaller true |mu|)
        j = np.argmin(np.abs(z["tU"][:2])); D = ((z["X"] - d[j])**2).sum(-1); D = np.where(np.isfinite(D), D, 1e9); mu_f = np.abs(np.take_along_axis(np.nan_to_num(U), D.argmin(1)[:, None], 1))[:, 0]
        if base is None: base = (m, s)
        res[k].append((np.nanmax(np.r_[l, lt]) - lt, (m - p[4])/s, (m - base[0])/base[1], s/base[1], (w*mu_f).sum(), 1/(w**2).sum(), w[n > 1].sum() if False else w[(np.abs(U) > .5).sum(1) > (np.abs(z['tU']) > .5).sum()].sum()))
c = np.array(cost); print("truth |mu| of the observed faint image: %.2f-%.2f; cost -ln p at truth, mu_lim 0.5: median %.2f (%.2f-%.2f); mu_lim 1.0: median %.2f" % (c[:,0].min(), c[:,0].max(), np.median(c[:,1]), c[:,1].min(), c[:,1].max(), np.median(c[:,2])))
print(f"{'likelihood':38s} truth rejected | med/max deficit | RE z: mean, rms | shift of RE mean v ignore (sd of ignore): mean, rms | width/ignore | post. mean model |mu| of faint image (truth median {np.median(c[:,0]):.2f}) | med ESS")
for k, v in res.items():
    v = np.array(v); print(f"{k:38s} {(v[:,0] > 13).sum():2d}/{len(v)} | {np.median(v[:,0]):9.2f} {v[:,0].max():9.2f} | {v[:,1].mean():+.2f} {np.sqrt((v[:,1]**2).mean()):.2f} | {v[:,2].mean():+.2f} {np.sqrt((v[:,2]**2).mean()):.2f} | {np.median(v[:,3]):.2f} | {np.median(v[:,4]):.2f} | {np.median(v[:,5]):.0f}")
# unbiased fraction of two-image systems by faint-image magnification (same truth distribution as gen.py, source box +-1.5")
S = lens.Solver(False); r = np.random.default_rng(5); a = []
for _ in range(40):
    N = 32; P = np.zeros((N, 8)); P[:, :2] = r.normal(0, .03, (N, 2)); P[:, 2:4] = r.normal(0, .12, (N, 2)); P[:, 4] = r.uniform(1.2, 1.8, N); P[:, 5:7] = r.uniform(-1.5, 1.5, (N, 2))
    X, U, F = S(P, None)
    for k in range(N):
        u = np.abs(U[k][np.isfinite(U[k])])
        if not F[k] and len(u) == 2: a.append(u.min())
a = np.array(a); print("two-image systems (area-weighted, solver |mu|>0.02):", len(a), " fraction with fainter image |mu| < 0.5: %.2f, < 0.7 (excluded from the report's doubles): %.2f, < 0.1: %.2f" % ((a < .5).mean(), (a < .7).mean(), (a < .1).mean()))
