"""A real lens: best model, uncertainty, and with HOLD=<0-2> the prediction of the pixels which were left out (from the best model of all the data, climbed again without them)."""
from setup import *; from scipy.optimize import minimize; f = lambda z: tuple(-x for x in vg(z)); base = ARM.split('_hold')[0]; S0 = []
if HOLD is not None: S0 = [np.array(json.load(open(f'real_{base}.json' if os.path.exists(f'real_{base}.json') else f'best_{base}.json'))['z'])]
elif NU:
    for sg, l in ((.5, .4), (.3, .5), (.05, .6)):
        q = dict(inner_coefficient=.5, outer_coefficient=.8, signal_scale=sg, scale=l); S0.append(np.array([np.log(q[n] / (1 - q[n])) if n in q else 0. for n in names]))
else: S0 = [Z0, Z0 * 0, Z0 * [1, 1, .5, 1, 1, 1, 1, 1]]
R_ = [minimize(f, z, jac=True, method='L-BFGS-B', options=dict(maxfun=200)) for z in S0]; o = min(R_, key=lambda r: r.fun); zb = o.x; K = len(zb); par = np.asarray(phys(jax.nn.sigmoid(jnp.asarray(zb)))); fit = a.fit_from(inst(zb)); out = dict(names=names, z=zb.tolist(), par=par.tolist(), lp=-float(o.fun), all=[-float(r.fun) for r in R_], nfev=o.nfev)
if HOLD is None:
    np.save(f'adapt_{ARM}.npy', np.asarray(fit.model_images_of_planes_list[-1].array))
    C = .1 * np.eye(K)
    for i in LENSPAR: C[i, i] = .05
    for _ in range(3): A = -np.array([vg(zb + .5 * C[:, k])[1] - vg(zb - .5 * C[:, k])[1] for k in range(K)]) @ C; w, V = np.linalg.eigh((A + A.T) / 2); C = C @ V / np.sqrt(np.clip(np.abs(w), .02, None))
    J = np.asarray(jax.jacfwd(lambda z: phys(jax.nn.sigmoid(z)))(jnp.asarray(zb))); cov = J @ C @ C.T @ J.T; iv = fit.inversion; s = np.asarray(iv.reconstruction); out.update(cov=cov[np.ix_(LENSPAR, LENSPAR)].tolist(), chi2=float(fit.chi_squared), eig=w.tolist(), src=(np.asarray(iv.linear_obj_list[0].mapping_matrix) @ s).tolist(), s=s.tolist())
    print('CLIMB', ARM, 'lp %.1f' % -o.fun, np.round(out['all'], 1), 'chi2 %.0f of %d' % (out['chi2'], len(d.data)), dict(zip(names, np.round(par, 4).tolist())), 'sd', np.round(np.sqrt(np.diag(cov))[LENSPAR], 4), 'curvature %.2f-%.2f' % (w.min(), w.max()), flush=True)
else:
    h, n = KEEP['held'], KEEP['noise']; r = (np.asarray(fit.dataset.data.array) - np.asarray(fit.model_data.array)) / n; b = np.asarray(clean.array); b = b > .05 * b.max(); out.update(held=float((r[h] ** 2).sum()), n=int(h.sum()), bright=float((r[h & b] ** 2).sum()), nb=int((h & b).sum()), r=r[h].tolist())
    print('CLIMB', ARM, 'held-out chi2 per pixel %.4f (%d)' % (out['held'] / out['n'], out['n']), 'where the source is %.4f (%d)' % (out['bright'] / out['nb'], out['nb']), flush=True)
json.dump(out, open(f'real_{ARM}.json', 'w'))
