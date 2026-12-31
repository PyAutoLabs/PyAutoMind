import os, numpy as np, autofit as af, autolens as al
LENS = int(os.environ.get('LENS', 1))   # 1: the lens of 2026-12-28. 2: another mass, source and noise. 3: HST resolution
TRUTH=dict(einstein_radius=1.2,ell_comps=(0.08,-0.05),centre=(0.0,0.0)); SHEAR=(0.03,-0.02)
if LENS == 2: TRUTH=dict(einstein_radius=1.17,ell_comps=(-0.02,-0.12),centre=(0.0,0.0)); SHEAR=(-0.02,-0.05)
if LENS == 3: TRUTH=dict(einstein_radius=1.22,ell_comps=(0.12,0.02),centre=(0.0,0.0)); SHEAR=(0.05,0.01)
PIX, SIG, TIME, SEED = {1: (0.1, 0.075, 300.0, 1), 2: (0.1, 0.075, 90.0, 2), 3: (0.05, 0.04, 600.0, 3)}.get(LENS, (None,) * 4)
# 4 and 5: real lenses from autolens_workspace, without the lens light, which real1.py fits. real2.py makes the adapt image.
REAL = {4: ('cosmos_web_ring', .06), 5: ('slacs1430+4105', .05)}
if LENS in REAL:
    HERE = os.path.dirname(os.path.abspath(__file__)); Z1 = np.load(f'{HERE}/real{LENS}.npz'); Z2 = np.load(f'{HERE}/adapt{LENS}.npz') if os.path.exists(f'{HERE}/adapt{LENS}.npz') else None
    V = [float(x) for x in (Z1['vector'][-7:] if Z2 is None else Z2['mass'])]; TRUTH = dict(einstein_radius=V[2], ell_comps=(V[3], V[4]), centre=(V[0], V[1])); SHEAR = (V[5], V[6])
def source():
    s=al.lp.Sersic
    if LENS == 2: return al.Galaxy(redshift=1.0,
        a=s(centre=(-0.15,0.05),ell_comps=(-0.3,0.2),intensity=1.0,effective_radius=0.2,sersic_index=1.0),
        b=s(centre=(-0.05,-0.1),ell_comps=(0.1,0.0),intensity=2.0,effective_radius=0.06,sersic_index=2.0))
    if LENS == 3: return al.Galaxy(redshift=1.0,
        a=s(centre=(0.03,-0.08),ell_comps=(0.2,-0.2),intensity=0.8,effective_radius=0.15,sersic_index=1.2),
        b=s(centre=(0.16,0.0),ell_comps=(0.0,0.0),intensity=1.0,effective_radius=0.04,sersic_index=1.0),
        c=s(centre=(-0.08,-0.14),ell_comps=(0.0,0.1),intensity=1.0,effective_radius=0.03,sersic_index=1.0))
    return al.Galaxy(redshift=1.0,
        a=s(centre=(0.06,0.10),ell_comps=(0.15,0.1),intensity=1.2,effective_radius=0.12,sersic_index=1.5),
        b=s(centre=(-0.12,0.02),ell_comps=(0.0,0.2),intensity=1.0,effective_radius=0.05,sersic_index=1.0))
def real_dataset():
    name, pix = REAL[LENS]; R = os.path.join(os.environ['WORKSPACE'], f'dataset/imaging/{name}/')
    d = al.Imaging.from_fits(data_path=R + 'data.fits', psf_path=R + 'psf.fits', noise_map_path=R + 'noise_map.fits', pixel_scales=pix)
    mask = al.Mask2D(mask=Z1['mask'], pixel_scales=pix); d = d.apply_mask(mask=mask); clean = al.Array2D(values=np.maximum(Z1['source'] if Z2 is None else Z2['source'], 0), mask=mask)
    d = al.Imaging(data=al.Array2D(values=np.asarray(d.data.array) - Z1['lens'], mask=mask), noise_map=d.noise_map, psf=d.psf)
    return d.apply_over_sampling(over_sample_size_pixelization=2), clean
def dataset():
    if LENS in REAL: return real_dataset()
    grid=al.Grid2D.uniform(shape_native=(int(6/PIX),)*2,pixel_scales=PIX,over_sample_size=8)
    psf=al.Convolver.from_gaussian(shape_native=(11,11),sigma=SIG,pixel_scales=PIX,normalize=True)
    lens=al.Galaxy(redshift=0.5,mass=al.mp.Isothermal(**TRUTH),shear=al.mp.ExternalShear(gamma_1=SHEAR[0],gamma_2=SHEAR[1]))
    tr=al.Tracer(galaxies=[lens,source()])
    sim=al.SimulatorImaging(exposure_time=TIME,psf=psf,background_sky_level=1.0,add_poisson_noise_to_data=True,noise_seed=SEED)
    d=sim.via_tracer_from(tracer=tr,grid=grid)
    mask=al.Mask2D.circular(shape_native=d.shape_native,pixel_scales=PIX,radius=2.2)
    d=d.apply_mask(mask=mask).apply_over_sampling(over_sample_size_pixelization=2)
    clean=tr.image_2d_from(grid=d.grids.lp) if False else tr.blurred_image_2d_from(grid=d.grids.lp,psf=d.psf,blurring_grid=d.grids.blurring)
    return d,clean
def model(smooth,free_reg=True,mesh=20):
    kw=dict(smooth_counts=True) if smooth else {}
    reg=af.Model(al.reg.Adapt,**kw)
    reg.inner_coefficient=af.LogUniformPrior(1e-3,1e2); reg.outer_coefficient=af.LogUniformPrior(1e-3,1e2); reg.signal_scale=af.UniformPrior(0.0,1.0)
    mass=af.Model(al.mp.Isothermal); mass.centre=(0.0,0.0)
    mass.einstein_radius=af.UniformPrior(1.1,1.3); mass.ell_comps.ell_comps_0=af.UniformPrior(-0.05,0.2); mass.ell_comps.ell_comps_1=af.UniformPrior(-0.2,0.1)
    sh=af.Model(al.mp.ExternalShear); sh.gamma_1=af.UniformPrior(-0.05,0.1); sh.gamma_2=af.UniformPrior(-0.1,0.05)
    if LENS in REAL:   # priors as wide as those of the simulated lenses, around the fit
        mass.centre=TRUTH['centre']; U=lambda v,w: af.UniformPrior(v-w,v+w)
        mass.einstein_radius=U(TRUTH['einstein_radius'],.1); mass.ell_comps.ell_comps_0=U(TRUTH['ell_comps'][0],.125); mass.ell_comps.ell_comps_1=U(TRUTH['ell_comps'][1],.15); sh.gamma_1=U(SHEAR[0],.075); sh.gamma_2=U(SHEAR[1],.075)
    pix=af.Model(al.Pixelization,mesh=al.mesh.RectangularRTUAdaptImage(shape=(mesh,mesh)),regularization=reg)
    return af.Collection(galaxies=af.Collection(lens=af.Model(al.Galaxy,redshift=0.5,mass=mass,shear=sh),source=af.Model(al.Galaxy,redshift=1.0,pixelization=pix)))
def analysis():
    d,clean=dataset()
    ai=al.AdaptImages(galaxy_name_image_dict={"('galaxies', 'source')":clean})
    return al.AnalysisImaging(dataset=d,adapt_images=ai,use_jax=True)
