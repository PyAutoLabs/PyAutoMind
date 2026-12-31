import json, glob, numpy as np; n = ('einstein_radius', 'ell_comps_0', 'ell_comps_1', 'gamma_1', 'gamma_2'); A = {}
S = [2, *range(101, 112)]
for a in ('rtu', 'matern0.5'):
    o = [json.load(open(f'lens2_{a}_L2_n784_s4_seed{s}.json')) for s in S]; D = np.array([x['par'] for x in o]) - o[0]['truth']; sd = np.array([np.sqrt(np.diag(x['cov'])) for x in o]); m = np.median(sd, 0); A[a] = D, m, np.array([x['err'] for x in o]), np.array([x['lp'] for x in o])
    chi = [d @ np.linalg.solve(np.array(x['cov']), d) for d, x in zip(D, o)]
    print(a, 'sd', np.round(m, 4), '\n  mean offset / sd', np.round(D.mean(0) / m, 2), '+-', np.round(D.std(0, ddof=1) / m / 12 ** .5, 2), '\n  rms offset', np.round(np.sqrt((D ** 2).mean(0)), 4), 'rms of offset / its sd', np.round(np.sqrt(((D / sd) ** 2).mean(0)), 2), '\n  chi2 of the 5 parameters: mean %.1f' % np.mean(chi), 'source error %.4f +- %.4f' % (A[a][2].mean(), A[a][2].std(ddof=1)))
r, q = A['rtu'], A['matern0.5']; print('rms ratio Matern / Adapt', np.round(np.sqrt((q[0] ** 2).mean(0) / (r[0] ** 2).mean(0)), 2), 'source error lower in', (q[2] < r[2]).sum(), 'of 12, ratio %.2f' % (q[2] / r[2]).mean(), 'lp higher in', (q[3] > r[3]).sum(), 'by', np.round((q[3] - r[3]).mean(), 1))
