"""Snapshot what every public profile class computes, on NumPy and on JAX.

    python numeric_snapshot.py write  before.npz
    python numeric_snapshot.py compare before.npz        # after a change

Each class is built from its defaults with the centre and ellipticity moved off
zero, and its image, convergence, deflections and potential are evaluated on a
fixed irregular grid. `compare` reports the largest absolute difference per
quantity; a refactor slice that moves code without changing arithmetic gives 0.
"""
import inspect, sys, warnings
warnings.filterwarnings("ignore")
import numpy as np
import autogalaxy as ag

NAMESPACES = {"lp": ag.lp, "lp_linear": ag.lp_linear, "lp_operated": ag.lp_operated,
              "lp_linear_operated": ag.lp_linear_operated, "lp_snr": ag.lp_snr,
              "mp": ag.mp, "lmp": ag.lmp, "lmp_linear": ag.lmp_linear}
QUANTITIES = ("image_2d_from", "convergence_2d_from", "deflections_yx_2d_from", "potential_2d_from")
SKIP = {"LightProfile", "MassProfile", "LightProfileLinear", "LightProfileOperated", "LightProfileSNR",
        "LightMassProfile", "LightProfileLinearObjFuncList", "MGEDecomposer", "LinearNDInterpolatorExt",
        "InputDeflections", "InputPotential", "GaussianRandomField"}
EXTRA = {"ShapeletPolar": dict(n=2, m=1), "ShapeletPolarSph": dict(n=2, m=1),
         "ShapeletCartesian": dict(n_y=1, n_x=2), "ShapeletCartesianSph": dict(n_y=1, n_x=2),
         "ShapeletExponential": dict(n=2, m=1), "ShapeletExponentialSph": dict(n=2, m=1)}

def grid():
    rng = np.random.default_rng(1)
    return ag.Grid2DIrregular(values=rng.uniform(-2.5, 2.5, size=(60, 2)))

def instance(cls):
    params = inspect.signature(cls).parameters
    kw = dict(EXTRA.get(cls.__name__, {}))
    if "centre" in params: kw["centre"] = (0.05, -0.1)
    if "ell_comps" in params: kw["ell_comps"] = (0.1, 0.05)
    return cls(**kw)

def snapshot(backends=("numpy", "jax")):
    out, skipped = {}, {}
    g = grid()
    for backend in backends:
        if backend == "jax":
            import jax; jax.config.update("jax_enable_x64", True)
            import jax.numpy as xp
        else:
            xp = np
        for ns_name, ns in NAMESPACES.items():
            for name in sorted(dir(ns)):
                cls = getattr(ns, name)
                if not inspect.isclass(cls) or name in SKIP or name.startswith("_") or not cls.__module__.startswith("autogalaxy"):
                    continue
                try:
                    obj = instance(cls)
                except Exception as e:
                    skipped[f"{ns_name}.{name}"] = f"build: {type(e).__name__}"
                    continue
                for q in QUANTITIES:
                    if not hasattr(obj, q):
                        continue
                    key = f"{backend}|{ns_name}.{name}|{q}"
                    try:
                        value = getattr(obj, q)(grid=g, xp=xp)
                        out[key] = np.asarray(getattr(value, "array", value), dtype=float)
                    except NotImplementedError:
                        pass
                    except Exception as e:
                        skipped[key] = f"{type(e).__name__}: {str(e)[:60]}"
    return out, skipped

if __name__ == "__main__":
    mode, path = sys.argv[1], sys.argv[2]
    values, skipped = snapshot()
    if mode == "write":
        np.savez_compressed(path, **values)
        classes = {k.split("|")[1] for k in values}
        print(f"{len(values)} arrays from {len(classes)} classes written; {len(skipped)} not evaluated")
        for k, v in sorted(skipped.items()):
            print("  not evaluated:", k, "-", v)
    else:
        before = np.load(path)
        worst, missing = {}, sorted(set(before.files) ^ set(values))
        for k in sorted(set(before.files) & set(values)):
            a, b = before[k], values[k]
            diff = np.inf if a.shape != b.shape else float(np.nanmax(np.abs(a - b))) if a.size else 0.0
            if not np.array_equal(np.isnan(a), np.isnan(b)): diff = np.inf
            q = k.split("|")[0] + " " + k.split("|")[2]
            if diff > worst.get(q, (0.0, None))[0] or q not in worst:
                worst[q] = max(worst.get(q, (0.0, k)), (diff, k))
        for q, (dmax, k) in sorted(worst.items()):
            print(f"{q:36s} max |after - before| = {dmax:.3e}   ({k.split('|')[1]})")
        print("keys only on one side:", missing or "none")
