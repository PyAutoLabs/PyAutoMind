"""Effect of the marginalisation term of FitPositionsSourceSolved at galaxy scale, on the report's own particles."""
import glob, numpy as np, collections
def st(lw, v):
    w = np.exp(lw - np.nanmax(lw)); w = np.nan_to_num(w); w /= w.sum(); m = (w*v).sum(); return m, np.sqrt((w*(v-m)**2).sum()), 1/(w**2).sum(), w
out = collections.defaultdict(list)
for f in sorted(glob.glob(f"{__import__('sys').argv[1]}/*.npz")):
    z = np.load(f); name = f.split("/")[-1][:-4].rsplit("_",1)[0]
    if "spurious" in name: continue
    ok = ~z["VF"][:-1]; chi, mg = z["vchi"][:-1], z["vmarg"][:-1]; lq = -.32*chi + mg; RE = z["Ps"][:-1,4]; t = z["truth"][4]
    a = np.where(ok, -.5*chi + mg - lq, -np.inf); b = np.where(ok, -.5*chi - lq, -np.inf)
    m1,s1,e1,w1 = st(a, RE); m0,s0,e0,w0 = st(b, RE); mm,ms,_,_ = st(b, mg)
    # free-centre source-plane posterior (the sampler's own marginalisation) for comparison
    okf = ~z["F"]; lf = np.where(okf, -.5*z["chi_full"] - z["lnq"], -np.inf); mf,sf,ef,_ = st(lf, z["P"][:,4])
    out[name].append(((m1-m0)/s0, ms, (m1-t)/s1, (m0-t)/s0, (mf-m1)/s1, min(e1,e0), s1/s0))
print("scenario                   | shift of RE mean when the term is ADDED, in sd (mean, rms, max|.|) | sd of the term over the no-term posterior | rms z with term | rms z without | free-centre mean minus solved-with-term (sd) | width ratio with/without")
for k,v in out.items():
    v = np.array(v); print(f"{k:26s} | {v[:,0].mean():+.2f} {np.sqrt((v[:,0]**2).mean()):.2f} {np.abs(v[:,0]).max():.2f} | {np.median(v[:,1]):.2f} | {np.sqrt((v[:,2]**2).mean()):.2f} | {np.sqrt((v[:,3]**2).mean()):.2f} | {np.median(v[:,4]):+.2f} | {np.median(v[:,6]):.2f}  (min ESS {v[:,5].min():.0f})")
