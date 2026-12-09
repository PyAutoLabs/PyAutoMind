- epic: results-library (phase 6b; map draft/feature/autofit/results_library_p6_project_results_website.md; run-time half hpc-campaign)
- summary: `python -m autofit.export publish ROOT... --index-dir --site [--library] [--hook] [--title] [--upload] [--timeout]`
  updates the index, rebuilds the 6a site and runs a user-supplied upload command (shlex, no shell, {site}/{index},
  timeout); writes `<site>.publish.json` + `.publish.jsonl` beside the site; outcome ok / upload_failed /
  upload_timeout / error, never raises. `campaign.yaml` `kind: publish` stages (publish block: index_dir, site, roots,
  library, hook, title, upload, timeout, setup): one single-task job per upstream chunk, always afterany + Slurm
  singleton; `setup` (e.g. `source activate.sh`) runs first. validate: no GPU/gres, after: modelling stages only, no
  fit waits on publish. Collector/digest/plan/pilot/resubmit exclude publish jobs; digest gains a publish line.
- found while planning: only stars_dm_slope_hst of five active projects uses campaign.yaml; the other four use
  hpc/batch_cpu via hpc/sync, hence the plain command (6e wires `hpc/sync publish`).
- review fixes in-session: `publish.setup` (bare `python` on a RAL node would not find autofit); record named after
  the site so two sites in one folder do not collide.
- tests: witness first; 18 publish tests; full suite 4474 passed; CI green.
- laptop check: sdssj0946 (36 fits) publish cold 51.9 s (index 22.9 / site 15.0 / rsync 9.0), warm 14.6 s; dry-run
  sbatch of a scratch stars_dm campaign in Science/scratch/results_site_p6b/. A PreToolUse hook blocked a raw
  `autofit.campaign submit --help`; the dry run went through the library's submit(dry_run=True) with no scheduler.
- not done: no RAL run; R2 upload from a compute node waits on 6d's bucket and token.
- built by a delegated Opus worker, reviewed and amended in-session.
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1838

## Original prompt

# Results library 6b — publish stage (index → site → upload after each modelling stage)

Type: feature
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- results
- hpc
Difficulty: medium
Autonomy: human-required
Priority: high
Status: formalised
Filed: 2026-12-09
Issued: 2026-12-09
Issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1837
Epic: results-library
Phase: 6b
Consequence: judge
Witness: a Fake-scheduler campaign with two modelling stages and a `kind: publish` stage submits one publish job per upstream chunk with `afterany` on that chunk and `singleton`; running the publish over a fixture output tree updates the index, writes the site and a publish record; a failing upload command is recorded as a failed publish while the collector's digest counts no modelling task as failed; `validate` rejects a publish stage on a GPU partition and a modelling stage that waits on a publish stage
Review-minutes: 14
Unattended: no
Lane: any

Slice 6b of phase 6. The phase map, with the design and the rulings not to reopen, is
`draft/feature/autofit/results_library_p6_project_results_website.md`. The run-time half
belongs to the hpc-campaign epic (epic boundary in the map). 6a (`python -m autofit.export
site`, PyAutoFit#1836) is merged. Do not start 6c–6e from this prompt.

## Scope (from the phase map)

> **6b — publish stage (PyAutoFit, `autofit.campaign`; epic hpc-campaign).** A stage
> kind in `campaign.yaml` that runs the export and an upload command `after:` each
> modelling stage, so no agent is asked after a run. The partition lint applies (CPU,
> never `gpu`). A failed publish never marks a modelling task failed.

## Found while planning (2026-12-09)

- Only `stars_dm_slope_hst` of the five active projects runs through `campaign.yaml`;
  `cowls_diana_v2`, `euclid_detailed`, `sdssj0946_subhalo_v2` and
  `slacs_bells_subhalo_grid` submit `hpc/batch_cpu` scripts through `hpc/sync`. The
  publish logic therefore also needs to be a plain command a batch script (or 6e's
  `hpc/sync publish`) can call.
- The open question "can a RAL compute node upload to R2?" needs a bucket and token,
  which are 6d's and the human's. The library takes the upload as an opaque command,
  so 6b does not depend on the answer; using it on RAL does.

## Original request (verbatim, 2026-12-09)

> contionue

(after slice 6a was merged and closed; read as "start the next slice, 6b", with the
same rules as 6a: plan and wait for approval, stop at an open PR.)
