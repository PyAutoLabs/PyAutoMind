"""Share of the light of the lensed source above half its peak which is hidden, per fold, against the difference in held-out chi squared."""
import json, glob, numpy as np, sys
z = np.load('lib/real%s.npz' % (5 if '_L5' in sys.argv[1] else 4)); y, x = np.nonzero(~z['mask'].astype(bool)); src = np.load('lib/adapt%s.npz' % (5 if '_L5' in sys.argv[1] else 4))['source']; b = src > .5 * src.max(); R = []
for f in glob.glob(sys.argv[1] + '_hold?b*.json'):
    r = json.load(open(f)); q = json.load(open(f.replace('rtu', 'matern0.5'))); h = int(f.split('_hold')[1][0]); t = f.split('_hold')[1][2:-5] or '6'; H = np.random.default_rng(int(t)).integers(0, 3, (100, 100))[y // 5, x // 5] == h
    R.append((src[H & b].sum() / src[b].sum(), q['held'] - r['held'], r['held'], h, int(t), len(r['r'])))
for r in sorted(R, reverse=True): print('hidden share %.2f  Matern - Adapt %+.0f  (Adapt %.0f)  fold %d tiling %d' % r[:5])
g = [r for r in R if r[1] < 1000]; print('without the folds above +1000: sum %.0f, better in %d of %d, per pixel Adapt %.3f Matern %.3f' % (sum(r[1] for r in g), sum(r[1] < 0 for r in g), len(g), sum(r[2] for r in g) / sum(r[5] for r in g), sum(r[1] + r[2] for r in g) / sum(r[5] for r in g)))
