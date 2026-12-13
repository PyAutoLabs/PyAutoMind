# North-up phase 2d: should_simulate deletes only datasets positively marked as simulations (PyAutoArray)

Type: feature
Target: autoarray
Repos:
- PyAutoArray
Difficulty: medium
Autonomy: human-required
Priority: normal
Status: draft
Consequence: judge
Lane: any
Epic: active/north_up_imaging_staged.md (stage 1, phase 2, piece 2d of 2a-2d)
Filed: 2026-12-13
Witness: a dataset directory with no simulation marker is never deleted (clear "cannot verify, delete manually" message instead); a marked stale simulation is regenerated; PYROWS and frame cards never feed the predicate.

Destructive-predicate change; needs its own review (as the docstring at `dataset_util.py:640-646` demands). OPEN RULING (deferred by the human 2026-12-13 to pick-up): existing simulated datasets have no marker, so they stop being auto-regenerated (stale-capped local data returns, autolens_workspace_test#260) unless a one-time marker migration is accepted. Decide before planning.

Survey 2026-12-13: `autoarray/util/dataset_util.py:559-725` (`should_simulate`), wrapped by `simulate_if_needed` (:728). Under `PYAUTO_SMALL_DATASETS=1` any existing directory not positively `SMALLDAT=T` at the current cap is `rmtree`d (:703-707); at full resolution a missing card falls back to a shape heuristic that can also `rmtree` (:718-720). Minimal change: `rmtree` only with a positive simulation marker (e.g. `PYSIM='T'` stamped by the library's simulator write path, or a sidecar) plus the existing regime test. Simulators are workspace scripts, so stamping is a library default on the simulator write path or a workspace touch (then a release comes first).
