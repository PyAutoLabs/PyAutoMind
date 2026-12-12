# Small-datasets cap crops imaging data but leaves the noise covariance matrix full-size

Type: bug
Target: autoarray
Repos:
- PyAutoArray
Themes:
- testing
Difficulty: small
Autonomy: supervised
Priority: normal
Status: active
Issued: 2026-12-12
Consequence: judge
Witness: With PYAUTO_SMALL_DATASETS=1, a default `Imaging.from_fits` of an 18x18 image with a full 324x324 diagonal covariance (variance = 1 + disk pixel id) returns a 256x256 covariance whose diagonal equals 1 + the retained data values; a covariance already built for the capped 16x16 pixels (256x256) is used as given; with the env var unset nothing changes; and an image narrower than the cap on one axis is cropped per axis, never with a negative slice.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-12

## Request (verbatim, human 2026-12-12)
Do this task here: "Fix small-datasets crop leaving covariance uncropped"

## Finding
Found 2026-12-12 during the independent reviews of PyAutoArray#738 (north-up import); pre-existing on main.

With `PYAUTO_SMALL_DATASETS=1`, `Imaging.from_fits` (autoarray/dataset/imaging/dataset.py) centre-crops data and
noise-map to 16x16 via `cap_array_2d_for_small_datasets` (autoarray/util/dataset_util.py), but a full-image
`noise_covariance_matrix` (e.g. 324x324 for an 18x18 image) is passed through uncropped, so the dataset holds 256
pixels and a 324x324 covariance. A covariance already built for the capped pixels (256x256) currently works and
must keep working.

Branch feature/north-up-import (uncommitted, #738) adds `cap_noise_covariance_matrix_for_small_datasets` (crops only
a full-size matrix) but applies it only to opt-in orientation loads, so its default load stays identical to main.
This task applies it to the default load.

Related quirk: the cap's width slice goes negative for images narrower than 16 on one axis (18x10 gives 16x3,
off-centre). Masks and grids built under the cap become exactly 16x16 whenever either axis exceeds 16, so such
data mismatches them either way.
