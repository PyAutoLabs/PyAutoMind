- issue: https://github.com/PyAutoLabs/euclid_strong_lens_modeling_pipeline/issues/145
- completed: 2026-12-02
- workspace-pr: https://github.com/PyAutoLabs/euclid_strong_lens_modeling_pipeline/pull/146
- workspace-pr: https://github.com/PyAutoLabs/autocti_workspace/pull/51
- workspace-pr: https://github.com/PyAutoLabs/autocti_workspace_test/pull/29
- summary: Restored the `output/` ignore rule in euclid_strong_lens_modeling_pipeline (commit 27aa372, 2026-10-29, had swapped it for `output_old/`) and added `test-results/` (the run_smoke.py report dir) to autocti_workspace and autocti_workspace_test, matching the other workspaces. These untracked dirs were showing as dirty canonical checkouts in Heart's worktree-drift check. The stray files themselves were moved to Science/scratch/health_cleanup_2026-12-02/. `.gitignore` only.
- witness: `git check-ignore -v` names the new rules; `git ls-files output test-results` empty in each repo; diffs touch only `.gitignore`. Heart dev gate GREEN; CI green (smoke legs skipped by path filter).

## Original prompt

# Restore missing gitignore rules: test-results/ in the autocti workspaces, output/ in the Euclid pipeline

Type: bug
Target: euclid_strong_lens_modeling_pipeline
Repos:
- euclid_strong_lens_modeling_pipeline
- autocti_workspace
- autocti_workspace_test
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Filed: 2026-12-02
Issued: 2026-12-02
Issue: https://github.com/PyAutoLabs/euclid_strong_lens_modeling_pipeline/issues/145
Consequence: judge
Review-minutes: 5
Unattended: no
Lane: any
Witness: `git check-ignore` reports `output/` (Euclid pipeline) and `test-results/` (both autocti workspaces) as ignored; `git ls-files output test-results` is empty in each repo, so nothing tracked becomes ignored; each repo's diff is only `.gitignore`.

## Original request (human, 2026-12-02)

> Do this task here: "Restore missing gitignore rules in 3 repos"

Task text (from the 2026-12-02 /health review):

1. `cti/autocti_workspace` and `cti/autocti_workspace_test`: add `test-results/` to `.gitignore`.
   Every other workspace (autolens_workspace, autolens_workspace_test, autogalaxy_workspace,
   euclid_strong_lens_modeling_pipeline) already ignores it. It is the smoke/CI report dir
   written by `.github/scripts/run_smoke.py` and was showing as an uncommitted dir in Heart's
   worktree-drift check.
2. `lens/euclid_strong_lens_modeling_pipeline`: restore the `output/` ignore rule. Commit 27aa372
   (2026-10-29, "Checkpoint: in-progress work before the dataset-root refactor") replaced
   `output/` with `output_old/`, so the main PyAutoLens output tree is no longer ignored, even
   though the comment above the rule still says "the main tree". `git ls-files output` is empty.

The stray files were already moved to
C:\Users\Jammy\Workspace\Science\scratch\health_cleanup_2026-12-02\.
