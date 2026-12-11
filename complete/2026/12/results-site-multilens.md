# Results site for multi-lens projects (PyAutoFit#1850)

Found by publishing slacs_bells_subhalo_grid to the private results site on 2026-12-11. That was the first multi-lens project, and the first with grid searches.

**Shipped**
- PyAutoFit#1851 (merge 0cd42f74d):
  - Absolute paths inside free text are scrubbed on the site, for example a superseded result's reason. One choke point (`_for_site`), with the `scrubbed` marker raised to 2.
  - Grid-search cells group under their grid stage: `stage_of` takes the first segment of the name, and `variant_of` carries the cell.
  - 314 tests pass.
- autolens_assistant#210 (merge 7473711d8):
  - `hpc/sync publish` passes `RESULTS_SITE_HOOK` as `--hook`.
  - The skill and the conf example document it.
  - The example hook lives at the project root, because a project `scripts/` folder is shadowed by PyAutoFit's `scripts` package.

**Project slacs_bells_subhalo_grid**
- `hpc/sync` updated to the current template (33a7d73, d1771b0).
- `results_site_hook.py` names each object `<sample>/<lens>` (7d15804). This pipeline sets `unique_tag="slam"`.
- `sync.conf` has the RAL settings and `RESULTS_SITE_HOOK`.

**Witness, 2026-12-11.** The shared RAL install was pulled, then the project republished from RAL:
- 535 results, 57 objects (one per lens), 6 stages, with all 250 grid results under `subhalo[1]_[grid]`
- 0 absolute paths in the build
- 518 orphaned files from the first publish deleted from that project's bucket prefix; the bucket now equals the build (5,061 files)

**Follow-up.** `publish` uploads with `rclone copy`, so pages that a rebuild no longer produces stay in the bucket. That includes leaks that were since fixed. Scoping a `sync` to `<project>/site` would remove them. That is a deliberate exception to "copy, never sync", which is about bucket roots.

- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1851
