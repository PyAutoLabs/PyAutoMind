import csv, collections, numpy as np
R=collections.defaultdict(list)
for r in csv.DictReader(open("jumps.csv")): R[r["event"],r["like"]].append((float(r["jump"]),r["n_before"],r["n_after"]))
ev=sorted({k[0] for k in R}); K=list(dict.fromkeys(k[1] for k in R)); o=[]
o.append("Jump in ln L as the event happens: median [min, max] over events.\n"); o.append("| likelihood | "+" | ".join(f"{e} (n={len(R[e,K[0]])})" for e in ev)+" |"); o.append("|"+"---|"*(len(ev)+1))
f=lambda v:f"{v:.0f}" if abs(v)>=100 else f"{v:.2f}"
for k in K:
    c=[]
    for e in ev: j=np.array([x[0] for x in R[e,k]]); c.append(f"{f(np.median(j))} [{f(j.min())}, {f(j.max())}]" if len(j) else "-")
    o.append(f"| {k} | "+" | ".join(c)+" |")
S=collections.defaultdict(list)
for r in csv.DictReader(open("slices.csv")): S[r["data"],r["like"]].append((float(r["largest_step_between_points"]),float(r["n_steps_above_1"]),float(r["range_of_penalty"]),int(r["distinct_image_numbers"])))
D=sorted({k[0] for k in S}); o.append("\nSlices of 401 points through the truth (4 lenses each): the image-number part of ln L (ln L minus the nearest-image chi-squared term). Largest step between neighbouring points, median over lenses / number of steps above 1, summed.\n"); o.append("| likelihood | "+" | ".join(D)+" |"); o.append("|"+"---|"*(len(D)+1))
for k in K: o.append(f"| {k} | "+" | ".join(f"{f(np.median([x[0] for x in S[d,k]]))} / {sum(x[1] for x in S[d,k]):.0f}" for d in D)+" |")
open("jumps.md","w").write("\n".join(o)); print("\n".join(o))
