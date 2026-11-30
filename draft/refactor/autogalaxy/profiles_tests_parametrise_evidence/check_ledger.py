"""
check_ledger: a pytest witness plugin for behaviour-preserving test refactors.

Load with ``-p check_ledger`` (this file on PYTHONPATH) and
``-o enable_assertion_pass_hook=true``. The ledger directory is
``--ledger-dir DIR`` or the env var ``CHECK_LEDGER_DIR`` (no directory: the plugin
is inert). One run writes:

    comparisons.json    per-element comparison atoms (pytest.approx and numpy checks)
    plain_asserts.json  normalised value lines of passing plain asserts
    calls.json          outermost calls of public ``*_from`` profile methods
    tests.json          per-test outcomes and per-module collected/passed/skipped counts
    meta.json           environment and counts of unrecordable values

Compare two ledgers with:

    python check_ledger.py compare BEFORE_DIR AFTER_DIR

which exits 1 if any atom present before is missing after, or any comparison atom
is only present after with a looser tolerance.
"""

import functools
import hashlib
import inspect
import json
import math
import os
import re
import sys
import threading
from collections import Counter, defaultdict

SIG = 12
MAX_REPR = 300

# ---------------------------------------------------------------------------
# state
# ---------------------------------------------------------------------------


class _State(threading.local):
    def __init__(self):
        self.depth = 0  # call-ledger nesting depth (outermost calls only)
        self.busy = 0  # >0 while the plugin itself is computing (no recursion)


_ST = _State()

_LEDGER = {
    "comparisons": Counter(),
    "plain_asserts": Counter(),
    "calls": Counter(),
}
_FIRST_NODE = {k: {} for k in _LEDGER}
_UNRECORDABLE = Counter()
_CURRENT = {"nodeid": "<collection>"}
_ENABLED = {"on": False}
_LIB_ROOTS = []


def _add(ledger, atom):
    _LEDGER[ledger][atom] += 1
    _FIRST_NODE[ledger].setdefault(atom, _CURRENT["nodeid"])


# ---------------------------------------------------------------------------
# value normalisation
# ---------------------------------------------------------------------------


def _np():
    return sys.modules.get("numpy")


def _is_tracer(x):
    jax_core = sys.modules.get("jax.core")
    if jax_core is None:
        return False
    T = getattr(jax_core, "Tracer", None)
    return T is not None and isinstance(x, T)


def _fmt_scalar(v):
    """A scalar as a string, floats rounded to SIG significant digits."""
    np = _np()
    if isinstance(v, bool) or (np is not None and isinstance(v, np.bool_)):
        return "True" if bool(v) else "False"
    if isinstance(v, int) or (np is not None and isinstance(v, np.integer)):
        return str(int(v))
    if isinstance(v, float) or (np is not None and isinstance(v, np.floating)):
        f = float(v)
        if f == 0.0:
            return "0"  # -0.0 and 0.0 are the same check
        return format(f, f".{SIG}g")
    if isinstance(v, complex) or (np is not None and isinstance(v, np.complexfloating)):
        c = complex(v)
        return f"({_fmt_scalar(c.real)}{'+' if c.imag >= 0 else ''}{_fmt_scalar(c.imag)}j)"
    if v is None:
        return "None"
    if isinstance(v, str):
        return repr(v)[:MAX_REPR]
    # Decimal, Fraction, other numbers
    try:
        return format(float(v), f".{SIG}g")
    except Exception:
        pass
    return None


def _to_array(x):
    """Best-effort conversion of autoarray / jax / nested values to an ndarray."""
    np = _np()
    if _is_tracer(x):
        raise TypeError("tracer")
    if isinstance(x, np.ndarray):
        return x
    arr = getattr(x, "array", None)
    if arr is not None and not callable(arr):
        return np.asarray(arr)
    return np.asarray(x)


def _flat_strings(x):
    """Flatten a value into a list of scalar strings; None if unrecordable."""
    np = _np()
    a = _to_array(x)
    if a.dtype == object:
        out = []
        for v in a.ravel().tolist():
            s = _fmt_scalar(v)
            if s is None:
                return None
            out.append(s)
        return out
    return [_fmt_scalar(v) for v in a.ravel().tolist()]


