"""A short HMC chain which tunes its own step and its own dense metric, with the same code for every arm.
python chain.py <mesh or RTU> smooth <chain> [warm-up draws] [draws]
8 leapfrog steps per draw, step tuned to an acceptance of 0.8 by dual averaging and varied by 20 %. The metric comes from the
draws and their gradients (the geometric mean of cov(z) and cov(gradient)^-1), so it is never negative."""
import sys, json, glob, os, pickle, numpy as np

def tuned_metric(C, X, G):
    """New C with C C^T the geometric mean, both taken in the units of the old C and shrunk towards it."""
    n = len(X); I = np.eye(C.shape[0]); Ci = np.linalg.inv(C)
    A = (n * np.cov((X @ Ci.T).T) + 5 * I) / (n + 5); B = (n * np.cov((G @ C).T) + 5 * I) / (n + 5)
    r = lambda S, p: (lambda w, V: (V * w ** p) @ V.T)(*np.linalg.eigh((S + S.T) / 2))
    B5, Bi5 = r(B, .5), r(B, -.5); return C @ np.linalg.cholesky(Bi5 @ r(B5 @ A @ B5, .5) @ Bi5)

def chain(vg, z, C, seed, warm=50, draws=50, L=8, target=0.8, step0=0.2, tune=True, save=lambda o: None, state=None):
    rng = np.random.default_rng(seed); K = len(z); v, g = vg(z); mu = np.log(10 * step0); le = np.log(step0); leb = 0.0; H = 0.0; t = 0; out = []; X = []; G = []; n0 = 0
    if state and os.path.exists(state):     # goes on where an earlier run of the same chain was stopped
        z, v, g, C, mu, le, leb, H, t, out, X, G, n0, r = pickle.load(open(state, 'rb')); rng.bit_generator.state = r
    for n in range(n0, warm + draws):
        eps = (np.exp(le) if n < warm else np.exp(leb)) * rng.uniform(.8, 1.2); p = rng.normal(size=K); h0 = -v + .5 * p @ p; q, vv, gg = z.copy(), v, g; dH = np.inf; used = 0
        for _ in range(L):
            p = p + .5 * eps * C.T @ gg; q = q + eps * C @ p; vv, gg = vg(q); used += 1
            if not (np.isfinite(vv) and np.isfinite(gg).all()): dH = np.inf; break
            p = p + .5 * eps * C.T @ gg; dH = -vv + .5 * p @ p - h0
            if dH > 1000: break
        a = float(np.exp(min(0.0, -dH))) if np.isfinite(dH) and used == L else 0.0
        if rng.uniform() < a: z, v, g = q, vv, gg
        out.append(dict(n=n, warm=n < warm, eps=float(eps), accept=a, dH=float(dH) if np.isfinite(dH) else None, lp=v, z=z.tolist(), grads=used))
        if n < warm:
            t += 1; X.append(z); G.append(g); H = (1 - 1 / (t + 10)) * H + (target - a) / (t + 10); le = mu - np.sqrt(t) / .05 * H; w = t ** -.75; leb = w * le + (1 - w) * leb
            if tune and n + 1 in (int(.3 * warm), int(.55 * warm), int(.8 * warm)):
                h = len(X) // 3; C = tuned_metric(C, np.array(X[h:]), np.array(G[h:])); mu = np.log(10 * np.exp(leb)) if t > 5 else mu; le = leb; H = 0.0; t = 0; leb = 0.0
        if n % 5 == 4 or n == warm + draws - 1:
            save(dict(runs=out, C=C.tolist(), step=float(np.exp(leb))))
            if state: pickle.dump((z, v, g, C, mu, le, leb, H, t, out, X, G, n + 1, rng.bit_generator.state), open(state + '.new', 'wb')); os.replace(state + '.new', state)
    return dict(runs=out, C=C.tolist(), step=float(np.exp(leb)))

if __name__ == '__main__':
    from dcommon import *
    mesh, arm, c = sys.argv[1], sys.argv[2], int(sys.argv[3]); N = [int(x) for x in sys.argv[4:]] or [50, 50]
    ll, phys, names, _ = dbuild(mesh, arm == 'smooth'); arm = mesh + '_' + arm + ('' if mesh == 'RTU' else LABEL)
    g = jax.jit(jax.value_and_grad(lambda z: ll(jax.nn.sigmoid(z)) + jnp.sum(jax.nn.log_sigmoid(z) + jax.nn.log_sigmoid(-z))))
    def vg(z): v, d = g(jnp.asarray(z)); return float(v), np.asarray(d)
    runs = [r for p in glob.glob(f'opt_{glob.escape(arm)}_*.json') + glob.glob(f'opt_{glob.escape(arm)}.json') for r in json.load(open(p))['runs'] if r['z']]
    base = arm; arm += SUFFIX; runs = [] if SUFFIX else runs
    if SUB != 2 and LENS == 1 and glob.glob(f'opt_{glob.escape(base)}_*.json'):     # the best model at 2 x 2 rays is near enough to start from
        z0 = max((r for p in glob.glob(f'opt_{glob.escape(base)}_*.json') for r in json.load(open(p))['runs'] if r['z']), key=lambda r: r['lp'])['z']; runs = [dict(lp=vg(np.array(z0))[0], z=z0)]
    if not runs:     # no optimiser runs of this arm: go up from the best model of a neighbour, FROM=<its name>
        from scipy.optimize import minimize
        z0 = [float(np.log(x / (1 - x))) for x in json.load(open(f'models_L{LENS}.json'))[1]] if LENS != 1 else max((r for p in glob.glob(f'opt_{glob.escape(os.environ.get("FROM", base))}_*.json') for r in json.load(open(p))['runs'] if r['z']), key=lambda r: r['lp'])['z']
        up = f'up_{arm}.json'
        if os.path.exists(up): runs = [json.load(open(up))]
        else: m = minimize(lambda z: tuple(-x for x in vg(z)), np.array(z0), jac=True, method='L-BFGS-B', options=dict(maxfun=150)); runs = [dict(lp=-float(m.fun), z=m.x.tolist())]; json.dump(runs[0], open(up, 'w')); print('FROM', arm, runs[0]['lp'], m.nfev, m.message, flush=True)
    b = max(runs, key=lambda r: r['lp']); C = np.load('metric.npz')['C']; z = np.array(b['z'])
    if c: z = z + 0.5 * C @ np.random.default_rng(100 + c).normal(size=len(z))     # a second place to start from
    ref = f'chain_{base}' + ('' if LENS == 1 else '_L%d' % LENS) + f'_{c}.json'
    if SUB != 2 and os.path.exists(ref): r0 = json.load(open(ref)); C = np.array(r0['C']); C0 = r0['step']; N = N if len(sys.argv) > 4 else [20, 30]     # the metric and step at 2 x 2 rays, so a shorter warm-up
    else: C0 = 0.2
    keep = C0 != 0.2     # then only the step is tuned
    o = chain(vg, z, C, 1000 + c, *N, step0=C0, tune=not keep, state=f'state_{arm}_{c}.pkl', save=lambda o: json.dump(dict(arm=arm, best=b['lp'], names=names, **o), open(f'chain_{arm}_{c}.json', 'w')))
    d = [r for r in o['runs'] if not r['warm']]; print('CHAIN', arm, c, 'step %.2f' % o['step'], 'acceptance %.2f' % np.mean([r['accept'] for r in d]), 'lp %.1f' % np.median([r['lp'] for r in d]), flush=True)
