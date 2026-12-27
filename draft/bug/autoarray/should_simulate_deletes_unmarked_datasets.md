# `should_simulate` can delete dataset folders that are not marked as simulations

Type: bug
Target: autoarray
Repos:
- PyAutoArray
Difficulty: medium
Autonomy: human-required
Priority: normal
Status: draft
Consequence: judge
Lane: any
Origin: split out of the north-up imaging epic 2026-12-13 (was piece 2d); not part of that epic any more
Filed: 2026-12-13
Witness: a dataset directory with no simulation marker is never deleted (clear "cannot verify, delete manually" message instead); a marked stale simulation is regenerated; PYROWS and frame cards never feed the predicate.

Destructive-predicate change; needs its own review (as the docstring at `dataset_util.py:640-646` demands). OPEN RULING (deferred by the human 2026-12-13 to pick-up): existing simulated datasets have no marker, so they stop being auto-regenerated (stale-capped local data returns, autolens_workspace_test#260) unless a one-time marker migration is accepted. Decide before planning.

Survey 2026-12-13: `autoarray/util/dataset_util.py:559-725` (`should_simulate`), wrapped by `simulate_if_needed` (:728). Under `PYAUTO_SMALL_DATASETS=1` any existing directory not positively `SMALLDAT=T` at the current cap is `rmtree`d (:703-707); at full resolution a missing card falls back to a shape heuristic that can also `rmtree` (:718-720). Minimal change: `rmtree` only with a positive simulation marker (e.g. `PYSIM='T'` stamped by the library's simulator write path, or a sidecar) plus the existing regime test. Simulators are workspace scripts, so stamping is a library default on the simulator write path or a workspace touch (then a release comes first).

## Added 2026-12-27: the opposite gap, seen in a sweep

At full resolution `should_simulate` reads only `<dataset_path>/data.fits`. Reduced 16 x 16 datasets with other names, such as `g_data.fits` in the multi-dataset folders, are not recognised as reduced and are kept. The full-size `multi_dataset/jax_likelihood/rectangular*` scripts of autolens_workspace_test then load them and fail for no real reason.

The docstring lists this under "Known gap" and calls it deliberate, because reading more files there means deleting more folders. It therefore depends on the ruling above: with a simulation marker, the full-resolution branch could safely read the same three layouts as the capped one. Until then, deleting the dataset folder by hand fixes a failing local run.

Source: follow-up of the cloud Growth shift of 2026-12-27 (PyAutoMind#669).
