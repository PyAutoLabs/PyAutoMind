- completed: 2027-01-02
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/783

Built by cloud shift 2027-01-01-pm, no issue. Reviewed by a separate agent. Merged on the human's command ("Yes to all fix and prm").

Both scripts use the values of the fitted model.

## Original prompt

# Two scripts print or build something other than the fitted model

Type: bug
Target: autolens_workspace
Repos:
- autolens_workspace
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: glance
Witness: `source_science.py` prints the solved intensities of the Gaussians, not 0.1, and `tracer_no_perturb` contains the shear of the model.
Review-minutes: 3
Unattended: ready
Lane: any
Filed: 2026-12-31

The same kind of fault as autolens_workspace#778 fixes in the results guides. Do it after #778.

1. `scripts/imaging/features/multi_gaussian_expansion/source_science.py:200` prints the intensity of the `Basis`, an unused default of 0.1. The reviewer of #778 ran this replacement:

```python
intensity_list = [
    float(gaussian.intensity) for gaussian in tracer.galaxies[1].bulge.profile_list
]
print(f"Intensities of the Source Galaxy's Gaussians: {intensity_list} e- s^-1")
```

2. `scripts/imaging/features/advanced/subhalo/sensitivity/slam_source_pixelized.py:679`: `tracer_no_perturb` leaves out the shear. Nothing uses it today (read, not run). Add `fields=instance.fields,` after the list of galaxies, as at line 616.
3. `scripts/guides/using_jax.py:149`: the example tracer has no `fields`. Check whether its model has a shear.
4. `notebooks/point_source/features/time_delays.ipynb` holds assistant text that its script no longer has.

Regenerate the notebooks.

Source: cloud shift 2026-12-31-pm, final review of autolens_workspace#778.
