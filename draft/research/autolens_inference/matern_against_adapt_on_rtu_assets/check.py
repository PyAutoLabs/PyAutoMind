from setup import *; hyper = [i for i in range(len(names)) if i not in LENSPAR]; print(names)
z = np.zeros(len(names)); z[LENSPAR] = Z0[-5:]
u = np.zeros(len(names)); u0 = dict(inner_coefficient=.5, outer_coefficient=.7, signal_scale=.5, length=.4)
for i in hyper: z[i] = np.log(u0[names[i]] / (1 - u0[names[i]]))
v, w = vg(z); q = np.random.default_rng(3).normal(size=len(z)); q /= np.linalg.norm(q); T = []
for _ in range(7): t = time.time(); vg(z); T.append(time.time() - t)
fd = [(vg(z + h * q)[0] - vg(z - h * q)[0]) / 2 / h for h in (1e-3, 1e-4, 1e-5)]
print('CHECK', ARM, 'lp %.5f' % v, 'gradient', round(float(w @ q), 5), 'differences', np.round(fd, 5), 'time %.3f' % np.median(T))
if m_:     # against the exact GP, by an independent route: covariance of the data
    from gp import gp_lnev
    e0 = float(ll(jax.nn.sigmoid(jnp.asarray(z)))); t = time.time(); x = gp_lnev(a, inst(z)); print('CHECK exact GP ln evidence %.5f' % x, 'sine %.5f' % e0, 'difference %.4f' % (e0 - x), '%.1f s' % (time.time() - t))
