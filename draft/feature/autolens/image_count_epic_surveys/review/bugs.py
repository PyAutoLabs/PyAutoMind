import numpy as np, autolens as al, warnings
warnings.filterwarnings("ignore")
class Mock:
    def __init__(s, x): s.x = x
    def solve(s, **k): return al.Grid2DIrregular(s.x)
t = al.Tracer(galaxies=[al.Galaxy(redshift=.5, mass=al.mp.Isothermal(centre=(0,0), ell_comps=(0.05,0.0), einstein_radius=1.5)), al.Galaxy(redshift=1., p=al.ps.Point(centre=(0.05,0.03)))])
r = np.random.default_rng(0)
def pairall(n, N, sig=0.5):
    x = r.uniform(-2,2,(n,2)); d = r.uniform(-2,2,(N,2))
    f = al.FitPositionsImagePairAll(name="p", data=al.Grid2DIrregular(d), noise_map=al.ArrayIrregular([sig]*N), tracer=t, solver=Mock(x))
    lp = np.array([[ -np.log(np.sqrt(2*np.pi*sig**2)) - 0.5*((di-xj)**2).sum()/sig**2 for xj in x] for di in d])
    from scipy.special import logsumexp
    exact = -2*(-N*np.log(n) + logsumexp(lp,axis=1).sum())
    return float(f.chi_squared), exact
for n,N in [(5,27),(5,28),(8,21),(8,22),(4,31),(4,32),(3,40),(2,63),(2,64),(6,25)]:
    a,b = pairall(n,N); print(f"PairAll n={n} N={N}: library chi2 {a:.4f}  exact {b:.4f}  diff {a-b:+.3g}")
# residual_map with unequal counts
try:
    x = r.uniform(-2,2,(4,2)); d = r.uniform(-2,2,(2,2))
    f = al.FitPositionsImagePairAll(name="p", data=al.Grid2DIrregular(d), noise_map=al.ArrayIrregular([.1]*2), tracer=t, solver=Mock(x)); print("residual_map", f.residual_map)
except Exception as e: print("PairAll.residual_map unequal counts ->", type(e).__name__, str(e)[:100])
# normalisation constants per class, perfect fit, N=4, sigma=0.005
x = r.uniform(-2,2,(4,2)); sig=0.005
for C in (al.FitPositionsImagePairAll, al.FitPositionsImagePairRepeat, al.FitPositionsImagePair):
    f = C(name="p", data=al.Grid2DIrregular(x), noise_map=al.ArrayIrregular([sig]*4), tracer=t, solver=Mock(x)); print(C.__name__, "lnL at perfect fit", float(f.log_likelihood), " 2D-normalised value would be", -4*np.log(2*np.pi*sig**2), "(PairAll also has -N ln n =", -4*np.log(4), ")")
# PairRepeat mean-noise penalty
x = np.array([[1.,0],[-1.,0],[0,1.],[0,-1.]]); d = x[:3]
for nm in ([.01,.01,.01],[.01,.01,1.0]):
    f = al.FitPositionsImagePairRepeat(name="p", data=al.Grid2DIrregular(d), noise_map=al.ArrayIrregular(nm), tracer=t, solver=Mock(x))
    C = type("C",(al.FitPositionsImagePairRepeat,),dict(unmatched_model_policy="ignore")); g = C(name="p", data=al.Grid2DIrregular(d), noise_map=al.ArrayIrregular(nm), tracer=t, solver=Mock(x))
    print("PairRepeat noise", nm, "penalty chi2 for one unmatched image", float(f.chi_squared)-float(g.chi_squared))
print("defaults: PairRepeat.magnification_threshold", al.FitPositionsImagePairRepeat.magnification_threshold, "PointSolver default thr", al.PointSolver.for_grid.__defaults__ if hasattr(al.PointSolver.for_grid,'__defaults__') else None)
import inspect; print(inspect.signature(al.CertifiedPointSolver.__init__))
