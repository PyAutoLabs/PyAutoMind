- completed: 2026-12-28
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/991
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/670
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/991

Cloud Growth shift of 2026-12-27. Merged on the human's command in chat ("Prm all").

- **What changed:** a north-up twin setup refuses a PSF or noise map of unresolved orientation, unless it is the same upside down. Plain arrays give a warning.
- **Decision (2026-12-28):** saved setups, references and twins with such an array open with a warning. New ones are refused, also if made from the dataset of an opened twin.

## Original prompt

# North-up twins accept a noise map with unresolved rows

Type: bug
Target: PyAutoLens
Repos:
- PyAutoLens
Themes:
- twins
- orientation
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Filed: 2026-12-27
Consequence: judge
Witness: `dataset_from(noise_map=...)`, `with_(noise_map=...)` and a PSF given with unresolved rows raise `OrientationException` on a north-up setup, as data do; resolved ones are unchanged.
Review-minutes: 8
Unattended: ready
Lane: any

A twin refuses data whose sky frame does not match its setup with an `OrientationException` (PyAutoLens#990). A noise map or PSF loaded in the native row order of its FITS file, without a resolved orientation, is still accepted on a north-up setup. It can then be upside down relative to the data, without an error.

Reproduced on the branch of PyAutoLens#990 with `dataset_from(noise_map=...)` and `with_(noise_map=...)` (`autolens/twins/setup.py`). Data and masks in the same state are refused.

Decide what to do with a plain array or a symmetric PSF, which carry no orientation: refusing those would break scripts that work today.

Source: follow-up of the cloud Growth shift of 2026-12-27 (PyAutoMind#669).

<!-- formalised by the Intake (Conception) Agent on 2026-12-27 from file:/tmp/claude-0/s/169261710173/scratchpad/file/twins_accept_a_noise_map_or_psf_with_unresolved_rows.md -->
