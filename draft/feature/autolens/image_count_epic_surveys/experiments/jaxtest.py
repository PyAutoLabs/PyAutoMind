import time, sys, numpy as np, jax, jax.numpy as jnp, autolens as al, lens, score, det_jax, smc, csv, warnings
warnings.filterwarnings("ignore")
what = sys.argv[1]; SIG = 0.005; sv = al.CertifiedPointSolver(-4, 4, -4, 4, magnification_threshold=.1); sl = al.CertifiedPointSolver(-4, 4, -4, 4, magnification_threshold=.02)
def tr(p, solved=False):
    return al.Tracer(galaxies=[al.Galaxy(redshift=.5, mass=al.mp.Isothermal(centre=(p[0], p[1]), ell_comps=(p[2], p[3]), einstein_radius=p[4])), al.Galaxy(redshift=1., p=al.ps.PointSolved() if solved else al.ps.Point(centre=(p[5], p[6])))])
def cls_ll(C, d, solved=False):
    data, nm = al.Grid2DIrregular(d), al.ArrayIrregular([SIG] * len(d))
    return lambda p: C(name="p", data=data, noise_map=nm, tracer=tr(p, solved), solver=sv, xp=jnp).log_likelihood
def det_ll(d, **kw):
    def f(p):
        r = sl.solve_result(tr(p), (p[5], p[6])); return det_jax.detect(r.positions, r.magnifications, jnp.asarray(d), SIG, **kw)
    return f
class Pen(al.FitPositionsImagePairRepeat): unmatched_model_policy = "penalize"
class Ign(al.FitPositionsImagePairRepeat): unmatched_model_policy = "ignore"
if what == "check":            # JAX det v NumPy det
    r = np.random.default_rng(3); P = smc.prior_draw(r, 300, False); X, U, F = lens.Solver(False)(P); d = X[0][:2] + .003; d = np.vstack([d, [[.3, -1.1]]]); X = np.where(np.isfinite(X), X, np.inf)
    for kw in (dict(), dict(lam=1e-3), dict(pmax=.9, mulim=.1, k=2., lam=1e-2), dict(pack=8), dict(lam=1.5625e-4, eps=0., broad=.05)):
        for s in (.005, .3):
            a = np.asarray(jax.vmap(lambda x, u: det_jax.detect(x, u, jnp.asarray(d), s, **kw))(X, U)); q = {k: v for k, v in kw.items() if k != "pack"}; b = score.detect(X, U, d, s, **q); print(kw, s, "max rel diff %.2e" % np.max(np.abs(a - b) / (1 + np.abs(b))))
if what == "grad":
    z = np.load("raw/quad_clean_1.npz"); d = z["d"]; G = np.vstack([z["G"][1:151], z["G"][1501:1651]])[:, :7]; W = csv.writer(open("grad2.csv" if len(sys.argv) > 2 else "grad.csv", "w")); W.writerow("like mode n finite_value finite_grad median_abs_err_vs_fd_near n_fd".split())
    zz = np.load("raw/double_clean_1.npz")
    fs = {"PairAll": cls_ll(al.FitPositionsImagePairAll, d), "Repeat_magfilter": cls_ll(al.FitPositionsImagePairRepeat, d), "Repeat_penalize": cls_ll(Pen, d), "Repeat_ignore": cls_ll(Ign, d), "Source_tensor": cls_ll(al.FitPositionsSource, d),
          "SourceSolved": cls_ll(al.FitPositionsSourceSolved, d, True), "PairAllSolved": cls_ll(al.FitPositionsImagePairAllSolved, d, True), "Det": det_ll(d), "Det_strict": det_ll(d, eps=0.), "Det_lam0.001": det_ll(d, lam=1e-3), "Det_pack8": det_ll(d, pack=8), "Det_pmax0.9_lam0.01": det_ll(d, pmax=.9, lam=1e-2)}
    if len(sys.argv) > 2: K = .01 / 64; fs = {"Det_kappa": det_ll(d, lam=K, eps=0.), "Det_kappa_broad": det_ll(d, lam=K, eps=0., broad=.05), "Det_broad": det_ll(d, broad=.05)}
    for k, f in fs.items():
        for mode, gr in (("fwd", jax.jacfwd), ("rev", jax.grad)):
            try:
                V = jax.jit(jax.vmap(lambda p: (f(p), gr(f)(p)))); v, g = [np.concatenate(a) for a in zip(*[[np.asarray(q) for q in V(jnp.asarray(G[i:i+30]))] for i in range(0, 300, 30)])]
                fv = np.isfinite(v); fg = np.isfinite(g).all(1); er = np.nan; m = 0
                if mode == "fwd":
                    vf = jax.jit(jax.vmap(f)); h = 1e-6; Q = G[150:180]; e = []
                    for j in range(7):
                        E = np.zeros(7); E[j] = h; a, b = np.asarray(vf(Q + E)), np.asarray(vf(Q - E)); fd = (a - b) / 2 / h; gg = g[150:180, j]; e.append(np.abs(fd - gg) / (np.abs(g[150:180]).max(1) + 1e-9))
                    er = np.nanmedian(e); m = np.isfinite(e).sum()
                W.writerow([k, mode, 300, fv.sum(), fg.sum(), er, m]); print(k, mode, "finite value", fv.sum(), "finite grad", fg.sum(), "of 300; med rel err v FD", er, m, "zero-grad models", (np.abs(g[fg]).max(1) < 1e-8).sum(), flush=True)
            except Exception as ex: W.writerow([k, mode, 300, "fail", type(ex).__name__, "", ""]); print(k, mode, "FAILED", type(ex).__name__, str(ex)[:150], flush=True)
