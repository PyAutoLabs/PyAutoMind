"""As blind.py, but the likelihood is annealed: the position noise falls geometrically from 0.2" to its true 0.005" over the
first 100 of 150 generations; stored members are re-scored at each sigma (no new lens solves). python anneal.py data,... first last out.csv"""
import sys, csv, warnings, numpy as np, lens, smc, score
warnings.filterwarnings("ignore"); M = score.menu(); NP, NG = 64, 150; names = sys.argv[1].split(","); S = lens.Solver(False); nd = 7
OF = open(sys.argv[4], "w"); H = csv.writer(OF); H.writerow("data seed like lnL_best lnL_truth n_best n_true RE_err".split())
cl = lambda y, F: np.where(F | np.isnan(y), -np.inf, y)
for seed in range(int(sys.argv[2]), int(sys.argv[3])):
    for nm in names:
        z = np.load(f"raw/{nm}_{seed}.npz"); d, p = z["d"], z["truth"]
        for k in ("Det_kappa", "Det_kappa_broad", "Det"):
            f = M[k]; r = np.random.default_rng([seed, 77]); P = smc.prior_draw(r, NP, False); X, U, F = S(P); Lt = f(z["GX"][:1], z["GU"][:1], d, .005)[0]
            for g in range(NG):
                sg = .005 * 40 ** max(0, 1 - g / 100); y = cl(f(X, U, d, sg), F)
                a, e = r.integers(0, NP, (2, NP)); best = P[y.argsort()[::-1][r.integers(0, 6, NP)]]; Fw = r.uniform(.3, .9, NP)[:, None]
                V = P + Fw * (best - P) + Fw * (P[a] - P[e]); V[:, :nd] += 1e-5 * r.normal(size=(NP, nd)); V = np.where(r.random((NP, 8)) < .9, V, P); V = np.clip(V, smc.LO + 1e-6, smc.HI - 1e-6); V[:, 7] = 0
                x, u, fl = S(V); q = np.where(np.isfinite(smc.lnprior(V, False)), cl(f(x, u, d, sg), fl), -np.inf); m = q >= y; P[m], X[m], U[m], F[m] = V[m], x[m], u[m], fl[m]
            y = cl(f(X, U, d, .005), F); i = y.argmax(); H.writerow([nm, seed, k, y[i], Lt, (np.abs(U[i]) > .5).sum(), (np.abs(z["tU"]) > .5).sum(), P[i, 4] - p[4]]); OF.flush()
