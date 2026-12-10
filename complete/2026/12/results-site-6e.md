Results-library slice 6e, the organism wiring for the private results site (https://pyauto-results-site.pages.dev). Issue PyAutoLabs/PyAutoFit#1843.

Shipped:
- PyAutoFit#1844 and #1845: no absolute path reaches the published site. Covers `site.json` `index_dir`, result output paths, finding figure paths, error messages and status records. A `scrubbed` marker rewrites older pages once. The docstring upload examples now use `rclone copy`.
- autolens_assistant#209: `hpc/sync publish` (on RAL by default, `--local` on the laptop).
  - sends the findings folder to the cluster first
  - uploads with rclone copy
  - adds or updates the project in `projects.json`
  - `al_build_results_library` gains step 7 "Publish"
- PyAutoBrain#849 and PyAutoCortex#113: optional `results_site:` field in Cortex `projects.yaml`, shown as a "results site →" link on the board card and in the issue block. The human ruled the public link fine.

Live witness (2026-12-10):
- The shared RAL install was pulled twice, with approval.
- `hpc/sync publish` for sdssj0946_subhalo_v2 ran from RAL: 36 results, 3 draft findings, `projects.json` listed.
- A bucket scan found 0 of 187 files holding `/mnt/`, `/home/` or `/tmp/`.
- Access returns 302 on every path.

Notes for later:
- sdssj0946's `hpc/sync` is an old template. The new one sits beside it as `hpc/sync.6e`, waiting for the human to replace it.
- The project's `sync.conf` needs `HPC_ENV` to export `PYAUTO_HPC_BASE`, and the RAL rclone paths.
- A campaign `kind: publish` stage does not update `projects.json`, so each project runs `hpc/sync publish` once.

- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1844
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1845

## Original prompt

# Results library 6e: wire the results site into the organism

Type: feature
Target: PyAutoFit
Repos:
- PyAutoFit
- autolens_assistant
- PyAutoCortex
Themes:
- results
- hpc
Difficulty: medium
Autonomy: human-required
Priority: high
Status: active
Issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1843
Filed: 2026-12-10
Epic: results-library
Phase: 6e
Consequence: judge
Witness: `hpc/sync publish` run from the laptop for sdssj0946_subhalo_v2 rebuilds the site on RAL, uploads it to `r2results:pyauto-results/sdssj0946_subhalo_v2/site`, and upserts its `projects.json` entry; the published `site.json` holds no absolute path; the Cortex board card for sdssj0946 links to its results site.

Slice 6e of `draft/feature/autofit/results_library_p6_project_results_website.md`. Plan approved 2026-12-10 (issue body).

## Rulings (human, 2026-12-10)

- A results-site link on the PUBLIC Cortex board is fine; the site stays behind Access.
- HPCPullPyAuto into the shared RAL install is OK once the PyAutoFit PR merges.
