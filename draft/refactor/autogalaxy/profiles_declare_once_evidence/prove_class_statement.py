"""The same derivation written as an ordinary class statement with keywords,
through `__init_subclass__` on the root profile class, with a check that the
identifier, the MRO, the image and the deflections match the hand-written class."""
import inspect, warnings
warnings.filterwarnings("ignore")
import numpy as np
import autofit as af
import autogalaxy as ag
from autofit.mapper.identifier import Identifier
from autogalaxy.profiles.geometry_profiles import GeometryProfile
from autogalaxy.profiles.light.linear.abstract import LightProfileLinear
from autogalaxy.profiles.light.operated.abstract import LightProfileOperated
from autogalaxy.profiles.light_and_mass_profiles import LightMassProfile
import derive as d

def __init_subclass__(cls, fixed=None, init_from=None, signature_from=None, defaults=None, **kwargs):
    super(GeometryProfile, cls).__init_subclass__(**kwargs)
    if fixed is None and init_from is None:
        return
    built = d.derive(cls.__name__, cls.__module__, cls.__bases__, init_from=init_from,
                     signature_from=signature_from, fixed=fixed, defaults=defaults)
    cls.__init__ = built.__init__

GeometryProfile.__init_subclass__ = classmethod(__init_subclass__)

lp, mp = ag.lp, ag.mp

def module(path):
    """Declare classes as if inside the real module, so the class path is the real one."""
    return {"__name__": path}

ns_lin = {**module("autogalaxy.profiles.light.linear.sersic"), "lp": lp, "LightProfileLinear": LightProfileLinear}
exec('''
class Sersic(lp.Sersic, LightProfileLinear, fixed={"intensity": 1.0}):
    """The elliptical Sersic light profile, its intensity solved for by the inversion."""

class SersicSph(Sersic, fixed={"ell_comps": (0.0, 0.0)}):
    """The spherical Sersic light profile, its intensity solved for by the inversion."""
''', ns_lin)
ns_lmp = {**module("autogalaxy.profiles.light_and_mass_profiles"), "lp": lp, "mp": mp, "LightMassProfile": LightMassProfile}
exec('''
class Sersic(lp.Sersic, mp.Sersic, LightMassProfile, init_from=(lp.Sersic, mp.Sersic), signature_from=mp.Sersic):
    """The elliptical Sersic light and mass profile."""

class Exponential(Sersic, LightMassProfile, fixed={"sersic_index": 1.0}):
    """The elliptical exponential light and mass profile."""
''', ns_lmp)

grid = ag.Grid2D.uniform(shape_native=(40, 40), pixel_scales=0.1)
ok = True
for old, new in ((ag.lp_linear.Sersic, ns_lin["Sersic"]), (ag.lp_linear.SersicSph, ns_lin["SersicSph"]),
                 (ag.lmp.Sersic, ns_lmp["Sersic"]), (ag.lmp.Exponential, ns_lmp["Exponential"])):
    kw = dict(centre=(0.1, -0.2), effective_radius=0.9)
    if "ell_comps" in inspect.signature(old).parameters: kw["ell_comps"] = (0.1, 0.05)
    a, b = old(**kw), new(**kw)
    same_id = str(Identifier(af.Model(old))) == str(Identifier(af.Model(new)))
    same_mro = [c.__qualname__ for c in old.__mro__] == [c.__qualname__ for c in new.__mro__]
    img = np.array_equal(np.asarray(a.image_2d_from(grid=grid).array), np.asarray(b.image_2d_from(grid=grid).array))
    extra = ""
    if hasattr(a, "deflections_yx_2d_from"):
        extra = " deflections_equal=%s" % np.array_equal(np.asarray(a.deflections_yx_2d_from(grid=grid).array), np.asarray(b.deflections_yx_2d_from(grid=grid).array))
    print(f"{old.__module__.split('profiles.')[1]}.{old.__name__}: identifier={same_id} mro={same_mro} image_equal={img}{extra} sig={inspect.signature(new)}")
    ok &= same_id and same_mro and img
print("class-statement form:", "all identical" if ok else "MISMATCH")
