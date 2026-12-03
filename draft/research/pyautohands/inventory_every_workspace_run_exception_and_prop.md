# Inventory every workspace run exception and propose which can be retired

Type: research
Target: PyAutoHands
Repos:
- autocti_workspace
- autocti_workspace_test
- autofit_workspace
- autofit_workspace_test
- autogalaxy_workspace
- autogalaxy_workspace_test
- autolens_workspace
- autolens_workspace_test
- euclid_strong_lens_modeling_pipeline
- HowToFit
- HowToGalaxy
- HowToLens
- PyAutoHands
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: an inventory report in Science/scratch with counts per repo and type, and a ranked conversion list the human can file from.
Review-minutes: 9
Unattended: ready
Lane: local-dev

Inventory every workspace run exception and propose which can be retired. The human (2026-12-03): work towards no exceptions and simplify the rules of when workspace scripts run ("getting them out of the exception is the key point"). Exceptions to count, per workspace repo: `config/build/no_run.yaml` entries by tag (SLOW, NEEDS_FIX, OPTIONAL-DEP, BOOTSTRAP-TARGET, ...), per-path `overrides:` in `config/build/profile_smoke.yaml` and `profile_release.yaml` (e.g. autolens_workspace `interferometer/features/datacube/delaunay` sets PYAUTO_TEST_MODE 2 in release), in-script forced test modes (e.g. autolens_workspace_test `misc/aggregator/*`), and `smoke_tests.txt` demotions. For each: why it exists, whether an `__Env__` declaration (including the new `test_mode` token, PyAutoHands#347) or a script fix could replace it, and the cost. Output: a table and a ranked list of conversion tasks to file; no edits. Precedent: the scrape scripts went from 4 no_run entries + 1 smoke override to zero exceptions (records complete/2026/12/scrape-scripts-test-mode.md and env-test-mode-token.md). Context: Science/scratch/release_test_mode_assessment_2026-12-03/REPORT.md.

Witness: an inventory report in Science/scratch with counts per repo and type, and a ranked conversion list the human can file from.

<!-- formalised by the Intake (Conception) Agent on 2026-12-03 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/a95a1771-cea7-4512-a7dd-195676adf9b9/scratchpad/raw_inventory.md -->
