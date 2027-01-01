"""The report's step 5, which it says was not run: PairRepeat with unmatched images charged -ln(1-p_j) instead of (d/sigma)^2.
Scored on the report's own particles, same summary as analyse.py."""
import sys, glob, numpy as np, score, collections, warnings
warnings.filterwarnings("ignore")
def repeat_det(X, U, d, sig, thr=0.02, pmax=.99, mulim=.5, k=4.):
    X, U = score.cut(X, U, thr); D = np.sqrt(score.D2(X, d)); D = np.where(np.isfinite(D), D, score.NOIMG); fin = np.isfinite(U)
    chi = (D.min(2)**2).sum(1)/sig**2; near = D.argmin(2); matched = np.zeros_like(fin); np.put_along_axis(matched, near, True, axis=1)
    un = fin & ~matched; p = np.where(fin, score.pdet(U, pmax, mulim, k), 0.)
    shared = np.array([len(set(r)) < len(r) for r in near]) & (fin.sum(1) >= len(d))      # two data share one nearest image although the model has enough images
    return -.5*chi + score.norm(d, sig) + np.where(un, np.log1p(-p), 0).sum(1), shared
M = score.menu(); TC = {"quad_faint_missing": .2}
L = {"Repeat+(1-p) thr0.02": lambda *a: repeat_det(*a, thr=.02), "Repeat+(1-p) thr0.1": lambda *a: repeat_det(*a, thr=.1), "Repeat+(1-p) thr0.5": lambda *a: repeat_det(*a, thr=.5),
     "Det": lambda *a: (M["Det"](*a), None), "PairAll": lambda *a: (M["PairAll"](*a), None), "Repeat_ignore": lambda *a: (M["Repeat_ignore"](*a), None)}
out = collections.defaultdict(list)
for f in sorted(glob.glob(sys.argv[1] + "/*.npz")):
    z = np.load(f); name, seed = f.split("/")[-1][:-4].rsplit("_", 1); tc = TC.get(name, .5); d, sig, p = z["d"], float(z["sig"]), z["truth"]
    nt = (np.abs(z["tU"]) > tc).sum(); ok = ~z["F"]; n = (np.abs(z["U"]) > tc).sum(1)
    for k, fn in L.items():
        l, sh = fn(z["X"], z["U"], d, sig); l = np.where(ok, l, np.nan); lt, sht = fn(z["GX"][:1], z["GU"][:1], d, sig); lt = lt[0]
        lw = np.where(np.isfinite(l), l - z["lnq"], -np.inf); w = np.exp(lw - lw.max()); w /= w.sum(); RE = z["P"][:, 4]; m = (w*RE).sum(); s = np.sqrt((w*(RE-m)**2).sum())
        best = np.nanmax(np.r_[l, lt]); out[name, k].append((best - lt, w[n > nt].sum(), w[n < nt].sum(), (m - p[4])/s, 1/(w**2).sum(), (w*sh).sum() if sh is not None else np.nan, bool(sht[0]) if sht is not None else np.nan,
                                                            np.nanmax(l[n != nt]) - np.nanmax(np.r_[l[n == nt], lt]) if (n != nt).any() else np.nan))
names = sorted({k[0] for k in out})
for nm in names:
    print(nm)
    for k in L:
        v = np.array(out[nm, k], float); print(f"   {k:22s} truth rejected {(v[:,0] > 13).sum():2d}/{len(v)}  max deficit {v[:,0].max():9.2f}  P(more) {v[:,1].mean():.2f} P(fewer) {v[:,2].mean():.2f}  RE rms z {np.sqrt(np.mean(v[:,3]**2)):5.2f}  med ESS {np.median(v[:,4]):6.0f}  best wrong-count minus best right: max {np.nanmax(v[:,7]):8.2f}" + (f"  posterior mass where two data share an image {np.nanmean(v[:,5]):.3f}; at truth {int(np.nansum(v[:,6]))}/{len(v)}" if k.startswith("Repeat+") else ""))
