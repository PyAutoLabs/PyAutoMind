import json, glob, re, numpy as np, sys
for tag in ('_L4_x0.6', '_L4adapt_matern0.5_L4_x0.6_x0.6', '_L5', '_L5_x0.88'):
    D = []; P = []
    for f in sorted(glob.glob(f'real_rtu{tag}_hold?b*.json')):
        g = f.replace('real_rtu', 'real_matern0.5')
        try: r, q = json.load(open(f)), json.load(open(g))
        except FileNotFoundError: continue
        D.append((r['held'], q['held'], r['n'])); P.append(f[-12:-5])
    if D: D = np.array(D); d = D[:, 1] - D[:, 0]; print(tag, len(D), 'folds: per pixel Adapt %.3f Matern %.3f' % (D[:, 0].sum() / D[:, 2].sum(), D[:, 1].sum() / D[:, 2].sum()), 'Matern better in', (d < 0).sum(), 'median difference %.0f' % np.median(d), 'sum %.0f' % d.sum(), '\n   ', np.round(d).astype(int).tolist())
