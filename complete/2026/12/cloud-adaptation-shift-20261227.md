- completed: 2026-12-27
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/796, https://github.com/PyAutoLabs/PyAutoGalaxy/pull/929
- workspace-pr: https://github.com/PyAutoLabs/autolens_profiling/pull/598, https://github.com/PyAutoLabs/autofit_inference/pull/27
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/796
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/929

Three-hour cloud Adaptation shift of 2026-12-27, four agents, 16 experiments. No issue and no prompt: it was launched from chat. Merged on the human's `/prm`.

- **PyAutoArray#796** (d3b665023): the PSF blur of a light profile uses a smaller FFT. JAX likelihoods with Gaussian light run 25 to 35 % faster on CPU, with the same answer.
- **PyAutoGalaxy#929** (53eb76530): the gradient of those likelihoods is about 62 % faster on CPU.
- **autolens_profiling#598** (fe2be6a98) and **autofit_inference#27** (22f0cb0c6): the results, plans and notes. #598 also repairs `main`'s lint, which PyAutoArray#797 had broken.
- **Not tested:** both speed-ups on a GPU or on RAL's CPUs.
- **Known difference:** where every galaxy is perfectly round, the new gradient differs from the old by 4 parts in 10^9. Which is closer to the truth is not known.
- **Follow-ups** are filed under `draft/`; they cite #598 or #27 as evidence.