def _tol(v):
    if v is None:
        return "None"
    s = _fmt_scalar(v)
    return s if s is not None else repr(v)


def _array_fingerprint(a):
    """Deterministic fingerprint of an array rounded to SIG significant digits."""
    np = _np()
    a = np.asarray(a)
    h = hashlib.sha1()
    h.update(str(a.shape).encode())
    h.update(str(a.dtype.kind).encode())
    if a.dtype.kind in "fc":
        parts = [a.real, a.imag] if a.dtype.kind == "c" else [a]
        for p in parts:
            p = np.asarray(p, dtype=np.float64).ravel()
            finite = np.isfinite(p)
            with np.errstate(all="ignore"):
                ap = np.abs(np.where(finite, p, 0.0))
                mag = np.where(ap > 0, np.floor(np.log10(np.where(ap > 0, ap, 1.0))), 0.0)
                mant = np.rint(np.where(finite, p, 0.0) / 10.0 ** (mag - (SIG - 1)))
            mant = np.where(finite, mant, 0.0)
            mag = np.where(finite, mag, 0.0)
            mant[mant == 0] = 0.0  # -0 -> 0
            h.update(mant.astype(np.int64).tobytes())
            h.update(mag.astype(np.int64).tobytes())
            h.update(np.where(finite, 0, np.where(np.isnan(p), 1, np.sign(p) + 2)).astype(np.int8).tobytes())
    elif a.dtype.kind in "biu":
        h.update(np.ascontiguousarray(a).tobytes())
    else:
        h.update(repr(a.tolist()).encode())
    return f"nd{tuple(a.shape)}:{h.hexdigest()[:16]}"


def _is_descriptor_attr(obj, key):
    try:
        cls_attr = inspect.getattr_static(type(obj), key)
    except AttributeError:
        return False
    return hasattr(cls_attr, "__get__") or hasattr(cls_attr, "__set__")


def _stable(v, depth=0):
    """Stable, address-free representation of an arbitrary value."""
    np = _np()
    if _is_tracer(v):
        raise _TracerFound()
    s = _fmt_scalar(v) if not isinstance(v, (str,)) else repr(v)[:MAX_REPR]
    if s is not None and (np is None or not isinstance(v, np.ndarray)):
        return s
    if isinstance(v, (list, tuple)):
        if len(v) > 16 and all(_fmt_scalar(e) is not None for e in v):
            return f"{type(v).__name__}:" + _array_fingerprint(np.asarray(v, dtype=float))
        inner = ",".join(_stable(e, depth + 1) for e in v)
        return f"[{inner}]" if isinstance(v, list) else f"({inner})"
    if isinstance(v, dict):
        items = sorted((str(k), _stable(val, depth + 1)) for k, val in v.items())
        return "{" + ",".join(f"{k}:{val}" for k, val in items) + "}"
    if isinstance(v, (set, frozenset)):
        return "{" + ",".join(sorted(_stable(e, depth + 1) for e in v)) + "}"
    if inspect.ismodule(v):
        return f"<module {v.__name__}>"
    if inspect.isclass(v):
        return f"<class {v.__module__}.{v.__qualname__}>"
    if inspect.isfunction(v) or inspect.ismethod(v) or inspect.isbuiltin(v):
        return f"<fn {getattr(v, '__module__', '?')}.{getattr(v, '__qualname__', '?')}>"
    if np is not None and isinstance(v, np.ndarray):
        return _array_fingerprint(v)
    # jax arrays
    if type(v).__module__.startswith(("jax", "jaxlib")):
        return "jax:" + _array_fingerprint(np.asarray(v))
    arr = getattr(v, "array", None)
    if arr is not None and not callable(arr) and np is not None:
        try:
            a = np.asarray(arr)
            if a.dtype != object:
                extra = ""
                oss = getattr(v, "over_sample_size", None)
                if oss is not None:
                    try:
                        extra = ",oss=" + _array_fingerprint(np.asarray(getattr(oss, "array", oss)))
                    except Exception:
                        extra = ""
                return f"{type(v).__name__}:" + _array_fingerprint(a) + extra
        except Exception:
            pass
    if depth >= 3:
        return f"<{type(v).__module__}.{type(v).__qualname__}>"
    d = getattr(v, "__dict__", None)
    if isinstance(d, dict):
        return f"{type(v).__qualname__}" + _stable_dict(v, depth + 1)
    _UNRECORDABLE["call_value_" + type(v).__name__] += 1
    return f"<{type(v).__module__}.{type(v).__qualname__}>"


