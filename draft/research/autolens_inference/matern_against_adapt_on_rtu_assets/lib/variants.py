"""Trial variants of a smooth Delaunay likelihood, chosen with the environment variable VARIANT (JSON).

    ring   : f     the zeroed edge points are put in the source plane, on an ellipse f times as large as the smallest one
                   (with a smooth maximum) which contains every traced ray and mesh point. 0 or missing: as they are.
    reg    : "split" (default), "stiff" (the penalty on the gradient of the linear source: Voronoi edge / distance,
             no split crosses) or "matern" (MaternAdaptKernel, with `scale` fixed or "free")
    clip   : true  Voronoi cells cut off at the hull (split_areas must be "voronoi")
    interp : "sibson" (default) or "hold" (see hold.py)
"""
import json, os, numpy as np, jax, jax.numpy as jnp, autofit as af, autolens as al, autoarray as aa
from autoarray.inversion.mesh.interpolator import sibson, delaunay as dl
from autoarray.inversion.regularization.adapt_split import AdaptSplit

VARIANT = json.loads(os.environ.get('VARIANT', '{}'))
VLABEL = ''.join('+' + k + str(v) for k, v in VARIANT.items())
EDGE = 30
POWER = 32

def ring_from(points, inner, factor, edge=EDGE):
    """`edge` points on an ellipse which contains `points`, with the shape of the scatter of `inner`. It moves smoothly:
    centre and shape are a mean and a covariance, and the largest radius is a power mean."""
    c = jnp.mean(inner, axis=0); d = inner - c; S = d.T @ d / inner.shape[0]
    s = jnp.sqrt(S[0, 0] * S[1, 1] - S[0, 1] ** 2); root = (S + s * jnp.eye(2)) / jnp.sqrt(S[0, 0] + S[1, 1] + 2 * s)  # sqrt of a 2x2 matrix
    q = jnp.sum(((points - c) @ jnp.linalg.inv(root)) ** 2, axis=1); m = jax.lax.stop_gradient(jnp.max(q))
    r = jnp.sqrt(m) * jnp.sum((q / m) ** POWER) ** (0.5 / POWER)     # at least the largest radius
    t = 2 * np.pi * np.arange(edge) / edge; spoke = np.stack([np.sin(t), np.cos(t)], axis=1)
    return c + factor * r / np.cos(np.pi / edge) * (spoke @ root.T), r / jnp.sqrt(m)

class RingDelaunayNN(al.mesh.DelaunayNN):
    def interpolator_from(self, *args, **kwargs):
        i = super().interpolator_from(*args, **kwargs)
        inner = i.mesh_grid.array[:-EDGE]; rays = i.data_grid.over_sampled.array
        ring, _ = ring_from(jnp.concatenate([rays, inner]), inner, VARIANT['ring'])
        return self.interpolator_cls(mesh=self, data_grid=i.data_grid, adapt_data=i.adapt_data, xp=jnp,
            mesh_grid=aa.Grid2DIrregular(values=jnp.concatenate([inner, ring]), xp=jnp))

if VARIANT.get('ring'):
    # The crosses of the ring points themselves: their area jumps when a triangle on the hull swaps, so they get the
    # square of the spacing of the ring instead.
    split_areas_from = sibson.split_areas_from
    def with_ring(points, *args, **kwargs):
        a = split_areas_from(points, *args, **kwargs); p = points[-EDGE:]
        return a.at[-EDGE:].set(jnp.sum((p - jnp.roll(p, 1, axis=0)) ** 2, axis=1))
    sibson.split_areas_from = with_ring

if VARIANT.get('reg','split') != 'split': sibson.split_points_from = lambda points, area_weights, xp=np: points[:0]  # no crosses

