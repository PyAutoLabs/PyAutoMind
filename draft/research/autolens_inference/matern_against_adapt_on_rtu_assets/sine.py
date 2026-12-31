"""A Gaussian-process source in RTU's coordinates. SINE=<m>: m x m sine functions."""
import os, numpy as np, jax, jax.numpy as jnp, autolens as al
from autoarray.inversion.mesh.interpolator import rectangular as R
from autoarray.inversion.mappers import abstract as MA
from autoarray.inversion.regularization.zeroth import Zeroth
WARP, C, WIDTH = 20, float(os.environ.get('BOX', '.1')), .7

class Sine(Zeroth):
    def __init__(self, inner_coefficient=1.0, outer_coefficient=1.0, signal_scale=1.0, length=.1):
        super().__init__(coefficient=1.0); self.inner_coefficient, self.outer_coefficient, self.signal_scale, self.length = inner_coefficient, outer_coefficient, signal_scale, length

def unit_square(data_grid, over, weight_map):
    mu = data_grid.mean(axis=0); s = data_grid.std(axis=0).min()
    f, _ = R._transforms_from((data_grid - mu) / s, mesh_pixels=WARP, mesh_weight_map=weight_map, bandwidth=R.KERNEL_CDF_DEFAULT_BANDWIDTH, n_knots=R.KERNEL_CDF_DEFAULT_KNOTS, transform='kernel', xp=jnp)
    return f((over - mu) / s)

def amplitude(u, adapt, reg):
    """a(u) at every ray; `adapt` is the adapt image at every ray."""
    n = WARP; h = WIDTH / n; c = (jnp.arange(n) + .5) / n; G = [jnp.exp(-.5 * ((u[:, k, None] - c) / h) ** 2) for k in (0, 1)]      # (rays, n)
    num = (G[0] * adapt[:, None]).T @ G[1]; den = G[0].T @ G[1]; at = lambda S: jnp.sum((G[0] @ S) * G[1], axis=1)
    lattice = jnp.maximum(num, 0) / (den + 1e-6); norm = jnp.sum(lattice ** 20) ** .05
    s = jnp.clip(at(num) / (at(den) + 1e-6), 1e-12, None) / norm; s = s ** reg.signal_scale
    return 1.0 / (reg.inner_coefficient * s + reg.outer_coefficient * (1 - s)) ** 2

def sines(u, m, length):
    """(rays, m) for each axis, and the square root of the prior variance (m, m)."""
    L = 1 + 2 * C; j = jnp.arange(1, m + 1); P = [jnp.sqrt(2 / L) * jnp.sin(jnp.pi * j * (u[:, k, None] + C) / L) for k in (0, 1)]
    w = (jnp.pi * j / L) ** 2; w2 = w[:, None] + w[None]; nu = 2.5
    return P, jnp.sqrt(4 * jnp.pi * nu * (2 * nu / length ** 2) ** nu / (2 * nu / length ** 2 + w2) ** (nu + 1))

def rays_of(mapper):
    i = mapper.interpolator; g = i.data_grid; n = g.shape[0]; over = jnp.asarray(g.over_sampled.array); q = over.shape[0] // n
    return unit_square(jnp.asarray(g.array), over, i.mesh_weight_map), jnp.repeat(jnp.asarray(mapper.adapt_data.array), q), n, q

def matrix(self):
    m = round(self.pixels ** .5); u, A, n, q = rays_of(self); reg = self.regularization; P, s = sines(u, m, reg.length)
    X = (P[0] * amplitude(u, A, reg)[:, None]).reshape(n, q, m); Y = P[1].reshape(n, q, m)      # the same number of rays in every pixel
    return (jnp.einsum('pqa,pqb->pab', X, Y) / q * s).reshape(n, m * m)
def hat_matrix(self):
    m = round(self.pixels ** .5); u, A, n, q = rays_of(self); reg = self.regularization; x = u * (m - 1); W = []
    for k in (0, 1): i = jnp.clip(jnp.floor(x[:, k]), 0, m - 2); t = x[:, k] - i; W.append(jax.nn.one_hot(i.astype(int), m) * (1 - t)[:, None] + jax.nn.one_hot(i.astype(int) + 1, m) * t[:, None])
    F = jnp.einsum('pqa,pqb->pab', (W[0] * amplitude(u, A, reg)[:, None]).reshape(n, q, m), W[1].reshape(n, q, m)).reshape(n, m * m) / q
    y = np.arange(m) / (m - 1); Z = np.stack(np.meshgrid(y, y, indexing='ij'), -1).reshape(-1, 2); r = np.sqrt(((Z[:, None] - Z[None]) ** 2).sum(-1) + 1e-18) * 5 ** .5 / reg.length
    return F @ jnp.linalg.cholesky((1 + r + r * r / 3) * jnp.exp(-r) + 1e-8 * jnp.eye(m * m))
if os.environ.get('SINE'):
    MA.Mapper.mapping_matrix = property(hat_matrix if os.environ.get('HAT') else matrix)
