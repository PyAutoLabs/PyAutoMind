# Results library 6d: host the private results site

Type: feature
Target: pyauto_results_site
Repos:
- pyauto_results_site
Themes:
- results
- hpc
Difficulty: medium
Autonomy: human-required
Priority: high
Status: active
Issue: https://github.com/PyAutoLabs/pyauto_results_site/issues/1
Filed: 2026-12-10
Epic: results-library
Phase: 6d
Consequence: judge
Witness: `pyauto-results-site.pages.dev` asks for the Access login, and once signed in it shows sdssj0946_subhalo_v2's results site uploaded by `python -m autofit.export publish --upload "rclone copy {site} r2results:pyauto-results/sdssj0946_subhalo_v2/site"`, with its three findings marked as agent drafts; a traversal or malformed path returns 404.

Slice 6d of `draft/feature/autofit/results_library_p6_project_results_website.md`.

## Rulings (human, 2026-12-10)

- A new private R2 bucket `pyauto-results`, one prefix per Cortex project (`<project>/site/...`, plus `projects.json` at the root).
- A new R2 API token with Object Read & Write on that bucket only (R2 has no write-only level), as the rclone remote `r2results` on the laptop and on RAL.
- The address is `pyauto-results-site.pages.dev`, behind a new Cloudflare Access application with an email allow-list. No custom domain for now.
- The code lives in a new private repo, `PyAutoLabs/pyauto_results_site`: Pages `public/` holds the landing page, and Functions serve each project from the bucket through the `DATA` binding. This follows ECLIPSE_lens_catalogue.
- The three p6c pilot findings went into sdssj0946_subhalo_v2 `wiki/project/findings/` as agent drafts (project commit e8cfab7).

## Work

1. In the repo: the Functions, the landing page, `_routes.json`, README (with the Cloudflare setup), AGENTS.md, and the generated hooks. Test locally with `wrangler pages dev` against a local R2 copy of the pilot site.
2. Human: create the bucket, the Pages project with the `DATA` binding, the Access application and the token, and set up the `r2results` remote.
3. Publish the pilot from the laptop, then from one short RAL `ral`-partition job. That job settles whether a compute node can reach R2, which the p6 prompt left open.

Out of scope: 6e (a site link on Cortex board cards, `al_build_results_library` step 7, `hpc/sync publish`).
