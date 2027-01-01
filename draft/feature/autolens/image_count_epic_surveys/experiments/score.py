"""Vectorised NumPy versions of the point-source position likelihoods. Every function takes images X (N,K,2) and
signed magnifications U (N,K) (NaN rows = no image), data d (n,2) and scalar sigma, and returns log L (N,)
WITHOUT the constant noise normalisation of the class it copies, but always as log prod 1/(2 pi sig^2) exp(-chi2/2)
so that the classes can be compared on one scale."""
import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.special import logsumexp

NOIMG = 1e4
def norm(d, sig): return -len(d) * np.log(2 * np.pi * sig**2)
def D2(X, d): return ((X[:, None, :, :] - d[None, :, None, :]) ** 2).sum(-1)      # (N,n,K), NaN = none

def cut(X, U, t):
    ok = np.abs(U) > t
    return np.where(ok[..., None], X, np.nan), np.where(ok, U, np.nan)

def pair_all(X, U, d, sig):
    D = D2(X, d); m = np.isfinite(U).sum(1)
    with np.errstate(divide="ignore", invalid="ignore"):
        lp = np.where(np.isfinite(D), -0.5 * D / sig**2, -np.inf)
        l = logsumexp(lp, axis=2).sum(1) - len(d) * np.log(np.maximum(m, 1))
    return np.where(m > 0, l, -0.5 * len(d) * (NOIMG / sig) ** 2) + norm(d, sig)

def repeat(X, U, d, sig, policy="magnification_filter", mu_min=0.1):
    D = np.sqrt(D2(X, d)); D = np.where(np.isfinite(D), D, NOIMG); fin = np.isfinite(U)
    chi = (D.min(2) ** 2).sum(1) / sig**2
    if policy != "ignore":
        near = D.argmin(2); matched = np.zeros_like(fin); np.put_along_axis(matched, near, True, axis=1)
        un = fin & ~matched
        if policy == "magnification_filter": un &= np.abs(np.nan_to_num(U)) >= mu_min
        chi = chi + np.where(un, D.min(1) ** 2, 0).sum(1) / sig**2
    return -0.5 * chi + norm(d, sig)

def pair(X, U, d, sig):
    D = np.sqrt(D2(X, d)); out = np.empty(len(X)); fin = np.isfinite(U)
    for k in range(len(X)):
        c = D[k][:, fin[k]]
        if c.shape[1] == 0: out[k] = len(d) * NOIMG**2; continue
        r = c.min(1); a, b = linear_sum_assignment(c); r[a] = c[a, b]; out[k] = (r**2).sum()
    return -0.5 * out / sig**2 + norm(d, sig)

def pdet(U, pmax, mulim, k):
    """p = pmax / (1 + (mulim/|mu|)^k): logistic in ln|mu|, slope k."""
    a = np.abs(np.nan_to_num(U, nan=1e-30)); return pmax / (1 + (mulim / np.maximum(a, 1e-30)) ** k)

def detect(X, U, d, sig, pmax=0.99, mulim=0.5, k=4.0, lam=0.0, eps=1e-3, tail=0.0, broad=0.0, sb=0.5):
    """Sum over partial one-to-one assignments by a recurrence over subsets of the data, in log space.
    unmatched image: 1-p_j; unmatched datum: u_i = lam + eps * N(d_i; nearest image) (eps=0, lam=0: strict)."""
    N, K = U.shape; n = len(d); full = 1 << n
    D = D2(X, d); fin = np.isfinite(U); p = np.where(fin, pdet(U, pmax, mulim, k), 0.0)
    ln = -np.log(2 * np.pi * sig**2)
    with np.errstate(divide="ignore", invalid="ignore"):
        g = np.where(np.isfinite(D), ln - 0.5 * D / sig**2, -np.inf)               # (N,n,K)
        if broad: g = np.logaddexp(np.log1p(-broad) + g, np.where(np.isfinite(D), np.log(broad) - np.log(2 * np.pi * sb**2) - 0.5 * D / sb**2, -np.inf))
        lpN = np.log(p)[:, None, :] + g; l1p = np.log1p(-p)
        F = np.full((N, full), -np.inf); F[:, 0] = 0.0
        for j in range(K):
            G = F + l1p[:, j, None]
            for i in range(n):
                S = np.array([s for s in range(full) if s >> i & 1]); G[:, S] = np.logaddexp(G[:, S], F[:, S ^ (1 << i)] + lpN[:, i, j, None])
            F = np.where(fin[:, j, None], G, F)
        dn = np.where(np.isfinite(D), D, NOIMG**2).min(2)
        ll = np.log(lam) - (np.log1p(dn / tail**2) if tail else 0.0)                 # tail>0: spurious density falls as 1/(1+(dist/tail)^2)
        u = np.logaddexp(ll, np.log(eps) + ln - 0.5 * dn / sig**2)        # (N,n)
        tot = np.full(N, -np.inf)
        for s in range(full):
            un = [i for i in range(n) if not s >> i & 1]
            tot = np.logaddexp(tot, F[:, s] + (u[:, un].sum(1) if un else 0.0))
    return tot