def stiffness_from(points, weights):
    """H of sum_edges (length of the Voronoi edge / distance) * mean(weights^2) / 2 * (s_i - s_j)^2, which is half the
    integral of |grad s|^2 for the linear source, as the split crosses are where the mesh is even. The weight of an edge
    is zero when it is swapped, so H does not jump."""
    s, _, _ = dl._jax_delaunay_tables(points); valid = s[:, 0] >= 0; s = jnp.where(s < 0, 0, s); P = points[s]; w2 = weights ** 2
    area2 = jnp.abs((P[:, 1, 0] - P[:, 0, 0]) * (P[:, 2, 1] - P[:, 0, 1]) - (P[:, 1, 1] - P[:, 0, 1]) * (P[:, 2, 0] - P[:, 0, 0]))
    ok = valid & (area2 > 0); area2 = jnp.where(ok, area2, 1.0); H = jnp.zeros((points.shape[0],) * 2)
    for k in range(3):
        a, b = (k + 1) % 3, (k + 2) % 3; i, j = s[:, a], s[:, b]
        cot = jnp.sum((P[:, a] - P[:, k]) * (P[:, b] - P[:, k]), axis=1) / area2
        h = jnp.where(ok, 0.5 * cot * 0.5 * (w2[i] + w2[j]) / 2, 0.0)
        H = H.at[i, i].add(h).at[j, j].add(h).at[i, j].add(-h).at[j, i].add(-h)
    return H

class Stiff(AdaptSplit):
    def regularization_matrix_from(self, linear_obj, xp=np):
        w = self.regularization_weights_from(linear_obj=linear_obj, xp=xp)
        return stiffness_from(linear_obj.interpolator.mesh_grid_xy, w)

def mesh_cls(name):
    return RingDelaunayNN if VARIANT.get('ring') else getattr(al.mesh, name)

def regularization(o, smooth):
    kind = VARIANT.get('reg', 'split')
    if kind == 'matern':
        r = af.Model(al.reg.MaternAdaptKernel, smooth_counts=smooth); r.nu = VARIANT.get('nu', 0.5)
        r.scale = VARIANT['scale']
    else: r = af.Model(Stiff if kind == 'stiff' else al.reg.AdaptSplit, smooth_counts=smooth)
    for k in ('inner_coefficient', 'outer_coefficient', 'signal_scale'): setattr(r, k, getattr(o, k))
    return r

# The direction and shape of the split crosses: "turn45" turns them all by 45 degrees, "local" stretches each along the
# directions in which its neighbours are far away, at the same area. Neither uses the triangles.
if VARIANT.get('cross'):
    def turned_points_from(points, area_weights, xp=np):
        if VARIANT['cross'] == 'turn45': M = jnp.broadcast_to(jnp.array([[1., 1.], [-1., 1.]]) / jnp.sqrt(2.), (points.shape[0], 2, 2))
        else:
            d = points[None] - points[:, None]; q = jnp.sum(d ** 2, -1); w = jnp.where(q > 0, 1 / jnp.where(q > 0, q, 1.) ** 3, 0.)
            S = jnp.einsum('ij,ija,ijb->iab', w, d, d); inv = jnp.stack([jnp.stack([S[:, 1, 1], -S[:, 0, 1]], -1), jnp.stack([-S[:, 0, 1], S[:, 0, 0]], -1)], -1)
            s = jnp.sqrt(S[:, 0, 0] * S[:, 1, 1] - S[:, 0, 1] ** 2); R = inv + s[:, None, None] * jnp.eye(2)      # square root of a 2x2 matrix
            M = R / jnp.sqrt(jnp.linalg.det(R))[:, None, None]
        a = area_weights[:, None] * M[:, 0]; b = area_weights[:, None] * M[:, 1]
        return jnp.stack([points + a, points - a, points + b, points - b], axis=1).reshape((-1, 2))
    sibson.split_points_from = turned_points_from

# "power": p > 1. The natural-neighbour weights have a cone at every mesh point: the slope jumps when a ray crosses one. The weights to the
# power p, divided by their sum, have no slope there. They no longer reproduce a sloping plane exactly between the points.
if VARIANT.get('power'):
    jax_delaunay_nn = sibson.jax_delaunay_nn
    def powered(w):
        ok = w > 0; t = jnp.where(ok, jnp.where(ok, w, 1.0) ** VARIANT['power'], 0.0); s = jnp.sum(t, axis=1, keepdims=True); return t / jnp.where(s > 0, s, 1.0)
    def with_power(*args, **kwargs):
        o = list(jax_delaunay_nn(*args, **kwargs)); o[4], o[8] = powered(o[4]), powered(o[8]); return tuple(o)
    sibson.jax_delaunay_nn = with_power

