# Publish removes stale pages (autolens_assistant#211)

Follow-up to complete/2026/12/results-site-multilens.md. The upload had only ever copied, which left 518 orphaned pages in slacs_bells_subhalo_grid's bucket folder.

**Shipped**
- autolens_assistant#212 (merge b5b5c157f): a full `hpc/sync publish` runs `rclone sync {site} <remote>/<project>/site --max-delete max(100, half the build's files)`.
  - A named-root publish keeps `rclone copy`. `ResultsIndex.update` on a root subset drops the other roots' records, so that build is partial.
  - `RESULTS_SITE_PRUNE=0` opts out.
  - The skill, conf example and wiki page are updated; 68 tests pass.
- pyauto_results_site#4 (merge 13186d59d): the README names the one sync exception, a project's own `site/`.

**Witness, 2026-12-11, from RAL**
- A named-root publish copied, and a planted stale page stayed.
- Full publishes left each bucket folder equal to its build (sdssj0946 389 files, slacs 5,066), and the planted pages were removed.
- The other project and `projects.json` were untouched, apart from the publishing project's own date.
- Both projects now run the merged `hpc/sync` (sdssj0946 cb455fa, slacs be9c9d9).

**Open, small.** Finding figures that live only on the laptop (`results/figures/`) are not on RAL, so a cluster publish shows those findings without their figure. sdssj0946's "subhalo beats none" is one. The fix would be for `hpc/sync publish` to send the figures findings name, as it already sends the findings folder.