def _stable_dict(obj, depth=0):
    d = obj.__dict__
    items = []
    for k in sorted(d):
        if k.startswith("_") or _is_descriptor_attr(obj, k):
            continue  # private state and cached-property results are not identity
        items.append(f"{k}={_stable(d[k], depth)}")
    return "{" + ",".join(items) + "}"


class _TracerFound(Exception):
    pass


# ---------------------------------------------------------------------------
# ledger 1: comparisons
# ---------------------------------------------------------------------------


def _record_pairs(kind, actual, expected, tol, outcome_fn=None, outcome=None):
    """Record per-element atoms (kind, actual, expected, *tol, outcome)."""
    np = _np()
    try:
        a = _to_array(actual)
        e = _to_array(expected)
        try:
            a_b, e_b = np.broadcast_arrays(a, e)
        except Exception:
            _add("comparisons", (kind, "shape" + str(a.shape), "shape" + str(e.shape)) + tol + (str(outcome),))
            _UNRECORDABLE[kind + "_shape_mismatch"] += 1
            return
        sa = _flat_strings(a_b)
        se = _flat_strings(e_b)
        if sa is None or se is None:
            _UNRECORDABLE[kind + "_object"] += 1
            return
        if outcome_fn is not None:
            try:
                outs = [str(bool(o)) for o in np.asarray(outcome_fn(a_b, e_b)).ravel().tolist()]
            except Exception:
                outs = [str(outcome)] * len(sa)
        else:
            outs = [str(outcome)] * len(sa)
        for x, y, o in zip(sa, se, outs):
            _add("comparisons", (kind, x, y) + tol + (o,))
    except _TracerFound:
        _UNRECORDABLE[kind + "_tracer"] += 1
    except Exception:
        _UNRECORDABLE[kind + "_error"] += 1


def _approx_tol(approx_scalar):
    """(rel, abs) as they actually apply to an ApproxScalar."""
    rel, ab = approx_scalar.rel, approx_scalar.abs
    eff_abs = ab if ab is not None else approx_scalar.DEFAULT_ABSOLUTE_TOLERANCE
    if rel is None and ab is not None:
        eff_rel = 0
    else:
        eff_rel = rel if rel is not None else approx_scalar.DEFAULT_RELATIVE_TOLERANCE
    return (_tol(eff_rel), _tol(eff_abs))


def _patch_approx():
    from _pytest import approx as ap

    orig_eq = ap.ApproxScalar.__eq__
    as_np = ap._as_numpy_array

    @functools.wraps(orig_eq)
    def __eq__(self, actual):
        result = orig_eq(self, actual)
        if not _ENABLED["on"] or _ST.busy:
            return result
        _ST.busy += 1
        try:
            if as_np(actual) is not None:
                return result  # elementwise re-entry into this method records each element
            sa = _fmt_scalar(actual)
            if sa is None:
                try:
                    sa = _fmt_scalar(_to_array(actual).item())
                except Exception:
                    sa = None
            se = _fmt_scalar(self.expected)
            if sa is None or se is None:
                _UNRECORDABLE["approx_object"] += 1
                return result
            _add("comparisons", ("approx", sa, se) + _approx_tol(self) + (str(bool(result)),))
        except Exception:
            _UNRECORDABLE["approx_error"] += 1
        finally:
            _ST.busy -= 1
        return result

    ap.ApproxScalar.__eq__ = __eq__


def _caller_is_test(depth=2):
    try:
        fn = sys._getframe(depth).f_code.co_filename
    except ValueError:
        return False
    fn = os.path.realpath(fn) if not fn.startswith("<") else fn
    if fn.startswith("<"):
        return False
    return not any(fn.startswith(r) for r in _LIB_ROOTS)


