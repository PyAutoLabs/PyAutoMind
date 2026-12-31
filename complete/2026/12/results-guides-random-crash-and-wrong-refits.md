- completed: 2026-12-31
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/778

Cloud shift 2026-12-31-pm (`batches/2026-12-31-pm.md`). Merged on the human's command in chat ("2 prm"). Reviewed by a separate agent.

- **What changed:** `galaxies_fits.py` takes the tenth highest log likelihood, so a rejected sample can no longer stop it. Five refits in three results guides now include the shear and match the stored log likelihoods. `results/start_here.py` prints the solved intensities, and the multi-plane check uses the cosmology it was made with.
- **Not done:** `draft/bug/autolens_workspace/two_scripts_leave_out_solved_or_shear_values.md`.

## Original prompt

# The results guide galaxies_fits.py fails at random when row -10…

Type: bug
Target: autolens_workspace
Repos:
- autolens_workspace
Themes:
- ci-smoke
Difficulty: small
Autonomy: supervised
Priority: high
Memory: wiki/methods/concepts/aggregator-performance.md
Status: formalised
Consequence: judge
Witness: the lookup used by `scripts/guides/results/aggregator/galaxies_fits.py` returns an instance for a stored fit whose tenth-last row has `ell_comps` of magnitude 1 or more, where the present one raises `SamplesException`; the script and its notebook run under the smoke profile.
Review-minutes: 4
Unattended: ready
Lane: any

The Workspace Smoke of 2026-12-30 (PyAutoHeart run 52730523889) failed on this script with `SamplesException: The stored parameters returned by from_sample_index cannot be reconstructed as a model instance`. The notebook of the same script passed in the same run.

**Cause, about 95% sure.** The session had no autolens_workspace, so neither the script nor its traceback was seen: read the script first. According to PyAutoMind's records the script calls `from_sample_index(max(-10, -len(parameter_lists)))` in two places. A prior can draw `ell_comps` with a magnitude of 1 or more, which PyAutoGalaxy rejects. Nautilus still stores the row, with a log likelihood of -1e99 and a weight of 0. The script fails when row -10 is such a row: 136 of 20,000 prior draws, and 4 of 724 imitated fits. The library is right to raise.

**Proposed edit, in both places,** with `import numpy as np`, then regenerate the notebook:

```python
order = np.argsort(samples.log_likelihood_list)  # worst to best
sample_index = int(order[max(-10, -len(order))])
instance = samples.from_sample_index(sample_index=sample_index)
```

It failed on 0 of 678 stored fits. It also corrects the text, if that calls row -10 near the best: its median rank was about 142 of 300.

Check the other guides, and autogalaxy_workspace, for the same fixed index.

Source: cloud shift 2026-12-30-pm, Homeostasis.

<!-- formalised by the Intake (Conception) Agent on 2026-12-30 from file:/home/user/drafts/galaxies_fits.md -->
