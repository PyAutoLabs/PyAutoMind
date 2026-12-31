"""HMC at fixed steps with the curvature metric of the best model, and the order of the energy error. python accept.py <part of 2>"""
import sys; from setup import *; part = int(sys.argv[1]); zb = np.array(json.load(open(f'best_{ARM}.json'))['z']); K = len(zb); C = .1 * np.eye(K)
for i in LENSPAR: C[i, i] = .05
for _ in range(4):
    A = -np.array([vg(zb + .5 * C[:, k])[1] - vg(zb - .5 * C[:, k])[1] for k in range(K)]) @ C; w, V = np.linalg.eigh((A + A.T) / 2); C = C @ V / np.sqrt(np.clip(np.abs(w), .02, None))
np.save(f'metric_{ARM}.npy', C); rng = np.random.default_rng(11); steps = (.2, .3, .4, .5, .6, .7); out = []; rms = []
def path(z, p, v0, g0, e, n):
    v, gg = v0, g0; h0 = -v0 + .5 * p @ p; E = []
    for _ in range(n):
        p = p + .5 * e * C.T @ gg; z = z + e * C @ p; v, gg = vg(z); p = p + .5 * e * C.T @ gg; E.append(-v + .5 * p @ p - h0)
        if not np.isfinite(v) or E[-1] > 1000: return [np.inf]
    return E
for i in range(24):
    z0 = zb + C @ rng.normal(size=K); p0 = rng.normal(size=K)
    if i % 2 != part: continue
    v0, g0 = vg(z0); out.append([float(path(z0, p0, v0, g0, e, 8)[-1]) for e in steps])
    if i < 12: rms.append([float(np.sqrt(np.mean(np.square(path(z0, p0, v0, g0, 2.4 / n, n))))) for n in (8, 16, 32)])
    json.dump(dict(steps=steps, i=list(range(part, 24, 2))[:len(out)], dH=out, rms=rms), open(f'accept_{ARM}_{part}.json', 'w'))
print('ACC', ARM, part, 'metric check', np.round(w, 2), flush=True)
