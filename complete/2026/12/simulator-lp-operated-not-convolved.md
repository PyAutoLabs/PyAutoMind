- completed: 2026-12-30
- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/925
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/999
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/987
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/999

Reported by tommaso-gallo (issue #925), fixed by seagrady22 (#987). Merged on the human's command in chat ("try merge the original pr").

- **What changed:** `SimulatorImaging` no longer convolves `lp_operated` profiles with the PSF.
- **Note for the release:** datasets already simulated with `lp_operated` profiles are wrong. All other simulations are bit-identical.
- **Why two pull requests:** the branch on the contributor's fork was 88 commits behind and could not be updated from here. #999 carries their commits unchanged, merged with `main`.
- **Left over:** three related faults, fixed in PyAutoGalaxy#937 and PyAutoLens#1000, and two drafts in `draft/bug/autogalaxy/`.
