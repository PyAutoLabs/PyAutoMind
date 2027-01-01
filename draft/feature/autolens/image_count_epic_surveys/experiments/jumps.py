"""Size of the step in ln L where the number of images changes, and one-parameter slices.
A: source crosses a fold caustic (double data, model gains a pair) and (quad data, model loses a pair).
B: satellite Einstein radius takes the faint image through |mu| = 0.02(solver), 0.1, 0.5."""
import glob, csv, numpy as np, lens, score, warnings
warnings.filterwarnings("ignore"); M = score.menu(); out = []
def step(S, p0, p1, sat, crit):        # bisect along p0->p1 for the change of crit(X,U); return parameters just before / after
    f = lambda t: crit(*S((p0 + t * (p1 - p0))[None], sat)[:2]); lo, hi = 0., 1.; c0, c1 = f(0.), f(1.)
    if c0 == c1: return None
    while hi - lo > 1e-12 * 1e2:
        m = .5 * (lo + hi)
        if f(m) == c0: lo = m
        else: hi = m
    return p0 + lo * (p1 - p0), p0 + hi * (p1 - p0)
def rec(kind, seed, S, ab, d, sat, extra=""):
    X, U, F = S(np.stack(ab), sat); n = [(np.abs(u) > .02).sum() for u in U]
    for k, f in M.items(): a, b_ = f(X, U, d, .005); out.append([kind, seed, k, len(d), n[0], n[1], a, b_, b_ - a, extra])
S1, S2 = lens.Solver(False), lens.Solver(True); nim = lambda X, U: int((np.abs(U[0]) > .02).sum())
for seed in range(10):
    z = np.load(f"raw/caustic_outside_double_{seed}.npz"); p = z["truth"]; Q = np.repeat(p[None], 32, 0); th = np.arange(32) / 32 * 2 * np.pi; Q[:, 5] += .02 * np.sin(th); Q[:, 6] += .02 * np.cos(th)
    n = (np.abs(S1(Q)[1]) > .02).sum(1); q = Q[np.where(n >= 4)[0][(n >= 4).sum() // 2]]; ab = step(S1, p, q, None, nim)
    if ab: rec("pair appears (double data)", seed, S1, ab, z["d"], None, "source shift to caustic %.4f" % np.hypot(*(ab[0] - p)[5:7]))
    z = np.load(f"raw/caustic_inside_quad_{seed}.npz"); p = z["truth"]; done = False
    for R in (.01, .02, .05, .1):
        Q = np.repeat(p[None], 32, 0); Q[:, 5] += R * np.sin(th); Q[:, 6] += R * np.cos(th); n = (np.abs(S1(Q)[1]) > .02).sum(1)
        if (n < 4).any():
            ab = step(S1, p, Q[np.where(n < 4)[0][(n < 4).sum() // 2]], None, nim); rec("pair vanishes (quad data)", seed, S1, ab, z["d"], None, "source shift to caustic %.4f" % np.hypot(*(ab[0] - p)[5:7])); break
    for ty in ("2gal_quad_faint_unseen", "2gal_double_faint_unseen"):
        z = np.load(f"raw/{ty}_{seed}.npz"); p, sat = z["truth"], z["sat"]
        for t in (.02, .1, .5):
            c = lambda X, U: int((np.abs(U[0]) > t).sum()); g = np.linspace(.02, 1.1, 32); Q = np.repeat(p[None], 32, 0); Q[:, 7] = g; n = (np.abs(S2(Q, sat)[1]) > t).sum(1); i0 = np.abs(g - p[7]).argmin()
            ch = np.where(n[1:] != n[:-1])[0]
            if len(ch) == 0: continue
            i = ch[np.abs(ch - i0).argmin()]; ab = step(S2, Q[i], Q[i + 1], sat, c); X, U, F = S2(np.stack(ab), sat); a = np.sort(np.abs(U), 1)[:, ::-1]
            m = [np.nanmin(np.abs(np.abs(U[j]) - t)) for j in (0, 1)]
            if min(m) < 1e-3: rec(f"|mu| crosses {t} (Rsat)", seed, S2, ab if n[i + 1] > n[i] else ab[::-1], z["d"], sat, ty)
with open("jumps.csv", "w") as h: w = csv.writer(h); w.writerow("event seed like n_data n_before n_after lnL_before lnL_after jump note".split()); w.writerows(out)
# slices of 401 points through the truth, saved for the table of roughness
sl = []
for ty, S, j, h in (("caustic_outside_double", S1, 6, .04), ("quad_clean", S1, 4, .05), ("2gal_quad_faint_unseen", S2, 7, .15)):
    for seed in range(4):
        z = np.load(f"raw/{ty}_{seed}.npz"); p = z["truth"]; sat = z["sat"] if S is S2 else None; t = np.linspace(-h, h, 401); Q = np.repeat(p[None], 401, 0); Q[:, j] += t
        if j == 7: Q[:, 7] = np.maximum(Q[:, 7], .011)
        X, U, F = S(Q, sat); n = (np.abs(U) > .02).sum(1); base = score.repeat(*score.cut(X, U, .02), z["d"], .005, "ignore")
        for k, f in M.items():
            y = f(X, U, z["d"], .005) - base; dy = np.abs(np.diff(y)); sl.append([ty, seed, k, len(np.unique(n)), dy.max(), (dy > 1).sum(), y.max() - y.min()])   # change of the image-number part alone
with open("slices.csv", "w") as h: w = csv.writer(h); w.writerow("data seed like distinct_image_numbers largest_step_between_points n_steps_above_1 range_of_penalty".split()); w.writerows(sl)
print(len(out), len(sl))