if what == "cost":
    B = 32; r = np.random.default_rng(3); W = csv.writer(open("cost.csv", "w")); W.writerow("n_data M_rows like us_per_model".split())
    def tm(f, *a):
        g = jax.jit(jax.vmap(f)); jax.block_until_ready(g(*a)); best = 9e9
        for _ in range(7):
            t = time.perf_counter(); 
            for _ in range(20): x = g(*a)
            jax.block_until_ready(x); best = min(best, (time.perf_counter() - t) / 20 / B)
        return best * 1e6
    class Fake:
        def __init__(s, x, u): s.x, s.u = x, u
        def solve_with_flag(s, **k): return al.Grid2DIrregular(s.x), jnp.asarray(False), s.u
    p0 = np.array([0, 0, .05, 0, 1.6, .07, .07]); 
    for M in (40, 134):
        X = np.full((B, M, 2), np.inf); U = np.full((B, M), np.nan); X[:, :5] = r.uniform(-2, 2, (B, 5, 2)); U[:, :5] = r.uniform(-5, 5, (B, 5))
        for n in (2, 4, 5, 6, 8):
            d = r.uniform(-2, 2, (n, 2)); data, nm = al.Grid2DIrregular(d), al.ArrayIrregular([SIG] * n)
            for k, C in (("PairAll", al.FitPositionsImagePairAll), ("Repeat_magfilter", al.FitPositionsImagePairRepeat)):
                t_ = tm(lambda x, u: C(name="p", data=data, noise_map=nm, tracer=tr(p0), solver=Fake(x, u), xp=jnp).log_likelihood, X, U); W.writerow([n, M, k, t_]); print(n, M, k, "%.1f us" % t_, flush=True)
            for k, kw in (("Det_all_rows", {}), ("Det_pack8", dict(pack=8)), ("Det_pack12", dict(pack=12))):
                t_ = tm(lambda x, u: det_jax.detect(x, u, jnp.asarray(d), SIG, **kw), X, U); W.writerow([n, M, k, t_]); print(n, M, k, "%.1f us" % t_, flush=True)
    G = smc.prior_draw(r, B, False)[:, :7]; d = np.load("raw/quad_clean_1.npz")["d"]
    for k, f in (("solve+PairAll", cls_ll(al.FitPositionsImagePairAll, d)), ("solve+Det_pack8", det_ll(d, pack=8)), ("solve+Det_all_rows", det_ll(d))):
        g = jax.jit(jax.vmap(f)); jax.block_until_ready(g(G)); v = []
        for _ in range(15): t = time.perf_counter(); jax.block_until_ready(g(G)); v.append(time.perf_counter() - t)
        W.writerow([4, 40, k, min(v) / B * 1e6]); print(k, "%.0f us" % (min(v) / B * 1e6), flush=True)
