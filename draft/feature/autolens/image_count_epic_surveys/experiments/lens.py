"""NumPy SIE(+SIS) deflections/Jacobians vectorised over models, plus the batched certified image-plane solve.
Parameter vector: [cy, cx, e1, e2, RE, sy, sx, Rsat]; the satellite is an SIS at a fixed known centre `sat`."""
import numpy as np

def sie(P, y, x):
    """deflection (ay,ax) and Hessian (hyy,hyx,hxx) of the SIE at (N,n) positions."""
    cy, cx, e1, e2, b = [P[:, i, None] for i in range(5)]
    fac = np.minimum(np.hypot(e1, e2), 0.99999); q = (1 - fac) / (1 + fac); phi = 0.5 * np.arctan2(e1, e2)
    q = np.minimum(q, 1 - 1e-7)
    dy, dx = y - cy, x - cx; c, s = np.cos(phi), np.sin(phi)
    xr, yr = c * dx + s * dy, -s * dx + c * dy
    f = np.sqrt(1 - q * q); br = b / (1 + q)          # library: einstein_radius_rescaled = RE_major/(1+q)
    psi = np.sqrt(q * q * xr**2 + yr**2) + 1e-300
    k = 2 * br * q / f
    axr, ayr = k * np.arctan(f * xr / psi), k * np.arctanh(np.clip(f * yr / psi, -1 + 1e-16, 1 - 1e-16))
    ax, ay = c * axr - s * ayr, s * axr + c * ayr
    kap2 = 2 * br * q / psi                            # 2*kappa
    r2 = dx**2 + dy**2 + 1e-300
    return ay, ax, kap2 * dx**2 / r2, -kap2 * dx * dy / r2, kap2 * dy**2 / r2

def lens(P, y, x, sat=None):
    ay, ax, hyy, hyx, hxx = sie(P, y, x)
    if sat is not None:
        b = P[:, 7, None]; dy, dx = y - sat[0], x - sat[1]; r = np.hypot(dy, dx) + 1e-300
        ay = ay + b * dy / r; ax = ax + b * dx / r
        hyy = hyy + b * dx**2 / r**3; hyx = hyx - b * dx * dy / r**3; hxx = hxx + b * dy**2 / r**3
    return y - ay, x - ax, 1 - hyy, -hyx, 1 - hxx      # beta_y, beta_x, A_yy, A_yx, A_xx

def W_of(P, d, sig, sat):
    by, bx, a, b, c = lens(P, d[None, :, 0], d[None, :, 1], sat)
    det = a * c - b * b
    i11, i12, i22 = c / det, -b / det, a / det
    s2 = sig**-2.0
    return by, bx, (i11**2 + i12**2) * s2, (i11 * i12 + i12 * i22) * s2, (i12**2 + i22**2) * s2

def chi2_source(P, d, sig, sat=None):
    by, bx, w11, w12, w22 = W_of(P, d, sig, sat)
    dy, dx = by - P[:, 5, None], bx - P[:, 6, None]
    return (w11 * dy**2 + 2 * w12 * dy * dx + w22 * dx**2).sum(1)

def solved(P, d, sig, sat=None):
    """beta*, chi2 and the marginalisation term of FitPositionsSourceSolved."""
    by, bx, w11, w12, w22 = W_of(P, d, sig, sat)
    A, B, C = w11.sum(1), w12.sum(1), w22.sum(1); det = A * C - B * B
    ry, rx = (w11 * by + w12 * bx).sum(1), (w12 * by + w22 * bx).sum(1)
    sy, sx = (C * ry - B * rx) / det, (A * rx - B * ry) / det
    dy, dx = by - sy[:, None], bx - sx[:, None]
    chi2 = (w11 * dy**2 + 2 * w12 * dy * dx + w22 * dx**2).sum(1)
    return sy, sx, chi2, -0.5 * np.log(det / (2 * np.pi) ** 2)

_F = {}
class Solver:
    """batched CertifiedPointSolver in a +-4" box, |mu|>thr; returns images (N,K,2), mu (N,K), flag (N,)."""
    def __init__(self, two, thr=0.02, half=4.0, B=32, K=10):
        import jax, autolens as al
        self.two, self.B, self.K = two, B, K
        sv = al.CertifiedPointSolver(-half, half, -half, half, magnification_threshold=thr)
        def one(p, sat):
            g = dict(mass=al.mp.Isothermal(centre=(p[0], p[1]), ell_comps=(p[2], p[3]), einstein_radius=p[4]))
            if two: g["sat"] = al.mp.IsothermalSph(centre=(sat[0], sat[1]), einstein_radius=p[7])
            t = al.Tracer(galaxies=[al.Galaxy(redshift=0.5, **g), al.Galaxy(redshift=1.0)])
            r = sv.solve_result(t, (p[5], p[6])); return r.positions, r.magnifications, r.flag
        self.f = jax.jit(jax.vmap(one, in_axes=(0, None)))
    def __call__(self, P, sat=None):
        N = len(P); B = self.B; sat = np.zeros(2) if sat is None else np.asarray(sat, float)
        X, U, F = [], [], []
        for i in range(0, N, B):
            q = P[i:i + B]; n = len(q)
            if n < B: q = np.concatenate([q, np.repeat(q[-1:], B - n, 0)])
            x, u, f = [np.asarray(v)[:n] for v in self.f(q, sat)]
            bad = ~np.isfinite(u); o = np.argsort(np.where(bad, np.inf, -np.abs(u)), axis=1)[:, :self.K]
            X.append(np.take_along_axis(x, o[..., None], 1)); U.append(np.take_along_axis(u, o, 1)); F.append(f)
        X, U, F = map(np.concatenate, (X, U, F))
        ok = np.isfinite(U); X = np.where(ok[..., None], X, np.nan); U = np.where(ok, U, np.nan)
        return X, U, F