def _patch_numpy():
    np = _np()
    import numpy.testing as npt

    def wrap(owner, name, kind, tol_fn, outcome_fn, raises):
        orig = getattr(owner, name)

        @functools.wraps(orig)
        def wrapper(*args, **kwargs):
            record = _ENABLED["on"] and not _ST.busy and _caller_is_test()
            if not record:
                return orig(*args, **kwargs)
            try:
                result = orig(*args, **kwargs)
            except AssertionError:
                if raises:
                    _ST.busy += 1
                    try:
                        _record_from_call(kind, orig, args, kwargs, tol_fn, None, "raised")
                    finally:
                        _ST.busy -= 1
                raise
            _ST.busy += 1
            try:
                _record_from_call(kind, orig, args, kwargs, tol_fn, outcome_fn, "True" if raises else result)
            finally:
                _ST.busy -= 1
            return result

        wrapper.__check_ledger_orig__ = orig
        setattr(owner, name, wrapper)

    def _record_from_call(kind, orig, args, kwargs, tol_fn, outcome_fn, outcome):
        try:
            sig = _sig_cache(orig)
            ba = sig.bind(*args, **kwargs)
            ba.apply_defaults()
            p = ba.arguments
            names = list(sig.parameters)
            actual, expected = p[names[0]], p[names[1]]
            tol = tol_fn(p)
        except Exception:
            _UNRECORDABLE[kind + "_bind"] += 1
            return
        if isinstance(outcome, (bool,)) or (np is not None and isinstance(outcome, np.bool_)):
            outcome = str(bool(outcome))
        _record_pairs(kind, actual, expected, tol, outcome_fn=outcome_fn, outcome=outcome)

    isclose = np.isclose

    wrap(npt, "assert_allclose", "assert_allclose",
         lambda p: (_tol(p["rtol"]), _tol(p["atol"]), "eq_nan=" + str(p.get("equal_nan"))), None, True)
    wrap(npt, "assert_array_almost_equal", "assert_array_almost_equal",
         lambda p: ("decimal=" + str(p["decimal"]),), None, True)
    wrap(npt, "assert_array_equal", "assert_array_equal", lambda p: (), None, True)
    wrap(np, "allclose", "allclose",
         lambda p: (_tol(p["rtol"]), _tol(p["atol"]), "eq_nan=" + str(p.get("equal_nan"))),
         lambda a, b: isclose(a, b), False)
    wrap(np, "isclose", "isclose",
         lambda p: (_tol(p["rtol"]), _tol(p["atol"]), "eq_nan=" + str(p.get("equal_nan"))),
         lambda a, b: isclose(a, b), False)
    wrap(np, "array_equal", "array_equal", lambda p: (), lambda a, b: a == b, False)


@functools.lru_cache(maxsize=None)
def _sig_cache(fn):
    return inspect.signature(fn)


# ---------------------------------------------------------------------------
# ledger 2: plain asserts
# ---------------------------------------------------------------------------

_ADDR = re.compile(r"\s+at\s+0x[0-9a-fA-F]+|0x[0-9a-fA-F]{6,}")
_FLOAT = re.compile(r"(?<![\w.])[-+]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?(?![\w.])")
_NUMPY_FN = re.compile(r"<function (allclose|isclose|array_equal|assert_allclose|assert_array_equal|assert_array_almost_equal)\b")


LEDGER_VERSION = 2  # bump whenever an atom's normalisation changes; compare refuses a mix
_ROOT = {"path": None}  # the test checkout's rootdir, replaced by <ROOT> in plain atoms
_EPOCH = re.compile(r"^[-+]?\d{10}\.\d+$")  # time.time() values: masked so timing asserts are stable

_TRUNC_ADDR = re.compile(r"(?<=\.\.\.)[0-9a-fA-F]{6,}(?=>)")


