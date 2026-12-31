import json, glob, re, collections, numpy as np; T = collections.defaultdict(dict)
for f in glob.glob('real_*_hold*.json'):
    m = re.match(r'real_(rtu|matern0\.5)(.*)_hold(\d)(b?)\.json', f)
    if not m: continue   # other layouts of the blocks: tiles_read.py
    o = json.load(open(f)); T[m[2] + (' blocks' if m[4] else ' single')].setdefault(m[1], {})[m[3]] = (o['held'], o['bright'], o['n'], o['nb'])
for k in sorted(T):
    if len(T[k]) == 2 and all(len(v) == 3 for v in T[k].values()):
        r, q = (np.array([T[k][a][h] for h in '012']) for a in ('rtu', 'matern0.5')); print((k or '_L1').ljust(34), 'Adapt %.0f Matern %.0f (%+.0f) of %d' % (r[:, 0].sum(), q[:, 0].sum(), q[:, 0].sum() - r[:, 0].sum(), r[:, 2].sum()), '| source region %.0f %.0f (%+.0f) of %d' % (r[:, 1].sum(), q[:, 1].sum(), q[:, 1].sum() - r[:, 1].sum(), r[:, 3].sum()), '| per fold', np.round(q[:, 0] - r[:, 0], 0))
