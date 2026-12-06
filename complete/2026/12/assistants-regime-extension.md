# Assistants: regime-aware routing for multi_galaxy / group / cluster

Completed: 2026-12-06
Issue: https://github.com/PyAutoLabs/autolens_assistant/issues/204
PR: https://github.com/PyAutoLabs/autolens_assistant/pull/205 (merged a6b09aa, 2026-12-06, unattended close-out of shift 2026-12-06-pm)
Earlier leg: https://github.com/PyAutoLabs/autolens_assistant/pull/91 (2026-07-25, routing + skill_citation_map multi_galaxy row)
Consequence: notify

## What shipped

- autolens_assistant `wiki/literature/entities/` gained one flagship page per regime:
  `sdss-j1011-0143` (multi_galaxy; Shu et al. 2016, Bolton et al. 2006),
  `cassowary-19` (group; Ding et al. 2025, a PyAutoLens model) and `abell-2744`
  (cluster; Bergamini et al. 2023 A&A and ApJ, Furtak et al. 2023, Abell S1063
  counterpoint from Caminha et al. 2016, Lotz et al. 2017).
- Eight BibTeX entries, claim-support sections in `sources/specific-lenses.md` and
  `sources/cluster-lensing.md`, links from `index.md`, `concepts/cluster-lensing.md`
  and `wiki/core/concepts/group_and_cluster_lensing.md`, and a `log.md` row.
- Unsupported claims were left as TODOs: Abell 2744 "merging", Abell S1063
  "relaxed", and the SDSS designation and arc morphology of CSWA 19.
- The autogalaxy leg needed no change: autogalaxy_assistant main already routes by
  regime (`ag_multi_galaxy_and_cluster` skill, the "Route by regime first" section of
  `wiki/core/external/index.md`, and multi_galaxy and cluster rows in
  `skill_citation_map.md`). The close-out session checked this on main.

## Witness

Run by the independent close-out session on head fc5f715: `skill_citation_map.md:63`
carries the multi_galaxy row (routes to `multi_galaxy/start_here.py`); the three
flagships named in the parent plan's literature section each have an entity page with
the `wiki/literature/AGENTS.md` frontmatter; numeric claims checked against the arXiv
abstracts; `validate-citations` valid; literature and provenance tests 10 passed.
Heart dev-ship green; CI GREEN (3/3).

## Original prompt

# Assistants: regime-aware routing for multi_galaxy / group / cluster (follow-up)

Type: docs
Target: autolens_assistant
Repos:
- autolens_assistant
Themes:
- assistants
- cluster
Difficulty: medium
Autonomy: safe
Priority: low
Status: in progress — autolens_assistant leg shipped 2026-07-25 (autolens_assistant#91); autogalaxy leg UNBLOCKED and still undone (2026-09-14: `autogalaxy_assistant/` now exists, but carries no regime routing)
Consequence: notify
Witness: `wiki/core/external/skill_citation_map.md` carries a multi_galaxy row, so a two-deflector request routes to the multi_galaxy workflow instead of `group/start_here.py`; and each flagship system named in the parent plan's literature section has a `wiki/literature/` page following that schema. The autogalaxy-assistant leg stays out of scope until those packages exist.
Review-minutes: 0
Unattended: ready
Issued: 2026-12-06
Verified: 2026-12-06 b44b54f1 (autolens_assistant)
Lane: any
Parent: draft/docs/autolens/split_lensing_regimes.md
Filed: 2026-07-25 (backfilled from git)

Once the three-regime reorganization (parent plan) has landed in
autolens_workspace, autogalaxy_workspace and the RTD docs, extend the
assistants so a user describing their system is routed to the right regime
workflow.

## Scope

- @autolens_assistant: add/extend skills so "I have a lens with two lens
  galaxies / a group / a cluster" routes to the multi_galaxy, group or
  cluster workflow respectively; teach the regime decision rules (co-dominant
  deflectors vs host halo vs many-source point workflow; all groups/clusters
  are multi-galaxy systems but not vice versa); refresh `wiki/core/` regime
  pages via `al_update_wiki`; add the parent plan's flagship literature
  systems to `wiki/literature/` following its schema.
- Galaxy-side assistant: the autogalaxy assistant does not exist yet as a
  repo; when it is seeded (via the Clone/Mitosis machinery), its seed should
  inherit the multi_galaxy + cluster (light) workflows. Record the
  requirement here; do not create the repo as part of this task.

## Landed (2026-07-25, autolens_assistant#91)

All the stale surfaces below were updated: group_and_cluster_lensing.md
rewritten around the three-rung ladder (+ native dPIEMass, group_halo,
Bergamini+19 tie), mass_profiles.md row split, al_build_imaging_model
triage bands, skill_citation_map multi_galaxy row, external
index/workspace enumerations. Remaining for this prompt: regime-routing
skill work beyond the wiki surfaces (a dedicated multi_galaxy skill if
demand appears), wiki/literature entries for the flagship systems, and
the autogalaxy-assistant leg.

## Specific stale surfaces (post-merge Opus sweep, 2026-07-25) — now fixed

The autolens_assistant is systematically one rung behind the shipped split;
highest-value targets when this task starts:

- `wiki/core/concepts/group_and_cluster_lensing.md` — the canonical
  above-galaxy page presents a two-rung (group/cluster) set: title, the
  "galaxy to group to cluster" ladder sentence, and the Einstein-radius
  enumeration all need the multi_galaxy rung.
- `wiki/core/concepts/mass_profiles.md` model-picking table — the
  "Group / cluster lens | multi-galaxy Isothermal ± scaling relations" row
  uses "multi-galaxy" to MEAN group/cluster; now doubly wrong (the
  multi_galaxy rung is free per-deflector models with no scaling tier).
- `skills/al_build_imaging_model.md` triage question pins group at "(2-4)"
  galaxies — now the multi_galaxy band; merged group/README says 2-10.
- `wiki/core/external/skill_citation_map.md` — no multi_galaxy row, so a
  two-deflector request routes to group/start_here.py.
- `wiki/core/external/index.md` + `external/workspace.md` — stale top-level
  folder enumerations (mitigated: the regenerated llms-full.txt /
  workspace_index.json the assistant is told to read DO contain
  multi_galaxy).
- Nothing in the assistant references `group/features/group_halo/`.

## Ordering

Blocked on: multi_galaxy_package (COMPLETE 2026-09-17,
`complete/2026/09/multi-galaxy-j1011-real-data.md`), group_halo_explicit_choice,
cluster_regime_narrative, autogalaxy packages. The workspace/docs core
shipped 2026-07-25 (autolens_workspace#346 + companions), so the
autolens_assistant leg is now unblocked; the autogalaxy-side leg still
waits on the autogalaxy packages.

## Re-scoped 2026-11-05 — what is left (draft-queue sweep)

- **Done:** autolens leg: autolens_assistant#91.
- **Remaining:** The autogalaxy_assistant leg (no multi_galaxy in its wiki/).

_Evidence from the 2026-11-05 read-only sweep (Mind ledger + GitHub search); remaining items are the live scope of this prompt._
