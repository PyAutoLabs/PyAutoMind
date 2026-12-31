"""Real lens, step 1: the lens light (multi-Gaussian) with an isothermal + shear mass and a multi-Gaussian source, by L-BFGS from several starts.
python real1.py <4: cosmos_web_ring | 5: slacs1430+4105> [starts]. Writes real<L>.npz: the image without the lens light, and the lensed source as adapt image."""
import os, sys, json, time, numpy as np, jax, jax.numpy as jnp, autofit as af, autolens as al; from scipy.optimize import minimize
jax.config.update('jax_enable_x64', True); L = int(sys.argv[1]); NS = int(sys.argv[2]) if len(sys.argv) > 2 else 6
name, pix, rad, er = {4: ('cosmos_web_ring', .06, 1.6, .8), 5: ('slacs1430+4105', .05, 2.9, 1.5)}[L]; R = os.path.join(os.environ['WORKSPACE'], f'dataset/imaging/{name}/')
d = al.Imaging.from_fits(data_path=R + 'data.fits', psf_path=R + 'psf.fits', noise_map_path=R + 'noise_map.fits', pixel_scales=pix)
mask = al.Mask2D.circular(shape_native=d.shape_native, pixel_scales=pix, radius=rad)
if L == 4:
    x = al.Mask2D.from_fits(file_path=R + 'mask_extra_galaxies.fits', pixel_scales=pix); mask = al.Mask2D(mask=np.asarray(mask) | np.asarray(x).astype(bool), pixel_scales=pix)
d = d.apply_mask(mask=mask).apply_over_sampling(over_sample_size_lp=4)
kw = dict(ell_comps_prior_is_uniform=True, ell_comps_uniform_width=.5)
bulge = al.model_util.mge_model_from(mask_radius=rad, total_gaussians=20, gaussian_per_basis=2, sigma_min=pix / 5, **kw); src = al.model_util.mge_model_from(mask_radius=rad / 3, total_gaussians=20, sigma_min=pix / 10, **kw)
W = er / 2; c0, c1 = af.UniformPrior(-W, W), af.UniformPrior(-W, W)
for q in src.profile_list: q.centre.centre_0 = c0; q.centre.centre_1 = c1
mass = af.Model(al.mp.Isothermal); mass.centre.centre_0 = af.UniformPrior(-.15, .15); mass.centre.centre_1 = af.UniformPrior(-.15, .15); mass.einstein_radius = af.UniformPrior(.6 * er, 1.4 * er); mass.ell_comps.ell_comps_0 = af.UniformPrior(-.4, .4); mass.ell_comps.ell_comps_1 = af.UniformPrior(-.4, .4)
sh = af.Model(al.mp.ExternalShear); sh.gamma_1 = af.UniformPrior(-.2, .2); sh.gamma_2 = af.UniformPrior(-.2, .2)
m = af.Collection(galaxies=af.Collection(lens=af.Model(al.Galaxy, redshift=.5, bulge=bulge, mass=mass, shear=sh), source=af.Model(al.Galaxy, redshift=1., bulge=src)))
a = al.AnalysisImaging(dataset=d, use_jax=True); names = ['.'.join(map(str, p[-3:])) for p, q in ((m.path_for_prior(q), q) for q in m.priors_ordered_by_id)]; lo, hi = (np.array([float(x) for x in m.vector_from_unit_vector([q] * m.prior_count)]) for q in (0., 1.))
print(name, d.data.shape, m.prior_count, [n.split('.')[-1] for n in names], lo, hi, flush=True)
ph = lambda z: lo + (hi - lo) * jax.nn.sigmoid(z); g = jax.jit(jax.value_and_grad(lambda z: -a.log_likelihood_function(m.instance_from_vector(vector=ph(z), xp=jnp)) + 1e-3 * jnp.sum(z ** 2)))
def f(z): v, w = g(jnp.asarray(z)); v, w = float(v), np.asarray(w); return (v, w) if np.isfinite(v) and np.isfinite(w).all() else (1e10, np.zeros(len(z)))
best = None; rng = np.random.default_rng(1)
for i in range(NS):
    t = time.time(); r = minimize(f, rng.normal(size=m.prior_count) * .5, jac=True, method='L-BFGS-B', options=dict(maxfun=250)); print('start', i, '%.1f' % -r.fun, r.nfev, '%.0fs' % (time.time() - t), flush=True)
    if best is None or r.fun < best.fun: best = r
v = np.asarray(ph(jnp.asarray(best.x))); fit = a.fit_from(m.instance_from_vector(vector=jnp.asarray(v), xp=jnp)); im = [np.asarray(x.array) for x in fit.model_images_of_planes_list]
print('chi2 %.0f of %d' % (float(fit.chi_squared), d.data.shape[0])); print(dict(zip(names, np.round(v, 4).tolist())))
np.savez(f'real{L}.npz', vector=v, names=np.array(names), lens=im[0], source=im[1], mask=np.asarray(mask), chi2=float(fit.chi_squared), lo=lo, hi=hi)
