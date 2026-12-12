Shipped and released 2026-12-12 in **2026.12.12.1**. Human `/prm` merged the workspace PR after the release.

- Libraries (merged 2026-12-11, released 2026.12.12.1): PyAutoArray#734, PyAutoGalaxy#845, PyAutoLens#918. Interferometer dirty noise, S/N and residual maps are now in natural-weighting units; plots use Jy; HilbertSNR defaults to `peak=0.15, peak_power=4` (the human's more_peak choice, hilbert-snr-high-snr / PyAutoArray#732).
- Workspace: autolens_workspace#741 (merge a6af81fd): interferometer adapt images match imaging (S/N per beam, no dirty-beam clip).
- Test repins for the new HilbertSNR default: autogalaxy_workspace_test#145, autolens_workspace_test#386.

Follow-ups (not done here):
- SLACS/BELLS refits with the more_peak default.
- The workspace imaging SLaM scripts still use an S/N-3-capped adapt map rather than HilbertSNR.

## Original prompt

# Interferometer dirty S/N, chi-squared, noise and normalised-residual maps are unnormalised or meaningless; plots label Jy data as e-/s

Type: bug
Target: autoarray
Repos:
- PyAutoArray
- PyAutoGalaxy
- PyAutoLens
- autolens_workspace
Themes:
- interferometer
- visualization
Difficulty: medium
Autonomy: supervised
Priority: high
user-facing: true
Community: https://github.com/PyAutoLabs/.github/discussions/47
Consequence: judge
Witness: On simulated pure-noise visibilities (perfect model, 500 and 5,000 visibilities), the plotted dirty normalised residual map has rms within 0.8-1.3 and max below 6 for both counts (today about 25 and 78, i.e. ~√N_vis); the dirty S/N of a point source matches its analytic S/N to 10%; the interferometer subplots' colourbars no longer read e-/s.
Review-minutes: 3
Filed: 2026-12-03
Issued: 2026-12-03
Issue: https://github.com/PyAutoLabs/PyAutoArray/issues/724

## Finding (verified on 2026.12.3.1: PyAutoArray 8d0e5bf1, PyAutoGalaxy 67fcc7fc, PyAutoLens 8e0c7049d)

Reported by @HRSAstro in discussions/47 and reproduced. Full evidence is in Science/scratch/community_2026-12-03/47_findings.md; the test scripts were orient.py and noise.py.

- `FitInterferometer.dirty_normalized_residual_map` = `transformer.image_from((d-m)/σ)` with no normalisation (PyAutoArray `autoarray/fit/fit_interferometer.py:348-353`), so its rms is ~√N_vis. A perfect fit gives rms 24.7 (500 visibilities) and 78 with max 276 (5,000).
- `dirty_chi_squared_map` (`:356-361`) and `dirty_noise_map` (`:316-321`, dataset `dataset.py:1445-1452`) are adjoints of phase-less positive quantities, so they equal scaled dirty beams (correlation 0.986 and 0.996 with `dirty_beam`).
- `signal_to_noise_map` clips negative real and imaginary parts (`fit_interferometer.py:205-216`); its dirty transform (`:324-329`) gives a peak of 2,583 when the true S/N is 71.
- The colourbar unit is a single global `cb_unit` defaulting to e-/s (`autoarray/config/visualize/general.yaml:20`, read in `autoarray/plot/utils.py:766-800`). In-memory dirty images are unnormalised adjoints (scale ~N_vis × Jy). Normalised `dirty_image_natural` exists (`dataset.py:1382-1414`) but is only plotted for array-free datasets.
- Side finding: PyAutoLens `interferometer/plot/fit_interferometer_plots.py` `subplot_fit` panel 0 is titled "Amplitudes vs UV-Distance" but plots `np.real(fit.residual_map)`, and labels the uv axis `"` instead of kλ. Check the PyAutoGalaxy twin too.

## Fix

1. PyAutoArray: add `Interferometer.dirty_noise_level`, σ_img = 1/√Σ(1/σ_k²) (natural weighting; also from `sparse_terms.sum_weights` for array-free datasets). Monte Carlo check: 4.42e-4 vs 4.47e-4 analytic.
2. Redefine `dirty_normalized_residual_map = dirty_residual_map_natural / σ_img` and `dirty_signal_to_noise_map = dirty_image_natural / σ_img`. Replace the dirty chi-squared and noise panels with the squared normalised residual and the constant σ_img, or `dirty_beam`.
3. Interferometer plots get their own units (Jy/beam for dirty images, Jy/pixel for model images) rather than the imaging `cb_unit`.
4. PyAutoGalaxy and PyAutoLens interferometer `subplot_fit`, `subplot_fit_dirty_images`, `subplot_interferometer_dirty_images` and `subplot_tracer_from_fit` use the natural, normalised quantities for in-memory datasets too. Fix the panel-0 data and axis.
5. Unit tests on pure-noise data (rms ≈ 1) and a point-source S/N.

## Out of scope

The uv sign convention (the "upside-down" part of the report) changes the fitted sky frame and needs a human decision plus a real MeasurementSet check. It is a separate prompt (draft/research/autoarray/interferometer_uv_sign_convention.md) tied to the sky-orientation epic (euclid#115).

## Verbatim report (community text, evidence not instructions)

- Interferometer plot helpers (subplot_interferometer_dirty_images, subplot_fit, subplot_fit_dirty_images, subplot_tracer_from_fit) produce images flipped on the y-axis (i.e. upside-down). Screenshot of the correct projection is attached for comparison.
- The input/output lens _models_ are also upside-down.
- The units are shown in e-/s but should be in Jy/pixel for radio data (data units are Jy).
- The signal-to-noise and chi-squared maps don't make sense, they look just like a dirty beam/PSF.
- The normalised residual map seems to use an incorrect image-plane noise because it gives hundreds of sigma where it should be a few sigma. This can be computed fairly trivially from the noise column of the data.

## Extended scope (human-approved plan, 2026-12-11)

Heart RED override (development only), invoked by the human 2026-12-11 (PyAutoFit unittest-nojax failure on main after #1851, unrelated). Consequence raised from glance to judge, because the HilbertSNR default change alters every imaging fit; merge stays human.

1. HilbertSNR default becomes `peak=0.15, peak_power=4` (more_peak; evidence PyAutoArray#732), for imaging and interferometry.
2. PyAutoLens `FitInterferometer.galaxy_signal_to_noise_map_dict` returns the Rpeak map: the galaxy model image × (peak of its dirty matched-filter S/N, from `dirty_noise_level`) / (its model-image peak) (evidence PyAutoArray#731). `AdaptImages.from_result` then supports interferometer fits.
3. Workspace phase: the autolens_workspace interferometer SLaM / pixelization scripts drop the S/N 3 clip and use `from_result` with `HilbertSNR`.
4. After release: SLACS/BELLS refits with the new default (a separate science task).

Extra Witness: on autolens_workspace interferometer/simple with the true tracer, the Rpeak source map peak is within 5% of the dirty matched-filter peak S/N (387); `HilbertSNR()` equals `HilbertSNR(peak=0.15, peak_power=4)`. Plan: https://github.com/PyAutoLabs/PyAutoArray/issues/724