def _norm_text(s):
    s = _ADDR.sub("", s)
    s = _TRUNC_ADDR.sub("", s)  # pytest-truncated reprs keep the tail of the address

    def r(m):
        t = m.group(0)
        if re.fullmatch(r"[-+]?\d+", t):
            return t
        if _EPOCH.match(t):
            return "<epoch>"
        try:
            return _fmt_scalar(float(t))
        except Exception:
            return t

    s = _FLOAT.sub(r, s)
    return " ".join(s.split())


def _canon_literals(line):
    """Re-render 'A op B' with literal operands in a canonical form (dicts key-sorted).

    Dict reprs follow insertion order, which can depend on set iteration and so on the
    hash seed; the check is the same whatever the order.
    """
    import ast
    import pprint

    for op in (" == ", " != "):
        start = 0
        while True:
            i = line.find(op, start)
            if i < 0:
                break
            left, right = line[:i], line[i + len(op):]
            try:
                lv, rv = ast.literal_eval(left), ast.literal_eval(right)
            except Exception:
                start = i + 1
                continue
            fmt = lambda v: pprint.pformat(v, sort_dicts=True, width=10 ** 9, compact=True)
            return fmt(lv) + op + fmt(rv)
    return line


def _plain_atom(expl):
    lines = expl.splitlines()
    if not lines:
        return None, None
    first = lines[0]
    if "{" in first and len(first) < 200000:
        first = _canon_literals(first)
    # pytest renders an ApproxScalar as "x ± tol" and the others as "approx(...)"
    if "approx(" in first or "\u00b1" in first or _NUMPY_FN.search(expl):
        return None, "covered_by_comparison_ledger"
    first_n = _norm_text(first)
    if re.fullmatch(r"(assert )?(True|False|None|not \w+)", first_n) or not re.search(r"==|!=|<|>| is | in |not in", first_n):
        # a bare boolean says nothing about which check it was: append the producer
        where = [l for l in lines[1:] if l.lstrip().startswith("+")]
        if where:
            prod = where[0].lstrip(" +").strip()
            prod = re.sub(r"^where\s+", "", prod)
            first_n = first_n + " | " + _norm_text(prod)
    return first_n[:2000], None


# ---------------------------------------------------------------------------
# ledger 3: calls
# ---------------------------------------------------------------------------

_SKIP_METHODS = {"native_from"}
_WRAPPED = {"n": 0, "names": set()}


def _profile_classes():
    import autogalaxy as ag

    seen = set()
    out = []
    for modname in ["lp", "lp_linear", "lp_operated", "lp_linear_operated", "lp_snr",
                    "lp_basis", "mp", "lmp", "lmp_linear", "ps"]:
        mod = getattr(ag, modname, None)
        if mod is None:
            continue
        for name in dir(mod):
            obj = getattr(mod, name)
            if inspect.isclass(obj):
                for c in obj.__mro__:
                    if c.__module__.startswith("autogalaxy") and c not in seen:
                        seen.add(c)
                        out.append(c)
    return out


def _fingerprint_args(fn, args, kwargs):
    try:
        sig = _sig_cache(fn)
        ba = sig.bind(*args, **kwargs)
        ba.apply_defaults()
        params = dict(ba.arguments)
        first = next(iter(sig.parameters), None)
        params.pop(first, None)  # self / cls
        kw = params.pop("kwargs", None) if "kwargs" in sig.parameters and \
            sig.parameters["kwargs"].kind == inspect.Parameter.VAR_KEYWORD else None
        if kw:
            params.update({"**" + k: v for k, v in kw.items()})
        items = sorted(params.items())
    except TypeError:
        items = [(f"arg{i}", a) for i, a in enumerate(args[1:])] + sorted(kwargs.items())
    return ",".join(f"{k}={_stable(v)}" for k, v in items)


