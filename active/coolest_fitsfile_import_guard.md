# Unguarded coolest import fails the Colab gate and blocks the release

Type: bug
Target: PyAutoLens
Repos:
- PyAutoLens
Difficulty: small
Autonomy: supervised
Priority: high
Status: active
Filed: 2026-12-21
Issued: 2026-12-21
Consequence: judge
Witness: Heart's import scan reports every `coolest` import in `autolens/interop/coolest.py` as guarded, and the next release rehearsal passes install check F.

## Request (verbatim, 2026-12-21)

"Make the fix"

## Context

Release rehearsal PyAutoHeart run 50899300935 failed check F: `coolest (autolens/interop/coolest.py:254)`.
`_attach_fits` (PyAutoLens#951) imports `FitsFile` outside the `_coolest_modules()` guard. Plan: the issue.