def detect_brute(x, u, d, sig, pmax, mulim, k, lam, eps):
    """literal sum over partial matchings, one model, linear space."""
    import itertools
    ok = np.isfinite(u); x, u = x[ok], u[ok]; p = pdet(u, pmax, mulim, k); n, m = len(d), len(u)
    N = np.exp(-0.5 * ((d[:, None] - x[None]) ** 2).sum(-1) / sig**2) / (2 * np.pi * sig**2) if m else np.zeros((n, 0))
    un = lam + eps * (N.max(1) if m else np.exp(-0.5*NOIMG**2/sig**2)*np.ones(n)); tot = 0.0; cnt = 0
    for a in itertools.product(range(-1, m), repeat=n):                             # a[i] = image of datum i, -1 none
        used = [j for j in a if j >= 0]
        if len(set(used)) < len(used): continue
        cnt += 1; w = 1.0
        for i, j in enumerate(a): w *= un[i] if j < 0 else p[j] * N[i, j]
        for j in range(m):
            if j not in used: w *= 1 - p[j]
        tot += w
    return np.log(tot) if tot > 0 else -np.inf, cnt

# ---- the menu scored in every experiment: name -> f(X,U,d,sig).  X,U hold every image with |mu|>0.02.
def menu():
    c = lambda f, t, **kw: (lambda X, U, d, s: f(*cut(X, U, t), d, s, **kw))
    M = {"PairAll": c(pair_all, 0.1), "PairAll_t0.02": c(pair_all, 0.02), "PairAll_t0.5": c(pair_all, 0.5),
         "Repeat_magfilter": c(repeat, 0.1), "Repeat_magfilter_mu0.5": c(repeat, 0.02, mu_min=0.5),
         "Repeat_penalize": c(repeat, 0.1, policy="penalize"), "Repeat_penalize_t0.02": c(repeat, 0.02, policy="penalize"),
         "Repeat_ignore": c(repeat, 0.1, policy="ignore"), "Pair_hungarian": c(pair, 0.1)}
    b = dict(pmax=0.99, mulim=0.5, k=4.0, lam=0.0, eps=1e-3)
    D = lambda **kw: c(detect, 0.02, **{**b, **kw})
    M["Det"] = D()
    for v in (0.9, 0.999): M[f"Det_pmax{v}"] = D(pmax=v)
    for v in (0.1, 1.0): M[f"Det_mulim{v}"] = D(mulim=v)
    for v in (2.0, 8.0): M[f"Det_k{v:g}"] = D(k=v)
    for v in (1e-3, 1e-2): M[f"Det_lam{v:g}"] = D(lam=v)
    M["Det_pmax0.9_lam0.01"] = D(pmax=0.9, lam=1e-2)
    M["Det_pmax0.999_lam0.001"] = D(pmax=0.999, lam=1e-3)
    KAP = 0.01 / 64                                              # Lambda=0.01 spurious points spread over the 8"x8" solver box
    M["Det_kappa"] = D(lam=KAP, eps=0.0); M["Det_kappa_broad"] = D(lam=KAP, eps=0.0, broad=0.05)
    M["Det_broad"] = D(broad=0.05); M["Det_tail"] = D(lam=1e-3, eps=0.0, tail=0.1); M["Det_strict"] = D(eps=0.0)
    return M
