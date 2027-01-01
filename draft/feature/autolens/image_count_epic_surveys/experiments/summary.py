"""results.csv -> per-scenario tables (markdown)."""
import csv, collections, numpy as np, warnings
warnings.filterwarnings("ignore")
R = collections.defaultdict(list)
for r in csv.DictReader(open("results.csv")): R[r["data"], r["like"]].append({k: (float(v) if v not in ("",) else np.nan) for k, v in r.items() if k not in ("data", "like")})
D = sorted({k[0] for k in R}); K = list(dict.fromkeys(k[1] for k in R)); o = []
for d in D:
    two = d.startswith("2gal"); base = {r["seed"]: r for r in R[d, "Repeat_ignore"]}; n = len(base)
    o += [f"\n### {d} ({n} lenses)\n", "| likelihood | truth rejected (ln L deficit > 13) | median deficit of truth | wrong-number model best | median margin right - wrong (min) | P(too many) | P(too few) | RE sd / ignore | RE 68% width / ignore | RE rms z | " + ("Rsat sd / ignore | Rsat 68% width / ignore | Rsat rms z | " if two else "") + "median ESS |", "|" + "---|" * (11 + 3 * two)]
    for k in K:
        q = R[d, k]; 
        if not q: continue
        g = lambda c: np.array([r[c] for r in q]); wr = np.fmax(g("best_more"), g("best_fewer")); br = g("best_right"); top = np.fmax(wr, br); de = top - g("lnL_truth")
        mg = br - wr; none = np.isnan(wr); good = g("ess") > 20
        base_ = R[d, "Repeat_ignore|solved" if k.endswith("|solved") or k == "SourceSolved" else "Repeat_ignore"]; bs = {r["seed"]: r for r in base_}
        rat = lambda c: np.nanmedian([r[c] / bs[r["seed"]][c] for r in q if r["ess"] > 20 and bs[r["seed"]]["ess"] > 20] or [np.nan]); zz = lambda c: np.sqrt(np.nanmean(np.array([r[c] for r in q if r["ess"] > 20] or [np.nan]) ** 2))
        f = lambda v: "-" if np.isnan(v) else f"{v:.0f}" if abs(v) >= 100 else f"{v:.2f}" if abs(v) < 10 else f"{v:.1f}"
        mt = f"{f(np.nanmedian(mg))} ({f(np.nanmin(mg))})" if (~none).any() else "no wrong model in pool"
        o.append(f"| {k} | {(de > 13).sum()}/{n} | {f(np.median(de))} | {(mg < 0).sum()}/{n} | {mt} | {f(g('P_more').mean())} | {f(g('P_fewer').mean())} | {f(rat('RE_sd'))} | {f(rat('RE_hw'))} | {f(zz('RE_z'))} | " + (f"{f(rat('Rsat_sd'))} | {f(rat('Rsat_hw'))} | {f(zz('Rsat_z'))} | " if two else "") + f"{f(np.median(g('ess')))} |")
o += ["\n### Random wrong models (1500 prior draws and 1500 jittered truths per data set)\n", "| scenario | likelihood | prior: wrong-number models | beat truth | best wrong - truth (median) | near: wrong-number models | beat truth | best wrong - truth (median; max) | near AUC |", "|" + "---|" * 9]
for d in D:
    for k in ("PairAll", "Repeat_magfilter", "Repeat_penalize", "Repeat_ignore", "Pair_hungarian", "Source_tensor", "Det", "Det_kappa", "Det_kappa_broad"):
        q = R[d, k]; g = lambda c: np.array([r[c] for r in q]); w = np.fmax
        o.append(f"| {d} | {k} | {g('prior_nwrong').sum():.0f} | {g('prior_beat').sum():.0f} | {np.nanmedian(g('prior_best_wrong_minus_truth')):.0f} | {g('near_nwrong').sum():.0f} | {g('near_beat').sum():.0f} | {np.nanmedian(g('near_best_wrong_minus_truth')):.1f}; {np.nanmax(g('near_best_wrong_minus_truth')):.1f} | {np.nanmean(g('near_auc')):.3f} |")
KK = ["PairAll", "Repeat_magfilter", "Repeat_magfilter_mu0.5", "Repeat_penalize", "Repeat_ignore", "Pair_hungarian", "Source_tensor", "SourceSolved", "Det_strict", "Det", "Det_kappa", "Det_tail", "Det_kappa_broad", "Det_lam0.01"]
c = ["## Condensed: data sets (of 10) in which the truth is rejected (ln L more than 13 below the best model) / mean posterior probability of a wrong image number\n", "| likelihood | " + " | ".join(D) + " |", "|" + "---|" * (len(D) + 1)]
for k in KK:
    e = []
    for d in D: q = R[d, k]; g = lambda x: np.array([r[x] for r in q]); top = np.fmax(np.fmax(g("best_more"), g("best_fewer")), g("best_right")); e.append(f"{(~(top - g('lnL_truth') <= 13)).sum()} / {np.nanmean(g('P_more') + g('P_fewer')):.2f}" + ("*" if np.median(g("ess")) < 20 else ""))
    c.append(f"| {k} | " + " | ".join(e) + " |")
o = c + ["\n`*`: median effective sample size below 20: the likelihood peaks away from every sampled model, so the probability is not reliable (the rejection of the truth is).\n"] + o
open("tables.md", "w").write("\n".join(o)); print("\n".join(o))
