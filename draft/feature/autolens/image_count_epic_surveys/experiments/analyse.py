"""Re-weight the source-plane posterior samples with every image-plane likelihood -> per data set rows (CSV)."""
import sys, glob, numpy as np, score, csv, warnings
from scipy.special import logsumexp
from multiprocessing import Pool
warnings.filterwarnings("ignore")
M = score.menu(); TC = {"quad_faint_missing": 0.2}          # |mu| above which an image is counted
def wstat(lw, v):
    w = np.exp(lw - lw.max()); w /= w.sum(); m = (w * v).sum(); return m, np.sqrt((w * (v - m) ** 2).sum())
def hw(lw, v):                                # half width of the central 68% interval: insensitive to rare far modes
    w = np.exp(lw - lw.max()); o = v.argsort(); c = np.cumsum(w[o]) / w.sum(); return .5 * (v[o][np.searchsorted(c, .84)] - v[o][np.searchsorted(c, .16)])
def rows(f):
    z = np.load(f); name, seed = f.split("/")[-1][:-4].rsplit("_", 1); tc = TC.get(name, .5); d, sig, p = z["d"], float(z["sig"]), z["truth"]; out = []
    nt = (np.abs(z["tU"]) > tc).sum(); ok = ~z["F"]; okG = ~z["GF"]
    cnt = lambda U: (np.abs(U) > tc).sum(1)
    nP, nG, nV = cnt(z["U"]), cnt(z["GU"]), cnt(z["VU"]); lnpr = z["lnq"]
    def summarise(L, Lt, lnq, n, P, tag, LG=None):
        lw = L - lnq; g = np.isfinite(lw); lw = np.where(g, lw, -np.inf); w = np.exp(lw - lw.max()); W = w / w.sum(); ess = 1 / (W**2).sum()
        b = lambda m: np.nanmax(L[m]) if np.isfinite(L[m]).any() else np.nan
        R = dict(data=name, seed=seed, like=tag, n_data=len(d), n_true=nt, ess=ess, lnZ=lw.max() + np.log(w.mean()), lnL_truth=Lt, best_right=np.nanmax([b(n == nt), Lt]), best_more=b(n > nt), best_fewer=b(n < nt),
                 P_right=W[n == nt].sum(), P_more=W[n > nt].sum(), P_fewer=W[n < nt].sum())
        for nm, c in (("RE", 4), ("Rsat", 7)):
            m, s = wstat(lw, P[:, c]); R[nm + "_z"] = (m - p[c]) / s if s > 0 else np.nan; R[nm + "_err"] = m - p[c]; R[nm + "_sd"] = s; R[nm + "_hw"] = hw(lw, P[:, c])
        if LG is not None:       # generic wrong models: prior draws 1..1500, jittered truths 1501..3000
            for a, b_, t in ((1, 1501, "prior"), (1501, 3001, "near")):
                l, o, nn = LG[a:b_], okG[a:b_], nG[a:b_]; w_ = o & (nn != nt); 
                R[f"{t}_nwrong"] = w_.sum(); R[f"{t}_beat"] = (l[w_] > Lt).sum(); R[f"{t}_best_wrong_minus_truth"] = (l[w_].max() - Lt) if w_.any() else np.nan
                # pairwise ranking: a model with the right number of images v one with the wrong number, matched on parameter distance is not needed; report AUC
                r_ = l[o & (nn == nt)]; q_ = l[w_]
                R[f"{t}_auc"] = (np.searchsorted(np.sort(q_), r_, "left").sum() + np.searchsorted(np.sort(q_), r_, "right").sum()) / 2 / max(len(r_) * len(q_), 1)
        out.append(R)
    for k, fn in M.items():
        L = np.where(ok, fn(z["X"], z["U"], d, sig), np.nan); LG = fn(z["GX"], z["GU"], d, sig)
        summarise(L, LG[0], z["lnq"], nP, z["P"], k, LG)
    nd = score.norm(d, sig); L = -.5 * z["chi_full"] + nd; import lens; sat = z["sat"] if len(z["sat"]) else None
    LG = -.5 * np.nan_to_num(lens.chi2_source(z["G"], d, sig, sat), nan=1e30) + nd; summarise(np.where(ok, L, np.nan), LG[0], z["lnq"], nP, z["P"], "Source_tensor", LG)
    lq = -.32 * z["vchi"] + z["vmarg"]; okV = ~z["VF"]; o = okV.copy(); o[-1] = False
    L = -.5 * z["vchi"] + z["vmarg"] + nd; summarise(np.where(o, L, np.nan)[:-1], L[-1], lq[:-1], nV[:-1], z["Ps"][:-1], "SourceSolved")
    for k in ("PairAll", "Repeat_magfilter", "Repeat_penalize", "Repeat_ignore", "Pair_hungarian", "Det", "Det_pmax0.9", "Det_pmax0.999", "Det_lam0.001", "Det_kappa", "Det_kappa_broad"):
        L = M[k](z["VX"], z["VU"], d, sig); summarise(np.where(o, L, np.nan)[:-1], L[-1], lq[:-1], nV[:-1], z["Ps"][:-1], k + "|solved")
    return out
if __name__ == "__main__":
    fs = sorted(glob.glob("raw/*.npz"))
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 1) as p: R = sum(p.map(rows, fs), [])
    K = list(R[0]); 
    with open("results.csv", "w") as h: w = csv.DictWriter(h, K, extrasaction="ignore", restval=""); w.writeheader(); w.writerows(R)
    print(len(fs), "data sets", len(R), "rows")
