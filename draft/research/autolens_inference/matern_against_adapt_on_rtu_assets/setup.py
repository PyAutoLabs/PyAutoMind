"""vg(z) of an arm. SINE=<m>, or RTU as in the library; FREE=1 without the positive-only solver (always so with SINE); NOEDGE=1 positive, edges not zeroed."""
import os, common; SEED_ = os.environ.get('SEED'); common.SEED = int(SEED_) if SEED_ else common.SEED
HOLD = os.environ.get('HOLD'); KEEP = {}; NSCALE = os.environ.get('NSCALE'); BLOCK = os.environ.get('BLOCK')
if NSCALE:                # the noise map times a number
    import numpy as np, autolens as al; _dataset0 = common.dataset
    def _scaled():
        d, c = _dataset0(); return al.Imaging(data=d.data, noise_map=al.Array2D(values=np.asarray(d.noise_map.array) * float(NSCALE), mask=d.mask), psf=d.psf).apply_over_sampling(over_sample_size_pixelization=2), c
    common.dataset = _scaled
if HOLD is not None:      # one third of the pixels gets no weight, to be predicted
    import numpy as np, autolens as al; _dataset = common.dataset
    def _held():
        d, c = _dataset(); n = np.asarray(d.noise_map.array); h = np.random.default_rng(5).integers(0, 3, len(n))
        if BLOCK: y, x = np.nonzero(~np.asarray(d.mask.array).astype(bool)); T = np.random.default_rng(int(os.environ.get('TILE') or 6)).integers(0, 3, (100, 100)); h = T[y // int(BLOCK), x // int(BLOCK)]
        h = h == int(HOLD); KEEP.update(held=h, noise=n)
        x = al.Imaging(data=d.data, noise_map=al.Array2D(values=np.where(h, n * 1e4, n), mask=d.mask), psf=d.psf); return x.apply_over_sampling(over_sample_size_pixelization=2), c
    common.dataset = _held
ADAPT = os.environ.get('ADAPT')
if ADAPT:                 # another adapt image
    import numpy as np, autolens as al; _dataset2 = common.dataset
    def _other():
        d, c = _dataset2(); return d, al.Array2D(values=np.maximum(np.load(ADAPT + '.npy'), 0), mask=d.mask)
    common.dataset = _other
LAT = 1.9; import sine as S; from dcommon import *; m_ = int(os.environ.get('SINE') or 0); NU = float(os.environ.get('MATERN') or 0); FREE = bool(os.environ.get('FREE') or m_); NOEDGE = bool(os.environ.get('NOEDGE'))
Q = os.path.dirname(os.path.abspath(__file__)) + '/start/'; T_ = '' if LENS == 1 else f'_L{LENS}'; Z0 = np.array(json.load(open(Q + f'quality_RTU_smooth{T_}.json'))['z']) if LENS < 4 else np.array([.03, 2., -4.4, 0, 0, 0, 0, 0])
if NU:      # the library's Matern regularization on RTU, distances on the lattice
    _model = model
    def model(smooth, free_reg=True, mesh=20):
        M = _model(smooth, free_reg, mesh); o = M.galaxies.source.pixelization.regularization; r = af.Model(al.reg.MaternAdaptKernel, smooth_counts=True); r.nu = NU; r.scale = af.LogUniformPrior(LAT * .02, LAT * 2.0)
        for k in ('inner_coefficient', 'outer_coefficient', 'signal_scale'): setattr(r, k, getattr(o, k))
        M.galaxies.source.pixelization.regularization = r; return M
    import gcommon; gcommon.model = model
if m_:
    e = d.apply_over_sampling(over_sample_size_pixelization=SUB); a = al.AnalysisImaging(dataset=e, adapt_images=al.AdaptImages(galaxy_name_image_dict={"('galaxies', 'source')": clean}), use_jax=True); M = model(True, mesh=m_)
    r = af.Model(S.Sine); r.inner_coefficient = af.LogUniformPrior(1e-3, 1e2); r.outer_coefficient = af.LogUniformPrior(1e-3, 1e2); r.signal_scale = af.UniformPrior(0.0, 1.0); r.length = af.LogUniformPrior(.02, 2.0)
    M.galaxies.source.pixelization.regularization = r; names = [p[-1] for p in M.paths]; lo, hi = (np.array([float(x) for x in M.vector_from_unit_vector([q] * M.prior_count)]) for q in (0., 1.)); lg = np.array(['coefficient' in n or n == 'length' for n in names])
    A_ = np.where(lg, np.log10(np.where(lg, lo, 1)), lo); B_ = np.where(lg, np.log10(np.where(lg, hi, 1)), hi)
    def phys(u): x = A_ + (B_ - A_) * u; return jnp.where(lg, 10.0 ** jnp.where(lg, x, 0.0), x)
    def ll(u): return a.log_likelihood_function(M.instance_from_vector(vector=phys(u), xp=jnp))
else: ll, phys, names, _ = dbuild('RTU', True); a, M = build.a, build.m
if FREE: a.settings = al.Settings(use_positive_only_solver=False)
if NOEDGE: a.settings = al.Settings(use_positive_only_solver=True, use_edge_zeroed_pixels=False)
ARM = (('hat' if os.environ.get('HAT') else 'sine') + str(m_) if m_ else ('rtu' if not NU else f'matern{NU:g}') + '_free' * FREE + '_noedge' * NOEDGE) + T_ + ('' if POINTS == 400 else f'_n{POINTS}_s{SUB}') + (f'_seed{SEED_}' if SEED_ else '') + (f'_x{NSCALE}' if NSCALE else '') + (f'_hold{HOLD}' + ('b' + (os.environ.get('TILE') or '') if BLOCK else '') if HOLD is not None else ''); ARM = ARM.replace('_L4', '_L4' + (ADAPT or '')).replace('_L5', '_L5' + (ADAPT or '')); LENSPAR = [i for i, n in enumerate(names) if n in ('einstein_radius', 'ell_comps_0', 'ell_comps_1', 'gamma_1', 'gamma_2')]
lp = lambda z: ll(jax.nn.sigmoid(z)) + jnp.sum(jax.nn.log_sigmoid(z) + jax.nn.log_sigmoid(-z)); g = jax.jit(jax.value_and_grad(lp))
def vg(z): v, w = g(jnp.asarray(z)); return float(v), np.asarray(w)
def inst(z): return M.instance_from_vector(vector=phys(jax.nn.sigmoid(jnp.asarray(z))), xp=jnp)
