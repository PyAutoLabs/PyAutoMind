- completed: 2026-12-27
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/165
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/669

Cloud Growth shift of 2026-12-27. Merged on the human's approval in chat ("Yes do it all prm I approve").

- **What changed:** Keck frame manifests write `target_pixel` as `[x, y]`, as HST and JWST do (82ed87f). `MANIFEST_VERSION` goes from 6 to 7.
- **Old files:** Keck manifests already on disk keep `[y, x]`; `docs/design/fits_contract.md` says to swap them.
- **Not tested on a real reduction.**

## Original prompt

# Keck frame manifests write target_pixel as y, x; HST and JWST write x, y

Type: bug
Target: PyAutoReduce
Repos:
- PyAutoReduce
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: in a synthetic Keck reduction with the target off-centre by different amounts in x and y, `target_pixel` is `[x, y]` in the cutout, the order the HST test `test_target_pixel_roundtrip` checks.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-26

`target_pixel` in `frames/manifest.json` has two orders:

- `autoreduce/package/frames.py:459` (HST, JWST) writes `[x, y]`.
- `autoreduce/package/keck_frames.py:278` writes `[centre[0] - stamp_origin[0], centre[1] - stamp_origin[1]]`, and both of those are `(y, x)`.

Code that reads every manifest the same way swaps the axes of a Keck target. This is from reading; no Keck reduction was run.

Recommended: change Keck to `[x, y]`, because HST and JWST already share it and it is tested. Check for readers of the Keck order first, in PyAutoReduce and downstream. Existing Keck manifests keep the old order, so raise `MANIFEST_VERSION` and state the order in `docs/design/fits_contract.md`, which does not give it.

Source: cloud Remodelling shift, 2026-12-26, left out when its bugs were filed; filed at the human's request after a review of the shift.
