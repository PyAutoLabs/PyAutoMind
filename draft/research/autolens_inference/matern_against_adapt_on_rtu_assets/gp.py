"""Exact ln evidence: data ~ N(0, B K B^T + noise), K the Matern 5/2 kernel averaged over the rays of each pair of pixels. In the coordinates and with the amplitude of `sine.py`."""
import numpy as np, jax, jax.numpy as jnp, sine as S
@jax.jit
def pixel_kernel(u, amp, length, n_q=None):
    def row(x):
        r = jnp.sqrt(jnp.sum((x[0][:, None] - u.reshape(-1, 2)[None]) ** 2, -1) + 1e-18) * 5 ** .5 / length
        return jnp.mean((x[1][:, None] * amp.reshape(-1)[None] * (1 + r + r * r / 3) * jnp.exp(-r)).reshape(x[1].shape[0], amp.shape[0], amp.shape[1]), axis=(0, 2))
    return jax.lax.map(row, (u, amp), batch_size=32)
def gp_lnev(a, instance, kernel=pixel_kernel):
    fit = a.fit_from(instance); inv = fit.inversion; mp = inv.linear_obj_list[0]; u, A, n, q = S.rays_of(mp); reg = mp.regularization; amp = S.amplitude(u, A, reg)
    K = kernel(u.reshape(n, q, 2), amp.reshape(n, q), reg.length); psf = lambda X: np.asarray(fit.dataset.psf.convolved_mapping_matrix_from(mapping_matrix=X, mask=fit.dataset.mask, xp=jnp))
    s = np.asarray(fit.dataset.noise_map.array); y = np.asarray(fit.dataset.data.array); C = psf(psf(K).T); C = (C + C.T) / 2 + np.diag(s ** 2); L = np.linalg.cholesky(C); t = np.linalg.solve(L, y)
    return float(-.5 * t @ t - np.log(np.diag(L)).sum() - .5 * n * np.log(2 * np.pi))
