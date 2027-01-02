- completed: 2027-01-02
- library-pr: https://github.com/PyAutoLabs/PyAutoCTI/pull/142

Built by cloud shift 2027-01-01-pm, no issue. Reviewed by a separate agent. Merged on the human's command ("Yes to all fix and prm").

The fault described below is fixed, with a pinned value derived independently by the reviewer. What is left is in `draft/bug/autocti/simulator_noise_faults_after_flat_field.md`. The human ruled on 2027-01-02 that a flat field lights only the first region on purpose.

## Original prompt

# Flat-field simulator: wrong read noise, seed ignored, and a crash without CTI

Type: bug
Target: autocti
Repos:
- PyAutoCTI
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Consequence: judge
Witness: Tests of via_flat_field_mode assert that the noise map squared is data plus read_noise squared, that one noise_seed gives one dataset, and that a dataset without CTI has Poisson noise and its cosmic rays.
Review-minutes: 7
Unattended: ready
Lane: any
Filed: 2026-12-31

Found by the Homeostasis shift 2026-12-31-pm2, while giving PyAutoCTI's empty tests an assertion (PyAutoCTI#140).

`SimulatorImagingCI.via_flat_field_mode` in `autocti/charge_injection/imaging/simulator.py` (lines 303-359):

1. **Read noise.** Lines 352-355 set the noise map to `sqrt(data + read_noise)`. Variances add, so it must be `sqrt(data + read_noise**2)`. With `read_noise=10` the noise map holds 10 of the 100 it should add. Only the first region of `layout.region_list` is treated.
2. **Seed.** Line 313 calls `np.random.poisson` without a seed, so `noise_seed` does not give a reproducible dataset.
3. **Without CTI.** Line 327 copies `pre_cti_data`, a plain array, not `pre_cti_data_poisson`. With `cti=None` and no read noise the call raises `AttributeError: 'numpy.ndarray' object has no attribute 'native'` (line 291). With read noise it runs, but the data has no Poisson noise and no cosmic rays (read from the code).

**Measured** on main (`cfd8017b`), 8 x 5 pixels, norm 100: noise map squared minus data is 10.0000 for `read_noise=10`, where 100 is right; two datasets with `noise_seed=1` differ.

**Reach.** No script in autocti_workspace or autocti_workspace_test uses `flat_field_mode`. The pinned noise 11.11607 in `test__flat_field_mode` holds fault 1 and must move.

**To check, not a claim.** `Dataset1D.from_pixel_line_dict` documents the warm pixel as the first entry of `data`, and the data in `test_parse_pixel_line.py` peaks at entry 12.
