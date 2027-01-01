import numpy as np, autolens as al, lens, score, time
r = np.random.default_rng(1); sat = (0.7, 0.8); N = 64
P = np.c_[r.normal(0, .05, (N, 2)), r.normal(0, .15, (N, 2)), r.uniform(.8, 2.2, N), r.uniform(-.4, .4, (N, 2)), r.uniform(.05, .6, N)]
S = lens.Solver(True); X, U, F = S(P, sat); print("flags", F.sum())
by, bx, a, b, c = [np.stack(v) for v in zip(*[[w[0] for w in lens.lens(P[i:i+1], X[i:i+1, :, 0], X[i:i+1, :, 1], sat)] for i in range(N)])]
print("numpy lens vs certified: max |beta-src|", np.nanmax(np.hypot(by - P[:, 5, None], bx - P[:, 6, None])), "max rel mu err", np.nanmax(np.abs(1 / (a * c - b * b) / U - 1)))
class Mock:                                            # hands the solved images to the library classes
    def __init__(s, x): s.x = x
    def solve(s, **k): return al.Grid2DIrregular(s.x)
sig = 0.005; err = {}
for i in range(N):
    for n in (2, 3, 4):
        for mode in (0, 1):                            # data = own images + noise, or images of another model
            j = i if mode == 0 else (i + 1) % N; own = X[j][np.isfinite(U[j]) & (abs(U[j]) > .1)][:n]
            if len(own) < n: continue
            d = own + r.normal(0, sig, own.shape); x, u = score.cut(X[i:i+1], U[i:i+1], .1); xl = x[0][np.isfinite(u[0])]
            if len(xl) == 0: continue
            t = al.Tracer(galaxies=[al.Galaxy(redshift=.5, mass=al.mp.Isothermal(centre=tuple(P[i, :2]), ell_comps=tuple(P[i, 2:4]), einstein_radius=P[i, 4]), s=al.mp.IsothermalSph(centre=sat, einstein_radius=P[i, 7])), al.Galaxy(redshift=1., p=al.ps.Point(centre=tuple(P[i, 5:7])))])
            kw = dict(name="p", data=al.Grid2DIrregular(d), noise_map=al.ArrayIrregular([sig] * n), tracer=t, solver=Mock(xl))
            const = score.norm(d, sig); L = {}
            L["pair_all"] = (-.5 * al.FitPositionsImagePairAll(**kw).chi_squared, score.pair_all(x, u, d, sig)[0] - const / 2)  # the class uses the 1-D constant log(sqrt(2 pi) sig) per datum
            for pol in ("magnification_filter", "penalize", "ignore"):
                C = type("C", (al.FitPositionsImagePairRepeat,), dict(unmatched_model_policy=pol))
                L[pol] = (-.5 * C(**kw).chi_squared, score.repeat(x, u, d, sig, pol)[0] - const)
            L["pair"] = (-.5 * al.FitPositionsImagePair(**kw).chi_squared, score.pair(x, u, d, sig)[0] - const)
            L["source"] = (-.5 * al.FitPositionsSource(**kw).chi_squared, -.5 * lens.chi2_source(P[i:i+1], d, sig, sat)[0])
            t2 = al.Tracer(galaxies=[t.galaxies[0], al.Galaxy(redshift=1., p=al.ps.PointSolved())]); f = al.FitPositionsSourceSolved(**{**kw, "tracer": t2})
            sy, sx, c2, mt = lens.solved(P[i:i+1], d, sig, sat); L["source_solved"] = (f.log_likelihood + .5 * f.noise_normalization, (-.5 * c2 + mt)[0])
            for k, (p, q) in L.items(): err.setdefault(k, []).append(abs(float(p) - q) / (1 + abs(q)))
for k, v in err.items(): print("library vs numpy", k, "n", len(v), "max rel diff %.2e" % max(v))
# subset recurrence v brute force
e = []; mm = 0; und = 0; t_b = 0
for i in range(N):
    for pm, ml, k, lam, eps in [(.99, .5, 4, 0, 1e-3), (.9, .1, 2, 1e-2, 0), (.999, 1, 8, 1e-3, 1e-3), (.99, .5, 4, 0, 0)]:
        for n in (1, 2, 3, 4, 5):
            own = X[i][np.isfinite(U[i])]; d = np.concatenate([own, r.uniform(-1.5, 1.5, (5, 2))])[:n] + r.normal(0, .05, (n, 2))
            for s in (.05, .3):
                q = score.detect(X[i:i+1], U[i:i+1], d, s, pm, ml, k, lam, eps)[0]; b, c = score.detect_brute(X[i], U[i], d, s, pm, ml, k, lam, eps); mm = max(mm, c); und += b < -650
                if b < -650: continue
                e.append(0 if q == b else abs(q - b) / (1 + abs(b)))
print("subset vs brute: cases", len(e), "max rel diff %.2e" % np.nanmax(e), "left out (brute force underflows)", und, "largest number of matchings", mm)
