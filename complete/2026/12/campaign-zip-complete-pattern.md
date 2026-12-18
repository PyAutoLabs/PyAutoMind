- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1881
Campaign `zip_complete` success check accepts a glob or a directory (hpc-campaign phase 5e).

A stage's `success: {zip_complete: ...}` opened one fixed path `<zip_complete>.zip`, but fits name their
zip by a hash, so turning the check on reported every finished task as failed. `zip_complete` can now
name a glob or a directory; the fixed-path form keeps working. Decision taken: resolution order, more
than one match fails, `from_campaign` resolves at build.

CI green. Merged by the human's /prm, 2026-12-18. Unblocks phase 5f
(`draft/feature/euclid/dr1_campaign_zip_success_checks.md`), which can use
`zip_complete: "output/{sample}/{tile}/initial_lens_model/vis_lp"` (directory form) or a `.../*.zip` glob.

- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1880
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1881

## Original prompt

# autofit.campaign: zip_complete success check accepts a glob pattern

Type: feature
Target: PyAutoFit
Repos:
- PyAutoFit
Difficulty: small
Autonomy: supervised
Priority: medium
Status: draft
Filed: 2026-11-16
Epic: hpc-campaign
Phase: 5e
Consequence: judge
Witness: a campaign test with real-style `<hash>.zip` outputs shows `zip_complete` given a glob (or a directory) marking the task successful when exactly one zip matches and its `members:` (e.g. `files/samples_summary.json`) are present, failing with the match count named for 0 or >1 matches and for a missing member, and the fixed-path `<zip_complete>.zip` form still passing; the existing campaign tests still pass (the pipeline `dr1.yaml` follow-up is out of this witness)
Lane: any
Verified: 2026-12-18 81c63178 (PyAutoFit)

Source: risks found in the review of PyAutoLabs/euclid_strong_lens_modeling_pipeline#133 (HPC campaign phase 5d, merged 2026-11-16); see Mind `complete/2026/11/hpc-campaign-p5d-pipeline-adoption.md`.

`success: {zip_complete: ...}` (`autofit/campaign/collector.py` ~105-108) opens one fixed path, `<zip_complete>.zip`. Real fit zips are named `<hash>.zip` (e.g. `output/<sample>/<tile>/initial_lens_model/vis_lp/<hash>.zip`), so turning the check on reports every finished task as failed. The Euclid DR1 campaign therefore ships with no zip success checks.

1. Let `zip_complete` take a glob (or a directory meaning "exactly one `*.zip` in it"); keep the fixed-path form working. Decide and document what happens with 0 or >1 matches (fail, naming the count).
2. `members:` checks apply to the matched zip.
3. Tests in the campaign test module; update the `spec.py` docstring example.
4. The pipeline follow-up (per-stage `success: {zip_complete: ..., members: [files/samples_summary.json]}` in `hpc/campaign/dr1.yaml`, the revert path #133 names) is its own prompt, `draft/feature/euclid/dr1_campaign_zip_success_checks.md` (phase 5f, filed 2026-11-20). Do not edit the pipeline in this task.

## Answers from the human
- Q13 (2026-11-18, ruling claimed, shift 2026-11-18-pm): (a) — the gate is clear: compound-prior-model-json shipped (PyAutoFit#1783 merged 2026-11-18T17:40Z by human /prm) and its active.md claim is released; PyAutoFit is free for this task.
