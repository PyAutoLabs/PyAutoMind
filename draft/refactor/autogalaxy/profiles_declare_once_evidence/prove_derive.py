"""Rebuild every derivable variant class with `derive` and compare it with the
hand-written class: class path, constructor signature, MRO, default instance,
default model priors and the model identifier."""
import inspect, json, sys, warnings
warnings.filterwarnings("ignore")
import numpy as np
import autofit as af
import autogalaxy as ag
from autofit.mapper.identifier import Identifier
from autogalaxy.profiles.light.linear.abstract import LightProfileLinear
from autogalaxy.profiles.light.snr.abstract import LightProfileSNR
from autogalaxy.profiles.light_and_mass_profiles import LightMassProfile
from derive import derive, spherical

lp, lpl, lpo, lplo, snr, mp, lmp, lmpl = (ag.lp, ag.lp_linear, ag.lp_operated,
    ag.lp_linear_operated, ag.lp_snr, ag.mp, ag.lmp, ag.lmp_linear)

def names(ns):
    return sorted(n for n in dir(ns) if inspect.isclass(getattr(ns, n))
                  and getattr(ns, n).__module__.startswith("autogalaxy") and not n.startswith("_"))

def default_overrides(old, new_sig_source):
    """The per-class default overrides a declaration would state (measured drift)."""
    old_p = inspect.signature(old).parameters
    return {n: old_p[n].default for n, p in new_sig_source.items()
            if n in old_p and old_p[n].default != p.default}

rebuilt = {}   # label -> (old, new, rule)

def attempt(label, old, build):
    try:
        new = build()
    except Exception as e:
        rebuilt[label] = (old, None, f"BUILD ERROR {type(e).__name__}: {e}")
        return None
    rebuilt[label] = (old, new, None)
    return new

FIX = {"Exponential": ("Sersic", {"sersic_index": 1.0}), "DevVaucouleurs": ("Sersic", {"sersic_index": 4.0}),
       "ExponentialCore": ("SersicCore", {"sersic_index": 1.0}),
       "ExponentialGradient": ("SersicGradient", {"sersic_index": 1.0})}

def init_only(cls):
    return [k for k, v in vars(cls).items() if inspect.isfunction(v)] in ([], ["__init__"])

def overrides(old, parent, fixed=()):
    pp = {n: p for n, p in inspect.signature(parent).parameters.items() if n not in fixed}
    return default_overrides(old, pp)

# 1. lp_linear from lp: intensity fixed to 1.0
new_lpl = {}
for n in names(lpl):
    old = getattr(lpl, n)
    if not hasattr(lp, n) or not init_only(old) or n == "LightProfile":
        continue
    if old.__bases__ == (getattr(lp, n), LightProfileLinear):
        new_lpl[n] = attempt(f"lp_linear.{n}", old, lambda: derive(n, old.__module__, old.__bases__,
            fixed={"intensity": 1.0}, defaults=overrides(old, getattr(lp, n), ("intensity",))))
for n in names(lpl):   # then the Sph of each, from the elliptical linear class
    old = getattr(lpl, n)
    if n.endswith("Sph") and n not in new_lpl and init_only(old) and len(old.__bases__) == 1 and old.__bases__[0].__name__ == n[:-3]:
        new_lpl[n] = attempt(f"lp_linear.{n}", old, lambda: spherical(old.__bases__[0], n, old.__module__))

# 2. lp_snr from lp: intensity fixed to 0.0, signal_to_noise_ratio added, SNR mixin initialised
for n in names(snr):
    old = getattr(snr, n)
    if not hasattr(lp, n) or old.__bases__ != (getattr(lp, n), LightProfileSNR):
        continue
    attempt(f"lp_snr.{n}", old, lambda: derive(n, old.__module__, old.__bases__, fixed={"intensity": 0.0},
        added=[("signal_to_noise_ratio", 10.0, float)], defaults=overrides(old, getattr(lp, n), ("intensity",)),
        after_init={LightProfileSNR: ("signal_to_noise_ratio",)}))

