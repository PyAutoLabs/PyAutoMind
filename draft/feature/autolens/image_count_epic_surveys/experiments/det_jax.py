"""JAX version of the detection likelihood (log space, padding-safe, fixed shape)."""
import jax, jax.numpy as jnp, numpy as np
from jax import lax
def detect(pos, mu, d, sig, pmax=0.99, mulim=0.5, k=4.0, lam=0.0, eps=1e-3, pack=0, broad=0.0, sb=0.5):
    n = d.shape[0]; full = 1 << n; ok = jnp.isfinite(mu) & jnp.isfinite(pos).all(1)
    if pack:                                                   # keep the `pack` brightest images
        o = lax.stop_gradient(lax.top_k(jnp.where(ok, jnp.abs(jnp.where(ok, mu, 0.)), -1.), pack)[1]); pos, mu, ok = pos[o], mu[o], ok[o]
    x = jnp.where(ok[:, None], pos, 0.); m = jnp.where(ok, jnp.abs(jnp.where(ok, mu, 1.)), 1.)
    t = k * (jnp.log(m) - jnp.log(mulim)); lp = jnp.log(pmax) - jax.nn.softplus(-t); l1p = jnp.log1p(-pmax * jax.nn.sigmoid(t))
    D = ((d[:, None] - x[None]) ** 2).sum(-1); g = -jnp.log(2 * jnp.pi * sig**2) - .5 * D / sig**2        # (n,M)
    if broad: g = jnp.logaddexp(jnp.log1p(-broad) + g, jnp.log(broad) - jnp.log(2 * jnp.pi * sb**2) - .5 * D / sb**2)
    BIG = -1e30; w = lp[None] + g
    idx = np.array([[s ^ (1 << i) if s >> i & 1 else s for i in range(n)] for s in range(full)]); has = np.array([[bool(s >> i & 1) for i in range(n)] for s in range(full)])
    def step(F, a):
        wj, lj, okj = a
        T = jnp.concatenate([(F + lj)[:, None], jnp.where(has, F[idx] + wj[None], BIG)], 1)               # (2^n, n+1)
        return jnp.where(okj, jax.nn.logsumexp(T, axis=1), F), None
    F, _ = lax.scan(step, jnp.full(full, BIG).at[0].set(0.), (w.T, l1p, ok))
    dn = jnp.min(jnp.where(ok[None], D, 1e8), axis=1); u = jnp.log(eps) - jnp.log(2 * jnp.pi * sig**2) - .5 * dn / sig**2 if eps else jnp.full(n, BIG)
    if lam: u = jnp.logaddexp(u, jnp.log(lam))
    return jax.nn.logsumexp(F + jnp.where(has, 0., u[None]).sum(1))
