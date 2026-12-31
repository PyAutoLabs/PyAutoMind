import json, glob, numpy as np; G = np.array(json.load(open('ref_gp.json'))); t = np.linspace(-4, 4, 41); near = G > G.max(1, keepdims=True) - 12.5
print('gp: drop at the ends', np.round(G.max(1) - G[:, 0], 0), np.round(G.max(1) - G[:, -1], 0))
for f in sorted(glob.glob('ref_*.json')):
    if 'gp' in f: continue
    D = np.array(json.load(open(f))) - G; print(f[4:-5].ljust(18), 'mean offset %.2f' % D.mean(), 'range of ln evidence - GP: whole scan', np.round(np.ptp(D, axis=1), 2), 'within 12.5 of the peak', [round(float(np.ptp(D[k][near[k]])), 2) for k in range(5)], 'worst neighbour jump %.3f' % np.abs(np.diff(D, axis=1)).max())