def _wrap_method(cls, name, raw):
    kind = "function"
    fn = raw
    if isinstance(raw, staticmethod):
        kind, fn = "static", raw.__func__
    elif isinstance(raw, classmethod):
        kind, fn = "class", raw.__func__
    elif not inspect.isfunction(raw):
        return False
    if getattr(fn, "__check_ledger__", False):
        return False

    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        if _ST.depth or _ST.busy or not _ENABLED["on"]:
            return fn(*args, **kwargs)
        _ST.busy += 1
        try:
            try:
                if kind == "static":
                    owner, inst = f"{cls.__module__}.{cls.__qualname__}", "<static>"
                    fargs = (None,) + args
                elif kind == "class":
                    c = args[0]
                    owner, inst = f"{c.__module__}.{c.__qualname__}", "<cls>"
                    fargs = args
                else:
                    self = args[0]
                    t = type(self)
                    owner = f"{t.__module__}.{t.__qualname__}"
                    inst = _stable_dict(self) if isinstance(getattr(self, "__dict__", None), dict) else "<nodict>"
                    fargs = args
                if kind == "static":
                    fp = ",".join([f"arg{i}={_stable(a)}" for i, a in enumerate(args)] +
                                  [f"{k}={_stable(v)}" for k, v in sorted(kwargs.items())])
                else:
                    fp = _fingerprint_args(fn, fargs, kwargs)
                _add("calls", (owner, name, inst, fp))
            except _TracerFound:
                _UNRECORDABLE["call_tracer_skipped"] += 1
            except Exception as e:  # never change behaviour
                _UNRECORDABLE["call_error_" + type(e).__name__] += 1
        finally:
            _ST.busy -= 1
        _ST.depth += 1
        try:
            return fn(*args, **kwargs)
        finally:
            _ST.depth -= 1

    wrapper.__check_ledger__ = True
    new = wrapper
    if kind == "static":
        new = staticmethod(wrapper)
    elif kind == "class":
        new = classmethod(wrapper)
    setattr(cls, name, new)
    _WRAPPED["n"] += 1
    _WRAPPED["names"].add(f"{cls.__module__}.{cls.__qualname__}.{name}")
    return True


def _patch_calls():
    for cls in _profile_classes():
        for name, raw in list(vars(cls).items()):
            if name.startswith("_") or not name.endswith("_from") or name in _SKIP_METHODS:
                continue
            _wrap_method(cls, name, raw)


# ---------------------------------------------------------------------------
# pytest hooks
# ---------------------------------------------------------------------------

_TESTS = {"collected": {}, "outcomes": {}}


def _module_of(nodeid):
    return nodeid.split("::")[0]


def pytest_addoption(parser):
    parser.addoption("--ledger-dir", default=None, help="check_ledger output directory")


def pytest_configure(config):
    out = config.getoption("--ledger-dir", None) or os.environ.get("CHECK_LEDGER_DIR")
    if not out:
        return
    config._check_ledger_dir = out
    _ROOT["path"] = str(config.rootpath)
    # pytest caches rewritten test modules as .pyc keyed on source mtime/size only, not on
    # enable_assertion_pass_hook, so a module last imported by a plain run would never call
    # pytest_assertion_pass. Read and write no rewritten .pyc while the ledger is on.
    import _pytest.assertion.rewrite as _rw
    _rw._read_pyc = lambda *a, **k: None
    _rw._write_pyc = lambda *a, **k: True
    import numpy
    import _pytest
    roots = [numpy, _pytest]
    for m in ["autogalaxy", "autoarray", "autofit", "autonerves", "scipy", "jax", "jaxlib", "pluggy"]:
        try:
            roots.append(__import__(m))
        except Exception:
            pass
    for r in roots:
        f = getattr(r, "__file__", None)
        if f:
            _LIB_ROOTS.append(os.path.realpath(os.path.dirname(f)) + os.sep)
    _LIB_ROOTS.append(os.path.realpath(__file__))
    _LIB_ROOTS.append(os.path.realpath(os.path.dirname(inspect.getfile(functools))) + os.sep)
    # Untruncated assertion reprs: at the default verbosity pytest truncates long operand
    # reprs to a head and a tail, which is not a stable identity for long values (dicts,
    # long lists). Raise only the *assertion* verbosity to 2; terminal output is unchanged.
    try:
        from _pytest.config import Config as _Cfg

        _orig_gv = config.get_verbosity

        def get_verbosity(verbosity_type=None):
            v = _orig_gv(verbosity_type)
            if verbosity_type == _Cfg.VERBOSITY_ASSERTIONS:
                return max(v, 2)
            return v

        config.get_verbosity = get_verbosity
    except Exception:
        _UNRECORDABLE["verbosity_patch_failed"] += 1
    _patch_approx()
    _patch_numpy()
    _patch_calls()
    _ENABLED["on"] = True


