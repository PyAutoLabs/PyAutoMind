import json, os
from gcommon import *

# Options of the mesh, e.g. MESH_OPTIONS='{"split_areas":"voronoi","outside_hull":"edge"}' (PyAutoArray#805).
OPTIONS = json.loads(os.environ.get('MESH_OPTIONS', '{}'))
from variants import *
LABEL = ''.join('+' + str(v) for v in OPTIONS.values()) + VLABEL
SUB = int(os.environ.get('SUB', '2'))
SUFFIX = ('' if LENS == 1 else '_L%d' % LENS) + ('' if SUB == 2 else '_s%d' % SUB) + ('_snr' if os.environ.get('IMAGE_MESH') == 'snr' else '')     # of the names of results
GRID=None
RAYS=SUB
if os.environ.get('RAYS')=='adapt':     # as the pipelines: 4 x 4 where the source has S/N above 3, 2 x 2 elsewhere
    RAYS=al.Array2D(values=np.where(np.asarray(clean.array)/np.asarray(d.noise_map.array)>3.0,4,2),mask=d.mask); SUFFIX+='_ra'
POINTS=int(os.environ.get('POINTS','400')); SUFFIX+='' if POINTS==400 else '_n%d'%POINTS
def dbuild(meshname,smooth,n=POINTS,sub=RAYS,edge=30):
    if meshname=='RTU': return build(smooth,mesh=round(POINTS**.5),sub=RAYS)
    e=d.apply_over_sampling(over_sample_size_pixelization=sub)
    if not (os.environ.get('DENSE') or VARIANT.get('nodal')): e=e.apply_sparse_operator()
    im=al.image_mesh.Hilbert(pixels=n,weight_power=1.0,weight_floor=0.0); map_=clean; reg_map=clean
    if os.environ.get('IMAGE_MESH')=='snr':    # as the workspace recommends: points by S/N, and the regularization adapts to the soft S/N map
        from autoarray.inversion.mesh.image_mesh.snr_transform import soft_snr_map_from
        im=al.image_mesh.HilbertSNR(pixels=n); map_=al.Array2D(values=np.asarray(clean.array)/np.asarray(e.noise_map.array),mask=e.mask); reg_map=al.Array2D(values=soft_snr_map_from(np.asarray(map_.array)),mask=e.mask)
    C=e.mask
    if not C.is_circular:       # another galaxy is masked out: the points are placed in the full circle, with no signal in the hole. The data which is fitted stays the same
        C=al.Mask2D.circular(shape_native=C.shape_native,pixel_scales=C.pixel_scales,radius={4:1.6,5:2.9}[LENS]); v=np.zeros(C.shape_native); v[~np.asarray(e.mask.array).astype(bool)]=np.asarray(map_.array); map_=al.Array2D(values=v,mask=C)
    g=im.image_plane_mesh_grid_from(mask=C,adapt_data=map_)
    g=al.image_mesh.append_with_circle_edge_points(image_plane_mesh_grid=g,centre=C.mask_centre,radius=C.circular_radius+C.pixel_scale/2.0,n_points=edge)
    a=al.AnalysisImaging(dataset=e,adapt_images=al.AdaptImages(galaxy_name_image_dict={"('galaxies', 'source')":reg_map},galaxy_name_image_plane_mesh_grid_dict={"('galaxies', 'source')":g}),use_jax=True)
    m=model(smooth); M=mesh_cls(meshname); m.galaxies.source.pixelization.mesh=M(pixels=g.shape[0],zeroed_pixels=edge,**OPTIONS)
    r=regularization(m.galaxies.source.pixelization.regularization,smooth)
    m.galaxies.source.pixelization.regularization=r
    dbuild.a,dbuild.m,dbuild.g=a,m,g
    names=[p[-1] for p in m.paths]
    lo,hi=(np.array([float(x) for x in m.vector_from_unit_vector([q]*m.prior_count)]) for q in (0.0,1.0)); lg=np.array(['coefficient' in k for k in names])
    A=np.where(lg,np.log10(np.where(lg,lo,1)),lo); B=np.where(lg,np.log10(np.where(lg,hi,1)),hi)
    def phys(u):
        x=A+(B-A)*u; return jnp.where(lg,10.0**jnp.where(lg,x,0.0),x)
    def ll(u): return a.log_likelihood_function(m.instance_from_vector(vector=phys(u),xp=jnp))
    return ll,phys,names,(A,B,lg)
