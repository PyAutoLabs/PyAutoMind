- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/960
- completed: 2026-12-22
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/962
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/962
- summary: a joint lens fit accepts one `MassField` (e.g. an external shear) shared by every dataset; the model check wrongly compared the field's id and raised.
- found by: phase 3 of joint-inversion; its smoke tests need this fix.

## Original prompt

# AnalysisImagingJoint raises for every lens model with a MassField

Type: bug
Target: autolens
Repos:
- PyAutoLens
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: a joint model with a shared external shear passes `joint_model_check`; one whose datasets have different shears still raises
Unattended: ready
Lane: any
Epic: joint-inversion
Filed: 2026-12-22
Issued: 2026-12-22

`joint_model_check` compares every attribute of each dataset's mass profiles and fields. A `MassField` is an `af.ModelObject`, so it has a unique `id`, which differs between the datasets even when `base.copy()` shares every prior. The check therefore raises "The lens model parameter fields.id differs between datasets 0 and 1" for any joint fit with a shared `MassField`, i.e. any with an external shear.

Found building joint-inversion phase 3 (`active/joint_inversion_p3_same_wavelength.md`), which needs it. The phase 2 tests and scripts have no shear.

Fix: leave the object's `id` out of the comparison in `_lensing_path_value_dict_from`.
