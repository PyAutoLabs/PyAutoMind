import csv, glob, collections, numpy as np
R=collections.defaultdict(list)
for f in glob.glob("blind_*.csv"):
    for r in csv.DictReader(open(f)): R[r["data"],r["like"]].append({k:(float(v) if k not in("data","like") else v) for k,v in r.items()})
D=sorted({k[0] for k in R}); K=["PairAll","Repeat_magfilter","Repeat_ignore","Det_strict","Det","Det_kappa","Det_lam_tail","Det_kappa_broad"]
o=["Differential evolution, 64 members, 150 generations (9664 solves), start = prior draws, same starts for every likelihood. Cell: runs reaching ln L(truth) - 1 / runs with the true image number / median generation of arrival / median (ln L best - ln L truth) / median |RE error|.\n","| data | "+" | ".join(K)+" |","|"+"---|"*(len(K)+1)]
for d in D:
    c=[]
    for k in K:
        q=R[d,k]; h=[r["gens_to_truth"] for r in q if r["gens_to_truth"]>0]; n=len(q)
        c.append(f"{sum(r['lnL_best']>=r['lnL_truth']-1 for r in q)}/{n}, {sum(r['n_best']==r['n_true'] for r in q)}/{n}, {np.median(h) if h else float('nan'):.0f}, {np.median([r['lnL_best']-r['lnL_truth'] for r in q]):.1f}, {np.median([abs(r['RE_err']) for r in q]):.3f}" if n else "-")
    o.append(f"| {d} | "+" | ".join(c)+" |")
open("blind.md","w").write("\n".join(o)); print("\n".join(o))
