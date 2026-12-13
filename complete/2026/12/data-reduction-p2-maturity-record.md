Data-reduction epic phase 2: the maturity record.

PyAutoReduce now ships `autoreduce/maturity.yaml`, one row per instrument x filter x
product with a stars bar and a lensing bar (status, ruled, date, evidence, note), read by
`autoreduce.maturity(...)` and validated by `test_autoreduce/test_maturity.py`.
`docs/maturity/` holds the rules and decision pages for the three researched rows.
`roadmap.md` lost its per-instrument "in progress" labels. autoreduce_workspace generates
its README Status column, folder banners and `llms.txt` status lines from the record with
`tools/maturity_surfaces.py`; Smoke Tests CI runs `--check`.

Rulings (the human, 2026-12-13, "Rule all as seeded"): ACS F814W mosaic in_research /
in_research; ACS F814W exposures unresearched; WFC3/IR F160W mosaic failed / failed;
WFC3/IR F160W exposures in_research / in_research; UVIS, NIRCam, NIRC2, ALMA, surveys
unresearched. F160W evidence cites PyAutoReduce#97 (issuecomment-7527414879) until Cortex
has a reduce_hst_f160w ledger (follow-up
`draft/maintenance/pyautocortex/register_reduce_hst_f160w_in_cortex.md`).

Heart dev gate was stale only because Heart does not poll the reduce repos (phase 9b);
shipped with the human's OK. CI green on both PRs (unittest-nojax leg skipped on #107).

- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/106
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/107
- workspace-pr: https://github.com/PyAutoLabs/autoreduce_workspace/pull/14

## Original prompt

# Data reduction phase 2: the maturity record in PyAutoReduce and its generated workspace surfaces

Type: feature
Target: PyAutoReduce
Repos:
- PyAutoReduce
- autoreduce_workspace
Themes:
- reduce
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: `autoreduce/maturity.yaml` validates against its schema test; the autoreduce_workspace status surfaces (README status column, folder README banners, llms.txt) are regenerated from it and the generator's `--check` passes; an unresearched instrument's folder README says so in one sentence and still links its scripts.
Review-minutes: 10
Unattended: ready
Lane: any
Epic: data-reduction
Phase: 2
Filed: 2026-12-12
Issued: 2026-12-13
Issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/106

Phase 2 of the `data-reduction` epic (ledger:
`draft/feature/autoreduce/data_reduction_epic.md`). Library first:
PyAutoReduce, then autoreduce_workspace.

## Why

The human, 2026-12-12: do not delete ALMA / Keck / JWST support, but have "a
notion of what has undergone thorough research". Maturity has two bars: (1)
"really good residuals on stars or other objects"; (2) "using it successfully
in PyAutoLens (e.g. it passing lensing metrics)". Do not touch Euclid yet.

Today there is no formal maturity field anywhere: `docs/design/roadmap.md`
marks WFC3, JWST, Keck, ALMA and surveys all "in progress", and
autoreduce_workspace has no maturity labels in `README.md`, `AGENTS.md` or
`llms.txt`. Natural homes: the README "Find Your Examples" table
(`README.md:19-27`), `llms.txt:24-31`, each folder README.

The epic's rules:

- R3: one maturity record, shipped inside the PyAutoReduce package. Row key:
  instrument x filter x product, product in {mosaic, exposures}. Each row
  carries bar 1 and bar 2, each with a status (unresearched | in_research |
  passed | failed), a date and an evidence link. "failed" is a finding (F160W
  mosaic fails bar 1) and is surfaced, not hidden. Every other surface reads
  this record and is generated from it; none is edited by hand.
- R4: a bar's verdict is the human's, recorded with its evidence (the Pulse
  `decisions.yaml` pattern, which generates
  `PyAutoArray/autoarray/config/setup_rules.yaml`). Metrics are fixed and
  measured by library code; thresholds are not automatic at this stage.
- R7: nothing is deleted; unresearched instruments keep their code and
  scripts and gain a status.

## Scope

- `autoreduce/maturity.yaml` (package data) per R3, a tiny reader
  (`autoreduce.maturity(...)`), a schema test, and one decision page per
  ruled row under `docs/maturity/` holding the evidence (numbers, figures,
  links to the Cortex project and, for bar 2, to the downstream script).
- A generator that writes the workspace's status surfaces from the record:
  the README "Find Your Examples" status column, each
  `scripts/<instrument>/README.md` banner, and `llms.txt`. A `--check` mode
  for CI.
- Seed the record with the proposed starting values below, marked proposed
  until the human rules each row.
- Retire `roadmap.md`'s per-instrument "in progress" headers in favour of the
  record (keep the roadmap's open items).

Proposed starting values (under D1-strict; proposed, not ruled):

| Instrument x filter x product | Bar 1 (stars) | Bar 2 (lensing) |
|---|---|---|
| ACS F814W mosaic | in_research (library has no library-PSF route; 1430 misfit open) | in_research (0946 subhalo recovered; PSF default and core excess open) |
| ACS F814W exposures | unresearched | unresearched |
| WFC3/IR F160W mosaic | failed | failed ("not for publication" by the project's own words) |
| WFC3/IR F160W exposures | in_research (passes with project scripts: 0.8% core RMS; not yet with library code) | in_research |
| WFC3/UVIS, NIRCam, NIRC2, ALMA, surveys | unresearched | unresearched |
| Euclid | out of scope, no row yet | out of scope |

## Out of scope

- Measuring bar 1 (phase 4) or bar 2 (downstream, phase 7).
- Assistant skill gating (phase 8), beyond the reader it will use.
- Any Euclid row.
- Deciding thresholds automatically.

## Dependencies

The schema, reader, generator and `--check` depend on nothing and can start
now; phases 0, 1, 1b, 3 and 4 are independent of it. The starting values need
ruling D1 (RULED 2026-12-12, strict; recorded in the epic ledger): a bar counts as
passed only when code on PyAutoReduce main reproduces the result through the
autoreduce_workspace script. The seed values are proposed under that rule
and the human rules them row by row in this phase. Phases 7 and 8 need
this phase.

## Evidence

- Epic ledger, "Proposed starting values" and "Open decisions".
- Science projects `Science/complete/reduce_hst_f814w` and
  `Science/development/reduce_hst_f160w` for the numbers behind each row.
- PyAutoPulse `decisions.yaml` as the decision-record precedent.
