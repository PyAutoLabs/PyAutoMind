- completed: 2026-12-27
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1902
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/930
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/990
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/669
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1902
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/930
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/990

Cloud Growth shift of 2026-12-27. Merged on the human's approval in chat ("Yes do it all prm I approve").

- **What changed:** with `remove_files=True`, cached adapt images and multiple-image positions are read from the results zip instead of being computed again (PyAutoFit c6045d75c and the readers in PyAutoGalaxy and PyAutoLens).
- **Grew during review:** each dataset of a joint fit now has its own cache. Before, every dataset was given the images and positions of whichever was cached first. Pipelines run with `remove_files=False` may have used the wrong ones: rerun them with a new `unique_tag` or output folder.
- **For users:** adapt images and positions of existing fits are computed once more. The positions file is now `multiple_image_positions_v2[_plane_<z>].json`.

## Original prompt

# Post-completion cache readers should read the preserved zip member instead of recomputing

Type: refactor
Target: PyAutoLens
Repos:
- PyAutoLens
- PyAutoGalaxy
- PyAutoFit
Themes:
- aggregator
- paths
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: glance
Witness: with `remove_files=True` and a completed zip containing `files/multiple_image_positions.json`, re-reading the cached multiple-image positions returns the archived values without re-running the point solver, and the same holds for the adapt-image SNR cache; a regression test asserts the solver/SNR computation is not re-entered.
Review-minutes: 10
Unattended: ready
Lane: any
Filed: 2026-09-10

Follow-up to the aggregator/`preserve_in_zip` fix
(`complete/2026/09/aggregator-sibling-dir-zip.md`, PyAutoFit#1602, merged
2026-09-10). Once
`preserve_in_zip` deletes the loose copy under `remove_files=True`, the two
post-completion cache readers no longer find a file on disk and fall through to
recomputing the cached artifact:

- PyAutoLens `Result._cached_multiple_image_positions_from`
  (@PyAutoLens/autolens/analysis/result.py:299-323) — one point solve.
- the PyAutoGalaxy adapt-image SNR cache
  (@PyAutoGalaxy/autogalaxy/analysis/adapt_images/adapt_images.py:14-27,134-135)
  — one SNR-image set.

That is one of each per stage boundary. Both should first look for the
preserved member inside the search's zip (a small read helper on
`AbstractPaths` in PyAutoFit, beside `preserve_in_zip`, is the natural home)
and only recompute when the member is absent too. Behaviour-preserving: the
archived member is by construction the value that was previously computed.
