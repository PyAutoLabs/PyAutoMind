"""Does the triangle PointSolver (the workspace's solver) return the images the certified solver proves exist, once its threshold is lowered to 0.02?"""
import glob, numpy as np, autolens as al, warnings, time
warnings.filterwarnings("ignore")
grid = al.Grid2D.uniform(shape_native=(100, 100), pixel_scales=0.2)
rows = []
for f in sorted(glob.glob("/tmp/claude-0/s/718257186192/scratchpad/r5/raw/2gal_*_faint_seen_*.npz")):
    z = np.load(f); p, sat = z["truth"], z["sat"]; X, U = z["tX"], z["tU"]; ok = np.isfinite(U); X, U = X[ok], U[ok]
    t = al.Tracer(galaxies=[al.Galaxy(redshift=.5, mass=al.mp.Isothermal(centre=(p[0], p[1]), ell_comps=(p[2], p[3]), einstein_radius=p[4]), sat=al.mp.IsothermalSph(centre=(sat[0], sat[1]), einstein_radius=p[7])), al.Galaxy(redshift=1.0)])
    for prec in (1e-5, 1e-3):
        sv = al.PointSolver.for_grid(grid=grid, pixel_scale_precision=prec, magnification_threshold=0.02)
        t0 = time.time(); x = np.asarray(sv.solve(tracer=t, source_plane_coordinate=(p[5], p[6]))); x = x[np.isfinite(x).all(1)]; dt = time.time() - t0
        dmin = np.array([np.hypot(*(x - xi).T).min() if len(x) else 9 for xi in X]); found = dmin < 0.01
        extra = sum(np.hypot(*(X - xi).T).min() > 0.01 for xi in x)
        rows.append((prec, np.abs(U), found, extra, dt))
for prec in (1e-5, 1e-3):
    a = np.concatenate([r[1] for r in rows if r[0] == prec]); fnd = np.concatenate([r[2] for r in rows if r[0] == prec]); ex = sum(r[3] for r in rows if r[0] == prec); n = sum(1 for r in rows if r[0] == prec)
    print(f"precision {prec:g}, threshold 0.02, {n} two-galaxy truths; triangle solver found / certified images:")
    for lo, hi in ((.02, .1), (.1, .5), (.5, 1e9)):
        m = (a >= lo) & (a < hi); print(f"    |mu| in [{lo},{hi if hi<1e8 else 'inf'}): {fnd[m].sum()}/{m.sum()}")
    print(f"    lenses with any certified image missed: {sum(1 for r in rows if r[0]==prec and not r[2].all())}/{n}; triangle images with no certified counterpart: {ex}; mean solve time {np.mean([r[4] for r in rows if r[0]==prec]):.2f}s")
