"""Does a likelihood with a spurious-point term keep posterior mass in models that fit none of the data?  E_prior[L] over the 1500
prior draws (all far from the data) estimates the evidence of that plateau; compare with ln Z of the fitted modes."""
import csv, numpy as np, glob, score, collections
from scipy.special import logsumexp
Z = {(r["data"], int(r["seed"]), r["like"]): float(r["lnZ"]) for r in csv.DictReader(open("results.csv"))}; M = score.menu(); o = collections.defaultdict(list)
for f in sorted(glob.glob("raw/*.npz")):
    z = np.load(f); n, s = f.split("/")[-1][:-4].rsplit("_", 1)
    for k in ("Det_kappa", "Det_lam0.001", "Det_lam0.01", "Det_pmax0.9_lam0.01", "Det_kappa_broad", "Det_broad", "Det_tail"):
        L = M[k](z["GX"][1:1501], z["GU"][1:1501], z["d"], .005); L = np.where(z["GF"][1:1501], -np.inf, L); o[n, k].append(logsumexp(L) - np.log(1500) - Z[n, int(s), k])
w = csv.writer(open("plateau.csv", "w")); w.writerow("data like median_ln_odds_plateau_vs_fit max n_above_-3".split())
for (n, k), v in o.items(): w.writerow([n, k, round(np.median(v), 1), round(max(v), 1), sum(x > -3 for x in v)])
