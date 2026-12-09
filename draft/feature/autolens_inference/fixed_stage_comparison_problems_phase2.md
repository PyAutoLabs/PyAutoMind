# autolens_inference: fixed single-stage comparison problems per lens setup (Insight results table, phase 2)

Type: feature
Target: autolens_inference
Repos:
- @autolens_inference
- @PyAutoInsight
Themes:
- inference
- samplers
Difficulty: large
Autonomy: supervised
Priority: medium
Status: draft
Consequence: judge
Unattended: never
Lane: any
Filed: 2026-12-09

## Why

Split out of `insight-results-table` at close-out (phase 1 shipped in
`complete/2026/12/insight-results-table.md`, PyAutoLabs/PyAutoInsight#45,
issue PyAutoLabs/PyAutoInsight#44). Phase 1's Insight results table only shows lens
setups where at least two samplers ran the same model + dataset hash (today
`multi_galaxy_hard/mge/hst` and `point_source/simple`). The other 18 lens setups are
Nautilus-only, so the board lists them in a coverage disclosure: "awaiting fixed-stage
problems (phase 2)".

## Scope

1. In autolens_inference, define one fixed single-stage comparison problem per lens
   setup (fixed model + dataset, no SLaM chaining) so samplers are compared on the
   same likelihood, with a Nautilus baseline per problem.
2. Export a fit PNG per run, with its path on the record, so Insight's detail page
   shows it through the commit-pinned raw URL.
3. Run the non-Nautilus samplers on these problems as RAL arrays (CPU arrays on
   `--partition=ral` only; read Mind `policy/hpc_ral.md` first), then ingest so the
   setups enter the Insight table.
4. Record truth offsets (or a producer acceptance ruling) so rows are eligible for
   "best".
