- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/770
- completed: 2026-12-23
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/771
- summary: the `multi_dataset` tutorials mask every dataset; before, every entry held the last dataset's data and noise map.
- not checked: a real fit (the scripts were run in test mode, which skips the sampler)
- follow-up: draft/maintenance/autolens_workspace/rerender_multi_dataset_modeling_page.md

## Original prompt

# Five multi_dataset tutorials fit their last dataset several times, not every dataset

Type: bug
Target: autolens_workspace
Repos:
- autolens_workspace
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: after masking, each entry of `dataset_list` has its own data and pixel scale
Unattended: ready
Lane: any
Filed: 2026-12-22
Issued: 2026-12-23

Issue: https://github.com/PyAutoLabs/autolens_workspace/issues/770

The masking step is `dataset_list = [dataset.apply_mask(mask=mask) for imaging, mask in zip(dataset_list, mask_list)]`. It never uses the loop variable `imaging`; `dataset` is left over from the plotting loop above it, so every entry is the last dataset. Found on `main` on 2026-12-22 in:

- `scripts/multi_dataset/modeling.py`
- `scripts/multi_dataset/features/dataset_offsets/modeling.py`
- `scripts/multi_dataset/features/one_by_one/modeling.py`
- `scripts/multi_dataset/features/pixelization/modeling.py`
- `scripts/multi_dataset/features/wavelength_dependence/modeling.py`

Fix: `for dataset, mask in zip(...)`, then regenerate the notebooks. The sixth, `same_wavelength/modeling.py`, is fixed in joint-inversion phase 3. Check autogalaxy_workspace and the assistants for the same line.
