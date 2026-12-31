"""ln evidence over +-4 sd (41 points) of each lens parameter, others at the best model of the arm (sines: of sine22). python ref.py [gp]"""
import sys; from setup import *; gp = len(sys.argv) > 1; B = json.load(open(f'best_{"sine22" if m_ else ARM.split("_L")[0]}{T_}.json')); z = np.array(B['z']); f = jax.jit(ll)
SD = [0.0367, 0.10464, 0.07135, 0.07377, 0.08861]   # posterior sd of the lens parameters, lens 1, from four chains
Y = []
if gp: from gp import gp_lnev
for k, s in zip(LENSPAR, SD):
    row = []
    for t in np.linspace(-4, 4, 41):
        x = z.copy(); x[k] += t * s; row.append(gp_lnev(a, inst(x)) if gp else float(f(jax.nn.sigmoid(jnp.asarray(x)))))
    Y.append(row)
n = f'ref_{"gp" if gp else ARM + ("" if S.C == .1 or not m_ else "_box%g" % S.C)}'; json.dump(Y, open(n + '.json', 'w')); print('REF', n, 'done', flush=True)
