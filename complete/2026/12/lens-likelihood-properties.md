# Measure likelihood properties

Merged [autolens_profiling #574](https://github.com/PyAutoLabs/autolens_profiling/pull/574) at f413df1c3 on 2026-12-23, closing [autolens_profiling #570](https://github.com/PyAutoLabs/autolens_profiling/issues/570). Phase 5 of the adaptation-pulse-insight epic.

`--properties` on a runtime script runs six checks of its likelihood and writes a `properties.json` for Pulse. It covers weak lensing (isothermal) and the source-plane point source. Run with `--auto`; the independent review took five rounds and ended CLEAN. The first GitHub run was red because three tests expected a simulated dataset on disk; they now simulate it.

Found: the source-plane point source has sharp dips where an image crosses the critical curve, about 0.003 from the test point. Its gradient check passes only because it looks at one point.

Human rulings, 2026-12-22: the five limits and their scopes ("agree the limits the reviewer agrees with"), kept in `TOLERANCES` in `property_witness.py`.

Left open:
- The fixed constants of the finer sampling have no human ruling.
- `repeat_abs_v1` needs one pixelised cell checked before it is agreed there. `mock_bias_se_v1` needs more mocks before it suits a point source.
- `local_shape` is always `inconclusive`. A separate "reported only" status would stop it adding to Pulse's unclear count. It needs a contract change, Pulse first.
- A plateau whose edge is close to the test point can still pass as smooth (31 of 1,800 random cases). The fix is to require both inner neighbours to differ from the middle.
- The validator accepts a new record that marks a limit "not agreed", and does not check the ruling text.
- Not tried on a real numba or Delaunay likelihood.

## Original prompt

# Measure likelihood properties

Type: feature
Target: autolens_profiling
Repos:
- autolens_profiling
Autonomy: supervised
Consequence: judge
Unattended: never
Difficulty: large
Issue: https://github.com/PyAutoLabs/autolens_profiling/issues/570
Issued: 2026-12-22
Epic: adaptation-pulse-insight
Phase: 5
Witness: smooth, jumping and broken test likelihoods are each told apart; a rejected model is never counted as a numerical failure

Phase 5 of [Adaptation](../draft/feature/pyautobrain/adaptation_pulse_insight_epic.md). Read "Plan (2026-12-22)" there first. The human merges.

**Extend `scripts/misc/hazards/`; do not build a second framework.** It already has typed measurements, a `--check` scan and 12 findings, but none is tied to a registered likelihood and Pulse receives none.

| Check | Evaluations | Applies to |
|---|---:|---|
| Same answer twice, alone, freshly compiled and in a batch | about 30 | all |
| Returns a value across the prior | 256 | all |
| Behaviour at parameter limits | about 4 per parameter | all with limits |
| Smoothness along three directions, two window sizes | 246 | all |
| Mock data at the true model, over noise realisations | 32 | all with a simulator |
| Local shape and degeneracy | 2 gradients per parameter | smooth JAX models only |

- **First:** add `properties` to `DAY_ZERO_EXCLUDED` in `scripts/misc/tooling/catalogue_lifecycle.py`, with a test that a property record from a later release does not un-stamp a runtime baseline (moved here from phase 2).
- Call the analysis likelihood directly. PyAutoFit's `Fitness` maps rejected models, NaN and infinity to the same value.
- Reuse `scripts/misc/gradient/fd_sweep.py` and the Delaunay roughness probe in `Science/scratch/delaunay_hilbert_2026-11-01/` (laptop only).
- A numba result describes numba, not the JAX likelihood.
- Small mocks can show a problem. They cannot show that a full fit is calibrated; that belongs to Insight.
- Report bias and scatter with uncertainty. Agree tolerances with the human before collecting. No universal thresholds.
- `active/gradient_correctness_sweep.md` keeps diagnosis and fixes. Measure, label with its mechanism names, and link.
- Slice before starting: the checks first, then one family at a time.

**Order:** after phase 2.
