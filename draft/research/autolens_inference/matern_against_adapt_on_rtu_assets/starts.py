"""The 12 starts of dopt.py: the same draws for the shared parameters. python starts.py <part of 2>"""
import sys; from setup import *; from scipy.optimize import minimize; part = int(sys.argv[1]); U = np.random.default_rng(7).uniform(.15, .85, (12, 8)); E = np.random.default_rng(8).uniform(.15, .85, 12); order = ['inner_coefficient', 'outer_coefficient', 'signal_scale', 'einstein_radius', 'ell_comps_0', 'ell_comps_1', 'gamma_1', 'gamma_2']; out = []
def f(z):
    v, w = vg(z); return (-v, -w) if np.isfinite(v) and np.isfinite(w).all() else (1e10, np.zeros(len(z)))
for i in range(part, 12, 2):
    u = np.array([E[i] if n in ('length', 'scale') else U[i][order.index(n)] for n in names]); r = minimize(f, np.log(u / (1 - u)), jac=True, method='L-BFGS-B', options=dict(maxiter=150, maxfun=200))
    out.append(dict(start=i, lp=-float(r.fun), nfev=int(r.nfev), message=str(r.message), z=r.x.tolist(), par=np.asarray(phys(jax.nn.sigmoid(jnp.asarray(r.x)))).tolist())); json.dump(dict(names=names, runs=out), open(f'starts_{ARM}_{part}.json', 'w'))
print('STARTS', ARM, part, [(o['start'], round(o['lp'], 1), o['nfev']) for o in out], flush=True)
