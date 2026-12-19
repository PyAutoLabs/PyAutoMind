`hpc/campaign/dr1.yaml` now declares a `zip_complete` success check on every stage: a completed task
counts as succeeded only if its fit directory holds exactly one zip, and that zip holds `.completed`
and `files/samples_summary.json`.

- `vis_lp`: `output/{sample}/{dataset}/initial_lens_model/vis_lp`
- `vis_pix`: `output/{sample}/{dataset}/initial_lens_model/vis_pix`
- `sed`: `output_sed/{sample}/{dataset}/sersic_lens_model/vis` (decision taken: the SED chain's VIS
  Sersic fit, the one SED folder every lens has; per-band folders are not covered)

The "Success checks ... left out for now" comment is replaced; `hpc/README.md` rewritten; two new tests
(every stage declares its check; a `collect` status run over a fixture tree flags no zip, two zips and
a zip missing the summary in `failed_success_check.txt`).

Witness: `python -m autofit.campaign validate hpc/campaign/dr1.yaml` valid against PyAutoFit main
c777c19 (#1881) on a fixture-relocated copy; tests 40 passed; targeted smoke import check PASS;
independent Opus review CLEAN after two prose fixes. Needs a PyAutoFit release carrying #1881 on RAL.
No RAL submit. CI green. Merged unchanged by the human's /prm, 2026-12-19.

Epic `hpc-campaign`: phase 5f done.

- issue: https://github.com/PyAutoLabs/euclid_strong_lens_modeling_pipeline/issues/153
- workspace-pr: https://github.com/PyAutoLabs/euclid_strong_lens_modeling_pipeline/pull/154

## Original prompt

# dr1.yaml: add zip_complete success checks per stage now that a pattern is accepted

Type: feature
Target: euclid
Repos:
- euclid_strong_lens_modeling_pipeline
Themes:
- euclid
- hpc
Difficulty: small
Autonomy: safe
Priority: medium
Status: formalised
Consequence: glance
Witness: `python -m autofit.campaign validate hpc/campaign/dr1.yaml` passes against a PyAutoFit whose `zip_complete` accepts a glob or directory, with a `success: {zip_complete: ..., members: [files/samples_summary.json]}` check on `vis_lp`, `vis_pix` and `sed`; a `status` run over a small fixture tree with one `<hash>.zip` per finished lens marks those tasks succeeded and flags a lens with no zip, two zips, or a zip missing `files/samples_summary.json`; the "Success checks ... left out for now" comment in `dr1.yaml` is replaced by the checks
Review-minutes: 3
Unattended: ready
Verified: 2026-12-18 aab34ded (euclid_strong_lens_modeling_pipeline)
Lane: any
Epic: hpc-campaign
Phase: 5f
Filed: 2026-11-20

Source: step 4 of `complete/2026/12/campaign-zip-complete-pattern.md` (hpc-campaign phase 5e; was `draft/feature/autofit/campaign_zip_complete_pattern.md`), split out on the human's request 2026-11-20 because it lands in a different repo from the PyAutoFit change. It is the revert path euclid_strong_lens_modeling_pipeline#133 names.

The DR1 campaign ships with no zip success checks. A fit's zip is named after its search identifier (`output/<sample>/<dataset>/initial_lens_model/vis_lp/<hash>.zip`), and `zip_complete` checked one fixed path, so turning the check on flagged every finished task. Until now the per-lens checks are the `STAGE_SETUP` seed guards and the fits' own status records.

1. Add `success: {zip_complete: <stage's fit directory>, members: [files/samples_summary.json]}` to each stage, in the form the PyAutoFit change documents (glob or directory). Use `output_sed/...` for `sed`.
2. Replace the "Success checks" comment block with a short note on what the checks catch. Keep the line about the seed guards being load-bearing after a purged dependency.
3. Update `hpc/README.md` where it describes per-lens success, if it does.
4. No RAL submit, for the same reason as the SED status_root task (`complete/2026/12/dr1-campaign-sed-status-root.md`): the shared RAL install is the human's call.

## Answers from the human
- Q22 (2026-11-26, ruling blocked-by, shift 2026-11-20-am): (a) wait for campaign_zip_complete_pattern; blocker promoted to the top of the autopilot queue.
- Q24 (2026-11-26, ruling claimed, shift 2026-11-23-am2): (a) resolved: sed-waveband-search-cap shipped 2026-11-24 and its euclid pipeline claim cleared.
- 2026-12-18 (/prm close-out): the blocker shipped — PyAutoFit#1881 merged, record `complete/2026/12/campaign-zip-complete-pattern.md`; `zip_complete` accepts a glob or a directory (e.g. `zip_complete: "output/{sample}/{tile}/initial_lens_model/vis_lp"` or a `.../*.zip` glob). Blocked-by removed. PyAutoFit#1881 is not yet in a PyAutoFit release.