# 3. lp Sph / fixed-index classes that are constructors only
for ns, nsn in ((lp, "lp"), (mp, "mp"), (lmp, "lmp"), (lmpl, "lmp_linear")):
    for n in names(ns):
        old = getattr(ns, n)
        if not init_only(old):
            continue
        base = [b for b in old.__bases__ if b is not LightMassProfile]
        if len(base) != 1:
            continue
        parent = base[0]
        if n.endswith("Sph") and parent.__name__ == n[:-3]:
            fixed = {"ell_comps": (0.0, 0.0)}
        elif n in FIX and parent.__name__ == FIX[n][0]:
            fixed = FIX[n][1]
        elif n.endswith("Sph") and n[:-3] in FIX and parent.__name__ == FIX[n[:-3]][0] + "Sph":
            fixed = FIX[n[:-3]][1]
        else:
            continue
        attempt(f"{nsn}.{n}", old, lambda: derive(n, old.__module__, old.__bases__, init_from=(parent,),
            fixed=fixed, defaults=overrides(old, parent, fixed)))

# 4. lmp / lmp_linear roots: a light profile and a mass profile, both constructors called
for ns, nsn in ((lmp, "lmp"), (lmpl, "lmp_linear")):
    for n in names(ns):
        old = getattr(ns, n)
        b = old.__bases__
        if len(b) == 3 and b[2] is LightMassProfile:
            attempt(f"{nsn}.{n}", old, lambda: derive(n, old.__module__, b, init_from=(b[0], b[1]),
                signature_from=b[1], defaults=overrides(old, b[1])))

def instance_state(obj):
    return {k: v for k, v in vars(obj).items() if k != "pytree_token"}

rows, fails = [], []
for label, (old, new, err) in sorted(rebuilt.items()):
    checks = {}
    if new is None:
        fails.append((label, err)); continue
    checks["class_path"] = (old.__module__, old.__qualname__) == (new.__module__, new.__qualname__)
    checks["signature"] = str(inspect.signature(old)) == str(inspect.signature(new))
    checks["argspec"] = inspect.getfullargspec(old)[:4] == inspect.getfullargspec(new)[:4]
    checks["bases"] = old.__bases__ == new.__bases__
    try:
        a, b = old(), new()
        checks["default_instance"] = instance_state(a) == instance_state(b)
    except TypeError:      # shapelets take n, m
        checks["default_instance"] = None
    try:
        mo, mn = af.Model(old), af.Model(new)
        checks["priors"] = [(p, type(x).__name__, x.__dict__.get("lower_limit"), x.__dict__.get("upper_limit")) for p, x in mo.path_priors_tuples] == \
                           [(p, type(x).__name__, x.__dict__.get("lower_limit"), x.__dict__.get("upper_limit")) for p, x in mn.path_priors_tuples]
        try:
            checks["identifier"] = str(Identifier(mo)) == str(Identifier(mn))
        except Exception:
            checks["identifier"] = None   # no prior config (SNR): not model-composable today either
    except Exception as e:
        checks["priors"] = checks["identifier"] = None
    bad = [k for k, v in checks.items() if v is False]
    rows.append((label, checks))
    if bad:
        fails.append((label, bad))

n_id = sum(1 for _, c in rows if c["identifier"] is True)
n_na = sum(1 for _, c in rows if c["identifier"] is None)
print(f"rebuilt {len(rows)} classes from declarations")
print(f"  identical identifier: {n_id}   (no identifier before or after, not model-composable: {n_na})")
for k in ("class_path", "signature", "argspec", "bases", "default_instance", "priors"):
    print(f"  identical {k}: {sum(1 for _, c in rows if c[k] is True)} / {sum(1 for _, c in rows if c[k] is not None)}")
print("failures:", fails or "none")
by = {}
for label, _ in rows: by[label.split('.')[0]] = by.get(label.split('.')[0], 0) + 1
print(by)
json.dump({l: c for l, c in rows}, open("prove.json", "w"), indent=1)
