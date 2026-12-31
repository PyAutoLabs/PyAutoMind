import time,numpy as np,jax,jax.numpy as jnp
jax.config.update('jax_enable_x64',True)
from common import *
d,clean=dataset()
def build(smooth,mesh=20,sub=2,sparse=not __import__("os").environ.get("DENSE")):
    e=d.apply_over_sampling(over_sample_size_pixelization=sub)
    if sparse: e=e.apply_sparse_operator()
    a=al.AnalysisImaging(dataset=e,adapt_images=al.AdaptImages(galaxy_name_image_dict={"('galaxies', 'source')":clean}),use_jax=True)
    m=model(smooth,mesh=mesh); build.a,build.m=a,m; names=[p[-1] for p in m.paths]
    lo,hi=(np.array([float(x) for x in m.vector_from_unit_vector([q]*m.prior_count)]) for q in (0.0,1.0)); lg=np.array(['coefficient' in n for n in names])
    A=np.where(lg,np.log10(np.where(lg,lo,1)),lo); B=np.where(lg,np.log10(np.where(lg,hi,1)),hi)
    def phys(u):
        x=A+(B-A)*u; return jnp.where(lg,10.0**jnp.where(lg,x,0.0),x)
    def ll(u): return a.log_likelihood_function(m.instance_from_vector(vector=phys(u),xp=jnp))
    return ll,phys,names,(A,B,lg)