def pytest_collection_modifyitems(session, config, items):
    c = Counter(_module_of(i.nodeid) for i in items)
    _TESTS["collected"] = dict(c)


try:  # the compare CLI runs without pytest
    import pytest  # noqa: E402

    _hookwrapper = pytest.hookimpl(hookwrapper=True)
except ImportError:  # pragma: no cover
    def _hookwrapper(f):
        return f


@_hookwrapper
def pytest_runtest_protocol(item, nextitem):
    _CURRENT["nodeid"] = item.nodeid
    yield
    _CURRENT["nodeid"] = "<between>"


def pytest_runtest_logreport(report):
    o = _TESTS["outcomes"]
    if report.when == "call" or (report.when == "setup" and report.outcome != "passed"):
        o[report.nodeid] = "xfail" if hasattr(report, "wasxfail") else report.outcome
    elif report.when == "teardown" and report.outcome == "failed":
        o[report.nodeid] = "error"


def pytest_assertion_pass(item, lineno, orig, expl):
    if not _ENABLED["on"]:
        return
    try:
        if _ROOT["path"]:
            expl = expl.replace(_ROOT["path"], "<ROOT>")
        atom, why = _plain_atom(expl)
        if atom is None:
            _UNRECORDABLE["plain_" + (why or "empty")] += 1
            return
        _add("plain_asserts", (atom,))
    except Exception:
        _UNRECORDABLE["plain_error"] += 1


def _dump(path, obj):
    with open(path, "w") as f:
        json.dump(obj, f, indent=0, sort_keys=True)


def pytest_unconfigure(config):
    out = getattr(config, "_check_ledger_dir", None)
    if not out:
        return
    os.makedirs(out, exist_ok=True)
    for k, counter in _LEDGER.items():
        rows = sorted([list(a), n, _FIRST_NODE[k][a]] for a, n in counter.items())
        _dump(os.path.join(out, k + ".json"), rows)
    per_module = defaultdict(Counter)
    for nid, n in _TESTS["collected"].items():
        per_module[nid]["collected"] = n
    for nid, oc in _TESTS["outcomes"].items():
        per_module[_module_of(nid)][oc] += 1
    _dump(os.path.join(out, "tests.json"), {
        "per_module": {m: dict(c) for m, c in sorted(per_module.items())},
        "outcomes": dict(sorted(_TESTS["outcomes"].items())),
    })
    meta = {"ledger_version": LEDGER_VERSION, "unrecordable": dict(_UNRECORDABLE), "wrapped_methods": _WRAPPED["n"],
            "python": sys.version.split()[0], "args": list(config.args)}
    for m in ["numpy", "jax", "pytest", "autogalaxy", "autoarray"]:
        mod = sys.modules.get(m)
        meta[m] = {"version": getattr(mod, "__version__", None), "file": getattr(mod, "__file__", None)} if mod else None
    _dump(os.path.join(out, "meta.json"), meta)


# ---------------------------------------------------------------------------
# compare CLI
# ---------------------------------------------------------------------------


def _load(d, k):
    with open(os.path.join(d, k + ".json")) as f:
        rows = json.load(f)
    return {tuple(a): (n, nid) for a, n, nid in rows}


def _f(s):
    try:
        return float(s)
    except Exception:
        return None


def _tighter_or_equal(kind, tol_after, tol_before):
    """True if tol_after is no looser than tol_before (componentwise)."""
    if len(tol_after) != len(tol_before):
        return False
    for ta, tb in zip(tol_after, tol_before):
        if ta == tb:
            continue
        if ta.startswith("decimal=") and tb.startswith("decimal="):
            if int(ta[8:]) < int(tb[8:]):
                return False
            continue
        fa, fb = _f(ta), _f(tb)
        if fa is None or fb is None or fa > fb:
            return False
    return True


