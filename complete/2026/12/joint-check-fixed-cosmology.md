## joint-check-fixed-cosmology
- completed: 2026-12-24
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/982 (merged 12c94830df)
- approved: cloud Growth run of 12 bugs, launched by the human 2026-12-24; merged on the human's message "merge the green PRs in the right order"
- review: by the orchestrating session, not a separate review agent; CI green. Before merging, the 15 PRs of the run were merged together and all four library suites run: PyAutoArray, PyAutoGalaxy (3791) and PyAutoLens (1657) passed with no failure; PyAutoFit had only the 18 failures main has in that container. The merged mains equal the tested trees.
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/982
- summary: The joint model check compares fixed cosmologies and the classes of fixed mass profiles between datasets. No numbers change. The class rule also refuses near-identical pairs (NFW and a round NFWSph); base.copy() avoids it. Follow-ups filed: joint_fit_refuses_linear_light_and_mass_profiles, joint_check_misses_fixed_values_within_a_band, subhalo_traced_with_analysis_cosmology.

## Original prompt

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
