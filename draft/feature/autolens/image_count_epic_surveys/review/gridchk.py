import sys,time,numpy as np, autolens as al, jax, jax.numpy as jnp
ps=float(sys.argv[1]); n=int(round(20/ps)); thr=0.1
grid=al.Grid2D.uniform(shape_native=(n,n),pixel_scales=ps); rng=np.random.default_rng(3)
s=al.PointSolver.for_grid(grid=grid,pixel_scale_precision=1e-5,magnification_threshold=thr)
def mk(p): return al.Tracer(galaxies=[al.Galaxy(redshift=0.5,mass=al.mp.Isothermal(centre=(p[0],p[1]),ell_comps=(p[2],p[3]),einstein_radius=1.5)),al.Galaxy(redshift=1.0)])
@jax.jit
def f(p): return s.solve(tracer=mk(p),source_plane_coordinate=(p[4],p[5]),xp=jnp).array
P=[]
for i in range(300):
    b=rng.uniform(0.5,0.88); th=rng.uniform(0,2*np.pi); P.append(np.r_[rng.normal(0,.03,2),rng.normal(0,0.03,2),1.5*b*np.sin(th),1.5*b*np.cos(th)])
P=np.array(P); b=np.hypot(P[:,4],P[:,5])/1.5; np.asarray(f(P[0])); t=time.time(); R=[np.asarray(f(p)) for p in P]; dt=(time.time()-t)/len(P)
k=np.array([np.isfinite(r).all(1).sum() for r in R]); m=1/b-1
print("grid %.2f  missed fainter image: |mu|>0.5 %d/%d   0.15-0.5 %d/%d   %.1f ms/solve (1 core, JAX)"%(ps,(k[m>.5]<2).sum(),(m>.5).sum(),(k[m<=.5]<2).sum(),(m<=.5).sum(),dt*1e3))
