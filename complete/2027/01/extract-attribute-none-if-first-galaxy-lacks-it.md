- completed: 2027-01-01
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/941
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/941
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/1005
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/1005

Fixed from chat, no issue. Merged on the human's command ("Prm and merge once CI is green"). No independent review.

- **What changed:** `Galaxy`, `Galaxies`, `MassProfile` and `Tracer` share one function for `extract_attribute`. The order of the galaxies does not matter, and `filter_nones` works, on `Galaxies` too.
- **Found on the way and fixed:** an integer value gave `None` and hid the values after it; `Galaxy` left out values of 0.0; coordinates raised a `ValueError` if one profile had none.
- **Not done:** `positions_likelihood_from` takes the shear's centre if it is first, `draft/bug/autolens/mass_centre_distance_uses_the_shear_centre.md`.

## Original prompt

# extract_attribute returns None for every galaxy when the first one lacks the attribute

Type: bug
Target: autolens
Repos:
- PyAutoLens
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: high
Status: draft
Consequence: judge
Witness: Tracer and Galaxies extract_attribute give the same values, whatever the order of the galaxies, and Tracer honours filter_nones; the tests fail on the present code.
Review-minutes: 6
Unattended: ready
Lane: any
Filed: 2026-12-31

Found by the Homeostasis shift 2026-12-31-pm2, in a triage of 68 tests which check nothing.

**Reproduced** on main. Two galaxies at one redshift, one with only an `ExternalShear`, one with an `IsothermalSph(einstein_radius=1.3)`; `extract_attribute(cls=MassProfile, attr_name="einstein_radius")`:

| Order | `Galaxies` | `Tracer` |
|---|---|---|
| mass galaxy first | `[1.3, None]` | `[1.3, None]` |
| shear galaxy first | `None` | `None` |

Within one `Galaxy` the order does not matter. See `autolens/lens/tracer.py:1409`, `autogalaxy/galaxy/galaxies.py:385`. `Tracer.extract_attribute` also ignores its `filter_nones`. No error is raised, so a user reads "no Einstein radius". `test_tracer.py:840` runs the case and asserts nothing.

**Look at too.** `autolens/analysis/result.py:507` takes `mass_centre[0]` of all mass profiles for `mass_centre_radial_distance_min`. `ExternalShear` has a `centre` of (0, 0), so with the shear first that is used in place of the mass centre (read, not run).
