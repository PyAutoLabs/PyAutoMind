- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/953
- completed: 2026-12-21
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/954 (merged 65e2e3641f)
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/954
- approved: plan and merge approved by the human in chat 2026-12-21 ("Make the fix", "Merge when green")
- summary: `_attach_fits` imports `FitsFile` through `_coolest_modules()`, so a missing `coolest` package gives install instructions. The unguarded import (PyAutoLens#951) had failed Heart install check F in release rehearsal 50899300935. CI GREEN.
- not yet verified: check F itself, which only runs in a release rehearsal.

## Original prompt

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
