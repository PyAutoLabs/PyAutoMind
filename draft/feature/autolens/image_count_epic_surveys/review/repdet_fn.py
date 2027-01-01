"""The report's step 5, which it says was not run: PairRepeat with unmatched images charged -ln(1-p_j) instead of (d/sigma)^2.
Scored on the report's own particles, same summary as analyse.py."""
import sys, glob, numpy as np, score, collections, warnings
warnings.filterwarnings("ignore")
def repeat_det(X, U, d, sig, thr=0.02, pmax=.99, mulim=.5, k=4.):
    X, U = score.cut(X, U, thr); D = np.sqrt(score.D2(X, d)); D = np.where(np.isfinite(D), D, score.NOIMG); fin = np.isfinite(U)
    chi = (D.min(2)**2).sum(1)/sig**2; near = D.argmin(2); matched = np.zeros_like(fin); np.put_along_axis(matched, near, True, axis=1)
    un = fin & ~matched; p = np.where(fin, score.pdet(U, pmax, mulim, k), 0.)
    shared = np.array([len(set(r)) < len(r) for r in near]) & (fin.sum(1) >= len(d))      # two data share one nearest image although the model has enough images
    return -.5*chi + score.norm(d, sig) + np.where(un, np.log1p(-p), 0).sum(1), shared
