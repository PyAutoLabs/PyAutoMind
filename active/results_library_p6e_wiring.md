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