# "nodal": p. The source near mesh point i is taken as s_i + g_i.(x - x_i), and these planes are blended with the natural-neighbour weights to the
# power p (Shepard's method with linear nodal functions). g_i is a least-squares slope over all the other mesh points with weights
# (A / (A + distance^2))^3, where A is such that these weights add up to `wide`
# (6 neighbours): mesh points of different images can nearly coincide, and any scale from the nearest points then collapses. So
# there is no choice of neighbours which could jump. No kink at the mesh points, and a sloping plane is kept exactly. Only the image uses it: the
# regularization and the signals keep the usual weights. The matrix is full, so it needs the inversion without the sparse operator (DENSE=1).
def scale_from(q, k):
    f = lambda A: jnp.sum((A[:, None] / (A[:, None] + q)) ** 3, 1) - 1.0 - k      # less the point itself
    p = jax.lax.stop_gradient(q); g = lambda A: jnp.sum((A[:, None] / (A[:, None] + p)) ** 3, 1) - 1.0 - k
    lo, hi = jnp.full(q.shape[0], -30.0), jnp.full(q.shape[0], 10.0)
    for _ in range(45): m = (lo + hi) / 2; up = g(jnp.exp(m)) < 0; lo, hi = jnp.where(up, m, lo), jnp.where(up, hi, m)
    A = jax.lax.stop_gradient(jnp.exp((lo + hi) / 2)); return A - f(A) / jnp.sum(3 * (A[:, None] / (A[:, None] + p)) ** 2 * p / (A[:, None] + p) ** 2, 1)      # a Newton step, which has the right gradient
def slopes_from(P):
    d = P[None] - P[:, None]; q = jnp.sum(d ** 2, -1); n = P.shape[0]; o = q + jnp.eye(n); A = scale_from(q, VARIANT.get('wide', 6.0))[:, None]; v = jnp.where(jnp.eye(n) > 0, 0.0, (A / (A + q)) ** 3)
    S = jnp.einsum('ij,ija,ijb->iab', v, d, d); B = jnp.einsum('iab,ij,ijb->aij', jnp.linalg.inv(S), v, d)
    return B - jnp.eye(n)[None] * jnp.sum(B, axis=2)[:, :, None]       # [axis, i, j]: slope at i for a unit value at j
if VARIANT.get('nodal'):
    from autoarray.inversion.mappers import abstract as mapper_abstract, mapper_util
    def nodal_matrix(self):
        P = jnp.asarray(self.interpolator.mesh_grid_xy); I = self.pix_indexes_for_sub_slim_index; w = self.pix_weights_for_sub_slim_index
        i = jnp.where(I < 0, 0, I); w = jnp.where(I < 0, 0.0, w); x = jnp.einsum('qk,qka->qa', w, P[i])        # the ray, or its nearest point on the hull
        ok = w > 0; f = jnp.where(ok, jnp.where(ok, w, 1.0) ** VARIANT['nodal'], 0.0); f = f / jnp.sum(f, axis=1, keepdims=True)
        def M(weights): return mapper_util.mapping_matrix_from(pix_indexes_for_sub_slim_index=I, pix_size_for_sub_slim_index=self.pix_sizes_for_sub_slim_index, pix_weights_for_sub_slim_index=weights,
            pixels=self.pixels, total_mask_pixels=self.over_sampler.mask.pixels_in_mask, slim_index_for_sub_slim_index=self.slim_index_for_sub_slim_index, sub_fraction=self.over_sampler.sub_fraction.array, use_mixed_precision=False, xp=jnp)
        G = slopes_from(P); return M(f) + sum(M(f * (x[:, None, a] - P[i][:, :, a])) @ G[a] for a in (0, 1))
    mapper_abstract.Mapper.mapping_matrix = property(nodal_matrix)
