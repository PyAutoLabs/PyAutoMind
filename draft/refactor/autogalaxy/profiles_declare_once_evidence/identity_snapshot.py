"""Snapshot the model-composition identity of every public profile class.

For each class reachable from the public profile namespaces this records what a
refactor must not change: the class path, the constructor signature, the MRO, the
priors a default af.Model gets, the prior count and the model identifier.
"""
import inspect, json, sys, warnings
warnings.filterwarnings("ignore")
import autofit as af
import autogalaxy as ag
from autofit.mapper.identifier import Identifier

NAMESPACES = {
    "lp": ag.lp, "lp_linear": ag.lp_linear, "lp_operated": ag.lp_operated,
    "lp_linear_operated": ag.lp_linear_operated, "lp_snr": ag.lp_snr,
    "lp_basis": ag.lp_basis, "mp": ag.mp, "lmp": ag.lmp, "lmp_linear": ag.lmp_linear,
    "ps": ag.ps,
}

def snapshot():
    out = {}
    for ns_name, ns in NAMESPACES.items():
        for name in sorted(dir(ns)):
            cls = getattr(ns, name)
            if not inspect.isclass(cls) or name.startswith("_"):
                continue
            if not cls.__module__.startswith("autogalaxy"):
                continue
            key = f"{ns_name}.{name}"
            rec = {
                "class_path": f"{cls.__module__}.{cls.__qualname__}",
                "mro": [f"{c.__module__}.{c.__qualname__}" for c in cls.__mro__],
            }
            try:
                rec["signature"] = str(inspect.signature(cls))
            except Exception as e:
                rec["signature"] = f"ERR {type(e).__name__}"
            try:
                model = af.Model(cls)
                rec["prior_count"] = model.prior_count
                rec["paths"] = [".".join(p) for p in model.paths]
                rec["priors"] = {
                    ".".join(p): f"{type(pr).__name__}{sorted((k, v) for k, v in pr.__dict__.items() if k in ('lower_limit','upper_limit','mean','sigma'))}"
                    for p, pr in model.path_priors_tuples
                }
                rec["identifier"] = str(Identifier(model))
            except Exception as e:
                rec["model_error"] = f"{type(e).__name__}: {str(e)[:120]}"
            out[key] = rec
    return out

if __name__ == "__main__":
    snap = snapshot()
    json.dump(snap, open(sys.argv[1], "w"), indent=1, sort_keys=True)
    ok = sum("identifier" in r for r in snap.values())
    print(len(snap), "classes;", ok, "with identifiers;", len(snap) - ok, "errors")
    by_ns = {}
    for k, r in snap.items():
        by_ns.setdefault(k.split(".")[0], [0, 0])
        by_ns[k.split(".")[0]][0] += 1
        by_ns[k.split(".")[0]][1] += "identifier" in r
    print(by_ns)
    for k, r in snap.items():
        if "model_error" in r:
            print("  ERR", k, r["model_error"])