_NTOL = {"approx": 2, "assert_allclose": 3, "allclose": 3, "isclose": 3,
         "assert_array_almost_equal": 1, "assert_array_equal": 0, "array_equal": 0}


def _split(atom):
    kind = atom[0]
    nt = _NTOL.get(kind, 0)
    # (kind, actual, expected, *tol, outcome)
    key = (kind, atom[1], atom[2], atom[-1])
    tol = tuple(atom[3:3 + nt])
    return key, tol


def compare(before, after, max_show=200):
    failed = False
    print(f"before: {before}\nafter:  {after}\n")
    vers = []
    for d in (before, after):
        try:
            with open(os.path.join(d, "meta.json")) as f:
                vers.append(json.load(f).get("ledger_version", 1))
        except OSError:
            vers.append(None)
    if vers[0] != vers[1] or vers[0] != LEDGER_VERSION:
        print(f"RESULT: REFUSED - ledger versions before={vers[0]} after={vers[1]}, tool={LEDGER_VERSION}; retake both with this check_ledger.py")
        return 2
    for k in ["comparisons", "plain_asserts", "calls"]:
        b, a = _load(before, k), _load(after, k)
        nb_mult = sum(n for n, _ in b.values())
        na_mult = sum(n for n, _ in a.values())
        print(f"== {k}: atoms before {len(b)} (multiset {nb_mult}, {nb_mult - len(b)} exact duplicates collapsed), "
              f"after {len(a)} (multiset {na_mult}, {na_mult - len(a)} collapsed)")
        missing = [x for x in b if x not in a]
        lost, loosened, tightened = [], [], []
        if k == "comparisons":
            by_key = defaultdict(list)
            for x in a:
                kk, t = _split(x)
                by_key[kk].append(t)
            for x in missing:
                kk, t = _split(x)
                cands = by_key.get(kk)
                if not cands:
                    lost.append(x)
                elif any(_tighter_or_equal(kk[0], ta, t) for ta in cands):
                    tightened.append(x)
                else:
                    loosened.append((x, cands))
        else:
            lost = missing
        print(f"   lost {len(lost)}, loosened {len(loosened)}, tightened (ok) {len(tightened)}, "
              f"new after {len([x for x in a if x not in b])}")
        for x in sorted(lost)[:max_show]:
            print(f"   LOST {list(x)}   [before: {b[x][1]}]")
        for x, c in sorted(loosened)[:max_show]:
            print(f"   LOOSENED {list(x)} -> after tolerances {sorted(set(c))}   [before: {b[x][1]}]")
        if lost or loosened:
            failed = True
        print()

    tb = json.load(open(os.path.join(before, "tests.json")))["per_module"]
    ta = json.load(open(os.path.join(after, "tests.json")))["per_module"]
    print("== per-module tests (collected/passed/skipped/failed) before -> after")
    tot_b, tot_a = Counter(), Counter()
    for m in sorted(set(tb) | set(ta)):
        cb, ca = Counter(tb.get(m, {})), Counter(ta.get(m, {}))
        tot_b.update(cb)
        tot_a.update(ca)
        fmt = lambda c: f"{c['collected']}/{c['passed']}/{c['skipped']}/{c['failed'] + c['error']}"
        mark = "" if fmt(cb) == fmt(ca) else "   *"
        print(f"   {m}: {fmt(cb)} -> {fmt(ca)}{mark}")
    print(f"   TOTAL: collected {tot_b['collected']} -> {tot_a['collected']}, passed {tot_b['passed']} -> "
          f"{tot_a['passed']}, skipped {tot_b['skipped']} -> {tot_a['skipped']}, failed {tot_b['failed']} -> {tot_a['failed']}")
    if tot_a["failed"] or tot_a["error"]:
        failed = True
    print("\nRESULT:", "FAIL" if failed else "PASS (0 lost, 0 loosened)")
    return 1 if failed else 0


if __name__ == "__main__":
    if len(sys.argv) >= 4 and sys.argv[1] == "compare":
        sys.exit(compare(sys.argv[2], sys.argv[3]))
    print(__doc__)
    sys.exit(2)
