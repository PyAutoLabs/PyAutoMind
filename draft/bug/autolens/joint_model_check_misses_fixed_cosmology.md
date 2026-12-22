# joint_model_check does not compare fixed cosmologies between datasets

Type: bug
Target: autolens
Repos:
- PyAutoLens
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Epic: joint-inversion
Filed: 2026-12-22

Found by the independent review of PyAutoLens#962, by reading the code; not reproduced yet.

`autolens/imaging/model/joint/model_check.py` says every dataset of a joint fit must share its cosmology. Free cosmology priors are compared, but `_lensing_path_value_dict_from` collects fixed values only from galaxies, mass profiles and `MassField`s. Datasets with different fixed cosmologies would pass the check. Two fixed profiles of different classes with the same attribute values would also pass.
