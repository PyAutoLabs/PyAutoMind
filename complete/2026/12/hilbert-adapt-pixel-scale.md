- completed: 2026-12-29
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/808
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/675
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/808

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("A intake issue for it then prm").

- **What changed:** `Hilbert(frame_independent=False)` uses the pixel scale of the adapt image.

## Original prompt

# Hilbert uses the pixel scale of the mask for an adapt image…

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
Themes:
- pixelization
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: a `Hilbert` mesh from an adapt image with half the pixel scale of the mask lies where the image is bright, with `frame_independent=False` and `True`.
Review-minutes: 4
Unattended: ready
Lane: any

`Hilbert(frame_independent=False)`, the default, interpolates the adapt image with the pixel scale of the mask, not with that of the image. If the two differ, the mesh points land in the wrong places. PyAutoArray#800 fixed the same omission for the origin.

The code is `autoarray/inversion/mesh/image_mesh/hilbert.py`. Adapt images normally have the resolution of the data, and for those nothing may change.

Source: cloud Growth shift of 2026-12-27 (PyAutoMind#670).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/file2/hilbert_scale.md -->
