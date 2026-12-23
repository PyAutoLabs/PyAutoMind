- issue: https://github.com/PyAutoLabs/autogalaxy_workspace/issues/298
- completed: 2026-12-23
- workspace-pr: https://github.com/PyAutoLabs/autogalaxy_workspace/pull/299
- summary: the `multi_dataset` tutorials mask every dataset; before, every entry held the last dataset's data and noise map.
- not checked: a real fit (the scripts were run in test mode, which skips the sampler)
- follow-up: draft/maintenance/autolens_workspace/rerender_multi_dataset_modeling_page.md

## Original prompt

# Six autogalaxy multi_dataset tutorials fit their last dataset several times

Type: bug
Target: autogalaxy_workspace
Repos:
- autogalaxy_workspace
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: after masking, each entry of `dataset_list` equals its own dataset's data and noise map
Unattended: ready
Lane: any
Filed: 2026-12-23
Issued: 2026-12-23

Issue: https://github.com/PyAutoLabs/autogalaxy_workspace/issues/298

The same bug as PyAutoLabs/autolens_workspace#770: `dataset.apply_mask(mask=mask) for imaging, mask in zip(dataset_list, mask_list)` never uses `imaging`. On `main` on 2026-12-23, under `scripts/multi_dataset/`: `modeling.py`, and `modeling.py` in `features/dataset_offsets`, `features/one_by_one`, `features/pixelization`, `features/same_wavelength` and `features/wavelength_dependence`.

Fix: `for dataset, mask in zip(...)`, then regenerate the notebooks.
