import numpy as np, autolens as al, autogalaxy as ag
# SIS-like: |mu_faint| = 1/b - 1, flux ratio (1/b+1)/(1/b-1)
for b in (0.5,0.6,0.667,0.75,0.82,0.9): print("SIS b=%.3f mu_faint=%.2f flux ratio %.1f:1"%(b,1/b-1,(1/b+1)/(1/b-1)))
grid=al.Grid2D.uniform(shape_native=(100,100),pixel_scales=0.2)
rng=np.random.default_rng(5)
for q_e in (0.05,0.15):
  for b in (0.5,0.75,0.82):
    lens=al.Galaxy(redshift=0.5,mass=al.mp.Isothermal(centre=(0.,0.),ell_comps=(q_e,0.03),einstein_radius=1.5))
    th=0.7; c=(1.5*b*np.sin(th),1.5*b*np.cos(th))
    tr=al.Tracer(galaxies=[lens,al.Galaxy(redshift=1.0,p0=al.ps.Point(centre=c))])
    out={}
    for t in (0.1,0.5):
        s=al.PointSolver.for_grid(grid=grid,pixel_scale_precision=1e-5,magnification_threshold=t)
        out[t]=np.array(s.solve(tracer=tr,source_plane_coordinate=c))
    obs=out[0.1]
    mu=np.array(al.LensCalc.from_mass_obj(tr).magnification_2d_via_hessian_from(grid=al.Grid2DIrregular(obs))) if hasattr(al,'LensCalc') else None
    res=[]
    for t in (0.1,0.5):
        ds=al.PointDataset(name="p0",positions=al.Grid2DIrregular(obs),positions_noise_map=0.05)
        s=al.PointSolver.for_grid(grid=grid,pixel_scale_precision=1e-5,magnification_threshold=t)
        f=al.FitPointDataset(dataset=ds,tracer=tr,solver=s,fit_positions_cls=al.FitPositionsImagePairAll)
        res.append(float(f.log_likelihood))
    print("ell",q_e,"b",b,"n(0.1)",len(out[0.1]),"n(0.5)",len(out[0.5]),"mu",None if mu is None else np.round(np.abs(mu),2),"lnL of TRUE model thr0.1 %.1f thr0.5 %.1f"%tuple(res))
