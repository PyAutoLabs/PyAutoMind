"""Blind optimiser (differential evolution, prior box start) run on each image-plane likelihood itself.
python blind.py data1,data2,... first last"""
import sys, time, os, csv, warnings, numpy as np, lens, smc, score
warnings.filterwarnings("ignore")
M = score.menu(); b = dict(pmax=0.99, mulim=0.5, k=4.0); c = score.cut
L = {k: M[k] for k in ("PairAll", "Repeat_magfilter", "Repeat_ignore")}
L["Det_strict"] = lambda X, U, d, s: score.detect(X, U, d, s, lam=0., eps=0., **b)
L["Det"] = M["Det"]
L["Det_lam_flat"] = lambda X, U, d, s: score.detect(X, U, d, s, lam=1e-3, eps=0., **b)
L["Det_lam_tail"] = lambda X, U, d, s: score.detect(X, U, d, s, lam=1e-3, eps=0., tail=0.1, **b)
L["Det_kappa"] = M["Det_kappa"]; L["Det_kappa_broad"] = M["Det_kappa_broad"]; del L["Det_lam_flat"]
NP, NG = 64, 150; names = sys.argv[1].split(","); two = names[0].startswith("2gal"); S = lens.Solver(two); nd = 8 if two else 7
out = f"blind_{os.getpid()}.csv"; OF = open(out, "w"); H = csv.writer(OF); H.writerow("data seed like lnL_best lnL_truth n_best n_true RE_err max_img_dist gens_to_truth evals sec init_finite init_distinct".split())
for seed in range(int(sys.argv[2]), int(sys.argv[3])):
    for nm in names:
        z = np.load(f"raw/{nm}_{seed}.npz"); d, sig, p = z["d"], float(z["sig"]), z["truth"]; sat = z["sat"] if two else None; TX, TU = z["GX"][:1], z["GU"][:1]
        for k, f in L.items():
            t0 = time.time(); r = np.random.default_rng([seed, 77]); P = smc.prior_draw(r, NP, two); X, U, F = S(P, sat); y = f(X, U, d, sig); y = np.where(F | np.isnan(y), -np.inf, y); Lt = f(TX, TU, d, sig)[0]
            fin0 = np.isfinite(y).mean(); dis = len(np.unique(np.round(y, 3))); hit = -1
            for g in range(NG):
                a, e = r.integers(0, NP, (2, NP)); best = P[y.argsort()[::-1][r.integers(0, 6, NP)]]; Fw = r.uniform(.3, .9, NP)[:, None]
                V = P + Fw * (best - P) + Fw * (P[a] - P[e]); V[:, :nd] += 1e-5 * r.normal(size=(NP, nd)); cr = r.random((NP, 8)) < .9; V = np.where(cr, V, P); V = np.clip(V, smc.LO + 1e-6, smc.HI - 1e-6)
                if not two: V[:, 7] = 0
                X, U, F = S(V, sat); q = f(X, U, d, sig); q = np.where(F | np.isnan(q) | ~np.isfinite(smc.lnprior(V, two)), -np.inf, q); u = q >= y; P[u], y[u] = V[u], q[u]
                if hit < 0 and y.max() >= Lt - 1: hit = g + 1
            i = y.argmax(); X, U, F = S(P[i:i+1], sat); m = np.abs(U[0]) > .5; mt = np.abs(TU[0]) > .5
            D = np.hypot(*(X[0][m][:, None] - TX[0][np.isfinite(TU[0])][None]).transpose(2, 0, 1)) if m.any() else np.array([[np.nan]])
            H.writerow([nm, seed, k, y[i], Lt, m.sum(), mt.sum(), P[i, 4] - p[4], D.min(1).max(), hit, NP * (NG + 1), round(time.time() - t0, 1), fin0, dis]); OF.flush()
