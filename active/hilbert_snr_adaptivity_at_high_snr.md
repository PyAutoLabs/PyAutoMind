# HilbertSNR adaptivity on very bright sources (peak S/N of hundreds and above)

Type: research
Target: PyAutoArray
Repos:
- PyAutoArray
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: active
Issued: 2026-12-11
Issue: https://github.com/PyAutoLabs/PyAutoArray/issues/732
Consequence: judge
Review-minutes: 15
Lane: wsl-data
Filed: 2026-12-11

Follow-up to PyAutoLabs/PyAutoArray#731 (the interferometer adapt-image work), filed at the human's
request on 2026-12-11. Science project `~/Science/Science/development/adapt_snr_cap`.

## The human's words

> RPeak looks good but I agree its weird that its less adaptive at S/N 500 [...]
> ok intake the high S/N investigation but dont worry about it here

## Background

- In `results/interferometer_range/` (`scripts/interferometer_adapt_range.py`: 19 real lenses and
  4 parametric sources, peak S/N 5 to 1000), the meshes look less adaptive at S/N 500 and 1000.
  The imaging `HilbertSNR(pixels=1250)` mesh does the same as the interferometer Rpeak arm, so this
  is a question about `HilbertSNR`, the imaging default too, not about interferometers.
- Measured on 2026-12-11 (real lenses, SMA, medians), the share of mesh points on pixels with S/N
  >= 2 goes 0.81 / 0.89 / 0.95 / 0.96 at S/N 50 / 100 / 500 / 1000 (imaging). The clump contrast
  (points per pixel on the 5% brightest pixels / points per pixel at S/N 2-5) stays about 6.4-6.9
  from S/N 50 upwards. The noise-free, PSF-blurred wings rise above S/N 2 over most of the mask,
  so points spread over arcs and faint wings alike.
- This is the known limit already in the `HilbertSNR` docstring
  (`autoarray/inversion/mesh/image_mesh/hilbert_snr.py`): "for a very bright source (peak S/N of
  several hundred) nearly all detected emission is past the saturation, so points spread evenly
  over it". The soft transform `(x / (x + snr_soft)) ** soft_power` with `snr_soft=3` saturates
  well below those S/N values. The `peak` share (5%, `peak_power=8`) is the only part that keeps
  following the brightest pixels.
- `scripts/snr_range.py` (the PyAutoArray#714 range check) measured the same behaviour on imaging.

## What to do

1. Work out whether this loss of adaptivity matters: whether a bright source's reconstruction
   (residuals first, evidence second) gets better with a mesh that keeps following its structure
   at high S/N, using the existing `adapt_snr_cap` lenses made brighter as in `snr_range.py`.
2. If it does, compare candidate changes offline: a `snr_soft` that scales with the peak S/N, a
   logarithmic or power-law transform at high S/N, or a larger `peak` share or a lower
   `peak_power`. Measure them with the existing coverage metrics at peak S/N 5 to 1000, making
   sure the faint end (S/N 5 to 50), where the current default was chosen, does not change.
3. Show the human the comparison without a verdict. Any library change to the `HilbertSNR`
   default goes through start_dev afterwards.

## Rules

- Plan first and wait for approval before editing library or workspace code.
- Show the evidence; the human judges.
