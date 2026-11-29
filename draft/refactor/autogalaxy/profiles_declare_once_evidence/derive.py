"""Prototype of the one helper the redesign rests on.

`derive` builds a profile class from parent classes by a declared change to the
constructor: parameters fixed to a value (and so removed from the signature),
parameters added, defaults overridden. The class it returns has a real
`__init__` (compiled from source, as `dataclasses` does), so `inspect`,
PyAutoFit, the JAX pytree registration and the prior configs see exactly what
they see for a hand-written class.
"""
import inspect
from typing import Tuple

_EMPTY = inspect.Parameter.empty


def derive(name, module, bases, init_from=None, signature_from=None, fixed=None, added=(),
           defaults=None, after_init=None, doc=None):
    """
    name, module   the public class name and the module it is declared in (its class path).
    bases          the base classes, in order.
    init_from      the parent constructors called, in order; each receives the arguments
                   it accepts. Defaults to (bases[0],).
    signature_from the parent whose parameter order and defaults the signature takes
                   (for a light and mass profile, the mass profile). Defaults to init_from[0].
    fixed          {parameter: value}, removed from the signature and passed as given.
    added          parameters put at the front of the signature: (name, default, annotation).
    defaults       {parameter: default} overriding the parent's default.
    after_init     {parent: (parameter, ...)} an extra constructor called afterwards
                   (the SNR mixin).
    """
    fixed, defaults = dict(fixed or {}), dict(defaults or {})
    init_from = tuple(init_from or (bases[0],))

    params, order = {}, []
    # The signature is the last parent's that lists a parameter (for a light and mass
    # profile the mass profile's, which holds every light parameter too).
    for parent in ((signature_from,) if signature_from else ()) + init_from:
        for p in list(inspect.signature(parent.__init__).parameters.values())[1:]:
            if p.kind in (p.VAR_POSITIONAL, p.VAR_KEYWORD):
                continue
            if p.name not in params:
                order.append(p.name)
                params[p.name] = p
    order = [n for n in order if n not in fixed]

    ns = {"Tuple": Tuple, "_init_from": init_from, "_after": after_init or {}, "_fixed": fixed}
    sig_parts = []
    for extra_name, extra_default, extra_ann in added:
        ns[f"_d_{extra_name}"], ns[f"_a_{extra_name}"] = extra_default, extra_ann
        sig_parts.append(f"{extra_name}: _a_{extra_name} = _d_{extra_name}")
    for n in order:
        p = params[n]
        default = defaults.get(n, p.default)
        part = n
        if p.annotation is not _EMPTY:
            ns[f"_a_{n}"] = p.annotation
            part += f": _a_{n}"
        if default is not _EMPTY:
            ns[f"_d_{n}"] = default
            part += f" = _d_{n}"
        sig_parts.append(part)

    body = []
    for i, parent in enumerate(init_from):
        accepted = [p for p in list(inspect.signature(parent.__init__).parameters)[1:]]
        kwargs = ", ".join(
            f"{a}=_fixed[{a!r}]" if a in fixed else f"{a}={a}" for a in accepted
            if a in fixed or a in order
        )
        body.append(f"    _init_from[{i}].__init__(self, {kwargs})")
    for j, (parent, names_) in enumerate((after_init or {}).items()):
        ns[f"_after_{j}"] = parent
        body.append(f"    _after_{j}.__init__(self, {', '.join(f'{a}={a}' for a in names_)})")

    src = f"def __init__(self, {', '.join(sig_parts)}):\n" + "\n".join(body) + "\n"
    exec(compile(src, f"<derived {module}.{name}>", "exec"), ns)
    init = ns["__init__"]
    init.__qualname__ = f"{name}.__init__"
    init.__module__ = module

    cls = type(name, tuple(bases), {"__init__": init, "__module__": module, "__qualname__": name,
                                    "__doc__": doc})
    return cls


def spherical(cls, name=None, module=None, **kw):
    return derive(name or cls.__name__ + "Sph", module or cls.__module__, (cls,),
                  fixed={"ell_comps": (0.0, 0.0)}, **kw)
