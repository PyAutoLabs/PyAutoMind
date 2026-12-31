"""A full self-tuning chain from the best model, metric from the curvature. python chain4.py <chain>"""
import sys; from setup import *; from chain import chain; from scipy.optimize import minimize; c = int(sys.argv[1]); zb = np.array(json.load(open(f'best_{ARM}.json'))['z']); K = len(zb); C = .1 * np.eye(K)
for i in LENSPAR: C[i, i] = .05
for _ in range(3): A = -np.array([vg(zb + .5 * C[:, k])[1] - vg(zb - .5 * C[:, k])[1] for k in range(K)]) @ C; w, V = np.linalg.eigh((A + A.T) / 2); C = C @ V / np.sqrt(np.clip(np.abs(w), .02, None))
o = chain(vg, zb + .5 * C @ np.random.default_rng(100 + c).normal(size=K), C, 1000 + c, 40, 80, step0=.3, state=f'state4_{ARM}_{c}.pkl', save=lambda o: json.dump(dict(names=names, **o), open(f'chain4_{ARM}_{c}.json', 'w')))
P = np.array([np.asarray(phys(jax.nn.sigmoid(jnp.asarray(q['z'])))) for q in o['runs'] if not q['warm']]); np.save(f'chain4_{ARM}_{c}.npy', P); print('CLIMB chain', ARM, c, 'mean', np.round(P.mean(0)[LENSPAR], 4), 'sd', np.round(P.std(0)[LENSPAR], 4), 'acceptance %.2f' % np.mean([q['accept'] for q in o['runs'] if not q['warm']]), flush=True)
