# Stop library Colab URL bump PRs needing a manual merge every release

Type: feature
Target: PyAutoHands
Repos:
- PyAutoHands
Themes:
- release
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Issued: 2026-12-08
Issue: https://github.com/PyAutoLabs/PyAutoHands/issues/350
Witness: after two consecutive live releases, PyAutoFit, PyAutoGalaxy and PyAutoLens have no open "release <version>: Colab URL bump" PR and each library README's Colab link names the latest released workspace tag, with no human action between the releases

Request (human, health chat, 2026-12-08): "give me a prompt to stop these Colab PRs
constantly need manual updates".

## Situation

- Every live release, `release.yml` job `bump_library_colab_urls` opens one
  "release <version>: Colab URL bump" PR per library (PyAutoFit, PyAutoGalaxy,
  PyAutoLens) from `release/<version>` into `main`. Each edits the same lines:
  README.md, docs/index.md, docs/overview/python_api.md and paper/paper.md, changing
  the Colab `.../blob/<tag>/notebooks/...` links to the new workspace tag.
- Nobody merges them. On 2026-12-08 seven were open in each library (2026.11.26.1 to
  2026.12.3.1: PyAutoFit #1804-#1819, PyAutoGalaxy #764-#834, PyAutoLens #898-#908),
  11 days old, holding PyAutoHeart's `open_pr` finding yellow on all three libraries.
- Shift-reliability phase 4 (ruling R4, 2026-12-06; Hands e5bb2cf, 2d34365) added
  `autohands/supersede_colab_bump_prs.py`: a new bump PR closes older ones. That stops
  the pile-up, but the newest PR still waits for a human merge, so `main` READMEs lag
  and Heart's open-PR age keeps growing between releases. R4 said "never merges them".

## Goal

No human step per release, and library `main` docs link to the current workspace release.

## Options to decide (bring a recommendation; human picks)

1. **No PR at all: stable Colab target.** Point the library docs at a ref that never
   needs editing, for example a moving workspace branch or tag maintained by the release
   (such as `release` or `latest-release`), updated in the same job that tags the
   workspace. Removes the bump job and the PR entirely. Check Colab follows a branch or
   moving tag, and that `main` notebooks are not used (they can run ahead of the PyPI release).
2. **Direct commit.** The release job commits the bump straight to library `main` (as it
   already does for workspace "Release <version>: bump Colab URL tag refs" commits),
   if branch protection and the rehearsed-commit checks allow a docs-only bot commit.
3. **Auto-merge the bump PR** when its checks are green. This needs a new human ruling,
   since it overturns R4's "never merges".

Prefer 1, then 2. Whatever is chosen:
- Close the current backlog once (keep or merge only the 2026.12.3.1 PR per library) as a
  one-off human-approved step, not inside the automation.
- Keep `supersede_colab_bump_prs.py` and its tests only if a PR still exists in the design;
  otherwise retire it with the job.
- Keep the tenant firewall (organ code names no instance repo or account).
- Update `docs/internals.md` and `docs/nightly_release_design.md`.
- Confirm Heart's `open_pr` finding for the three libraries clears after the next release.
