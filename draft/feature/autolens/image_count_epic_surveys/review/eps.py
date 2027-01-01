import numpy as np, score
from repdet_fn import repeat_det
pm, ml, k = .99, .5, 4.
def det(x, u, d, sig, **kw): return score.detect(np.array([x], float), np.array([u], float), np.array(d, float), sig, pm, ml, k, **{**dict(lam=0., eps=1e-3), **kw})[0]
def rep(x, u, d, sig): return repeat_det(np.array([x], float), np.array([u], float), np.array(d, float), sig)[0][0]
print("A. cost of a matched, observed image as a function of its model |mu| (Det default), relative to |mu|=10:")
for mu in (5, 2, 1, .7, .5, .3, .2, .1, .05, .021):
    print(f"   |mu|={mu:5.3f}: {det([[0,0],[3,0]],[10,10],[[0,0],[3,0]],.005) - det([[0,0],[3,0]],[10,mu],[[0,0],[3,0]],.005):6.2f}   (-ln[p+(1-p)eps] = {-np.log(score.pdet(mu,pm,ml,k)*(1-1e-3)+1e-3) + np.log(.99):.2f})")
print("B. mass-sheet direction: every |mu| scaled by c = 1/(1-kappa_s)^2, positions unchanged. Delta lnL of Det; the marginalisation term changes by -ln c per family")
for name, mus, seen in (("asymmetric double, both seen (2.8,-0.30)", [2.8, .3], 2), ("double (3,-0.8), both seen", [3, .8], 2), ("two-galaxy quad, 5th image 0.3 unseen", [4, 3, 2, 1.5, .3], 4), ("quad, all >1.5", [4, 3, 2, 1.5], 4)):
    x = [[i*3., 0] for i in range(len(mus))]; d = x[:seen]; base = det(x, mus, d, .005)
    print(f"   {name:42s}", "  ".join(f"kappa_s={ks:+.1f}: {det(x, [m/(1-ks)**2 for m in mus], d, .005) - base:+.2f} (marg. term {2*np.log(1-ks):+.2f})" for ks in (-.3, -.15, .15, .3)))
print("C. sigma = 0.5\" (the report's cluster value). Data: a merging pair 1.0\" apart plus a third image. lnL relative to the correct 3-image model")
d = [[0, -.5], [0, .5], [6, 0]]; ref = det(d, [8, 8, 3], d, .5); refr = rep(d, [8, 8, 3], d, .5)
print(f"   too few: one image at the midpoint of the pair (2 images in all): Det {det([[0,0],[6,0]],[8,3],d,.5)-ref:+.2f}   Repeat+(1-p) {rep([[0,0],[6,0]],[8,3],d,.5)-refr:+.2f}   (a hard rule would give -inf)")
print(f"   same at sigma = 0.005\": Det {det([[0,0],[6,0]],[8,3],d,.005)-det(d,[8,8,3],d,.005):+.1f}")
print("   right count, model pair shifted along its axis by s (both data then nearest to one model image once s > 0.5\"):")
for s in (.3, .45, .55, .7, 1.0):
    x = [[0, -.5 + s], [0, .5 + s], [6, 0]]; print(f"      shift {s:.2f}\": Det {det(x,[8,8,3],d,.5)-ref:+.2f}   Repeat+(1-p) {rep(x,[8,8,3],d,.5)-refr:+.2f}   one-to-one chi2 alone {-s**2/.25:+.2f}")
print("D. bound on the 'truth rejected' statistic for Det: largest possible charge for u unseen images = -u ln(1-pmax):", [round(-u*np.log(1-.99), 2) for u in (1, 2, 3)], "against the rejection threshold 13")
