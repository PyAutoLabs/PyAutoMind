"""Best model of the arm near the true lens, its source error, and the most negative source."""
from setup import *; from scipy.optimize import minimize; f = lambda z: tuple(-x for x in vg(z)); H0 = [i for i in range(len(names)) if i not in LENSPAR]; best = None
S0 = [Z0] if not (m_ or NU) else []
if m_ or NU:
    for sg, l in ((.5, .4), (.3, .25), (.7, .5)):
        z = np.zeros(len(names)); z[LENSPAR] = Z0[-5:]; q = dict(inner_coefficient=.5, outer_coefficient=.7, signal_scale=sg, length=l, scale=l)
        for i in H0: z[i] = np.log(q[names[i]] / (1 - q[names[i]]))
        S0.append(z)
for z in S0:
    o = minimize(f, z, jac=True, method='L-BFGS-B', options=dict(maxfun=200))
    if best is None or o.fun < best.fun: best = o
fit = a.fit_from(inst(best.x)); iv = fit.inversion; X = np.asarray(iv.linear_obj_list[0].mapping_matrix); s = np.asarray(iv.reconstruction); im = X @ s
tr = al.Tracer(galaxies=[al.Galaxy(redshift=0.5, mass=al.mp.Isothermal(**TRUTH), shear=al.mp.ExternalShear(gamma_1=SHEAR[0], gamma_2=SHEAR[1])), source()])
t = np.asarray(tr.image_2d_from(grid=al.Grid2D.from_mask(mask=d.mask, over_sample_size=8)).array); on = t > .05 * t.max(); par = np.asarray(phys(jax.nn.sigmoid(jnp.asarray(best.x)))); err = float(np.sqrt(np.mean((im - t)[on] ** 2) / np.mean(t[on] ** 2)))
json.dump(dict(arm=ARM, lp=-float(best.fun), z=best.x.tolist(), names=names, par=par.tolist(), err=err), open(f'best_{ARM}.json', 'w'))
print('CLIMB', ARM, 'lp %.1f chi2 %.0f source error %.4f (all pixels %.4f) peak %.3f' % (-best.fun, float(fit.chi_squared), err, np.sqrt(np.mean((im - t) ** 2) / np.mean(t[on] ** 2)), im.max() / t.max()), 'most negative %.3f of peak, negative flux %.3f' % (im.min() / t.max(), -im[im < 0].sum() / t.sum()), 'nfev', best.nfev, dict(zip(names, np.round(par, 4).tolist())), flush=True)
