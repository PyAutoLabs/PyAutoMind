import json, glob, os, numpy as np
def load(a):
    D = np.zeros((24, 6)); R = []
    for p in (0, 1):
        o = json.load(open(f'accept_{a}_{p}.json')); R += o['rms']
        for i, r in zip(o['i'], o['dH']): D[i] = r
    S = np.array(o['steps']); return np.minimum(1, np.exp(-np.where(np.isfinite(D), D, 1e9))), S, np.array(R)
def cross(m, S):
    m = np.minimum.accumulate(m)
    if m[0] < .8: return S[0]
    if m[-1] >= .8: return S[-1]
    k = np.argmax(m < .8); return S[k-1] + (m[k-1] - .8) / (m[k-1] - m[k]) * (S[k] - S[k-1])
arms = [a for a in ('rtu', 'sine22', 'hat22', 'matern0.5') if os.path.exists(f'accept_{a}_1.json')]; I = np.random.default_rng(1).integers(0, 24, (4000, 24)); A = {a: load(a) for a in arms}; S = A['rtu'][1]; base = np.array([cross(A['rtu'][0][i].mean(0), S) for i in I])
for a in arms:
    m = A[a][0]; s = np.array([cross(m[i].mean(0), S) for i in I]); r = np.median(A[a][2], 0)
    print(a, 'acceptance', np.round(m.mean(0), 2), 'score %.2f' % cross(m.mean(0), S), 'ratio %.2f' % (cross(m.mean(0), S) / cross(A['rtu'][0].mean(0), S)), '68%', np.round(np.percentile(s / base, [16, 84]), 2), 'error', np.round(r, 4), 'fall %.2f %.2f' % (r[0] / r[1], r[1] / r[2]))
