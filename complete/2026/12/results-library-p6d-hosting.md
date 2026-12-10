Slice 6d of the results-library epic (phase 6, project results website). The results site now has a private home: https://pyauto-results-site.pages.dev, one section per Cortex project, behind one Cloudflare Access login, with files served from a private R2 bucket. The sdssj0946_subhalo_v2 pilot is live.

- pyauto_results_site#2 (merged 0ee9d82; no CI, waived by the human at /prm): the new private repo `PyAutoLabs/pyauto_results_site` (registered in `repos.yaml`). It has a static landing page (`public/`, listing `projects.json`) and Pages Functions, modelled on ECLIPSE. `/<project>/<path>` serves R2 key `<project>/site/<path>` through the `DATA` binding. They are read only, GET/HEAD only, never list the bucket, use the SAFE_SEGMENT guard, pass range and conditional requests through, and send `cache-control: private`. The README holds the one-time Cloudflare setup. `/projects.json` is dispatched from the catch-all, because Pages routes it to `[project]/[[path]]` first. No project may be called `assets`.
- pyauto_results_site#3 (merged 32dc8eb): the docs name the real address.
- Rulings (human, 2026-12-10): a new private bucket `pyauto-results` (prefix per project); a bucket-scoped Object Read & Write token as the rclone remote `r2results`; Pages + Access; a new private repo; the three p6c findings go into the pilot as agent drafts (project commit e8cfab7). The Pages project came out as `pyauto-results-site` and cannot be renamed, so that is the address.
- Pilot: a laptop publish wrote 36 results, 390 files and 114 MB, with `rclone check` showing 0 differences and the 3 findings as drafts. Project commit 07018ad adds `scripts/publish_site.sh`.
- RAL: compute nodes reach R2 (job 421605, euclid-ral-compute-10-2, list/put/get/delete all ok). RAL rclone and its config live in `/mnt/ral/jnightin/.rclone/` and are not on PATH. The open question in the p6 prompt is answered.
- Follow-ups for 6e: the Cortex card link, `al_build_results_library` step 7, and `hpc/sync publish`. Also, PyAutoFit `site.json` records the laptop `index_dir` path.

## Original prompt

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
