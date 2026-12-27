- completed: 2026-12-27
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/165
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/669

Cloud Growth shift of 2026-12-27. Merged on the human's approval in chat ("Yes do it all prm I approve").

- **What changed:** JWST injections with less than about 1 nJy on a chip are added (3a0c985). HST is unchanged.
- **Side effect:** a bright source that only grazes a chip is now processed on that chip too. By reading, without `inject_psf` a chip with few stars could then raise `InsufficientStarsError`.
- **Not tested on a real reduction.**

## Original prompt

# JWST injections below about 1 nJy per chip are skipped silently

Type: bug
Target: PyAutoReduce
Repos:
- PyAutoReduce
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: a 0.5 nJy source injected into a synthetic NIRCam frame is added; a source that misses the chip is still skipped; HST results are unchanged.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-26

`inject_into_exposures` (`autoreduce/inject/imaging.py:295`) skips a chip when the rendered flux is at most `MIN_OVERLAP_FRACTION * max(input_flux, 1.0)`. The constant is meant as a fraction of the input flux. JWST input is in Jy, so `max(..., 1.0)` always picks 1.0 and the cut becomes 1 nJy, whatever the source.

Reproduced on `main` (3d6347173) with the synthetic NIRCam frame of `test_autoreduce/test_inject.py`:

| Input | Added |
|---|---|
| 1e-6 Jy | 1e-6 Jy |
| 2e-9 Jy | 2.1e-9 Jy (Poisson noise) |
| 5e-10 Jy | 0, with no warning |

The only trace is an empty `chips` list, the same as for a source off the chip. A brighter source with less than 1 nJy on a chip is lost from that chip too.

The likely fix is `overlap <= MIN_OVERLAP_FRACTION * input_flux`, which still skips an input of zero flux.

Source: cloud Remodelling shift, 2026-12-26, left out when its bugs were filed; filed at the human's request after a review of the shift.
