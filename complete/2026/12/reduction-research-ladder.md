# Data reduction phase 3: the research ladder

Shipped 2026-12-21 under a human `/prm`: PyAutoCortex#117, then PyAutoBrain#893. Issue: PyAutoBrain#891.

## What shipped
- **Cortex:** a `writeup` field on a project (schema decision 68), the handoff-file reader, `cortex.py handoff <project>`, `birth --writeup`, and `retire` warnings.
- **Brain:** `cortex drift` warns about a missing handoff file, an unrouted finding or a missing STAR/LENS tag; it never blocks. The `reduction_pipeline` skill and its handoff template. `cortex birth --writeup`.
- **Science projects:** both HST handoff files gained "Routed to" and evidence-tag columns; the findings keep their wording. The STAR/LENS tags on the F160W findings were assigned by the agent and still want a human look.

## Evidence
- Cortex suite 146 passed. Brain CI 3.12 and 3.13 green at 46e9b2b.
- Dry run: 23 findings in `reduce_hst_f160w`, 13 in `reduce_hst_f814w`, all routed and tagged.

## Traps
- The Brain PR first failed CI on the tenant firewall: `autoreduce_workspace` was hard-coded in `_cortex.py` and its test. The name now comes from the Cortex (`HANDOFF_WRITEUP`). Run that `repos_sync.py --only` leg before pushing Brain code; the local test suite does not cover it.
- The Cortex PR failed `refresh` on a dashboard already stale from an earlier Brain renderer change; it was re-rendered on the branch.

## Original prompt

# Data reduction phase 3: the research ladder (science project, handoff, promote, write-up, gate)

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoCortex
- PyAutoMind
Themes:
- reduce
- mind-workflow
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a dry run of the ladder on `reduce_hst_f160w` lists its handoff rows with their destinations and flags none as unrouted once phase 0 is done; `cortex` warns on a fixture project with no handoff file.
Review-minutes: 20
Unattended: ready
Lane: any
Epic: data-reduction
Phase: 3
Filed: 2026-12-12
Issued: 2026-12-21

Phase 3 of the `data-reduction` epic (ledger:
`draft/feature/autoreduce/data_reduction_epic.md`). Brain first, then Cortex,
then Mind.

## Why

The human, 2026-12-12: build "science research -> autoreduce_workspace write
up when polished" into the development workflow, because "we are going to do
a hell of a lot of work like this over the next few months, and we need to
formalise the process so that knowledge is retained."

Today no Cortex or Brain step prompts a write-up. Of the two finished
reduction projects, only B (`Science/development/reduce_hst_f160w`) has a
handoff file (`wiki/project/handoff_pyautoreduce.md`); A
(`Science/complete/reduce_hst_f814w`) kept its lessons in a wrap-up journal,
and several findings from both were never filed. The closest precedents:
Brain `skills/sampler_pipeline/reference.md` (ingest, prototype, profile,
promote, with one human gate); PyAutoPulse `decisions.yaml` (human-only
decisions with linked pages); the samplers faculty's explicit promotion
criteria; Heart's STALE status for expired evidence. The epic's rule R1 says
star and blank-sky evidence lives in PyAutoReduce and autoreduce_workspace,
and anything needing a lens or galaxy fit lives downstream.

## Scope

- A Brain skill modelled on `skills/sampler_pipeline`, with these rungs:
  1. Research in a Cortex project (exploratory; may use PyAutoLens).
  2. Handoff: a required `wiki/project/handoff_pyautoreduce.md` from a
     template taken from B's file (kinds: bug, feature, library, guidance;
     each item tagged STAR or LENS evidence, with evidence path and status).
  3. Promote: each item becomes a Mind prompt via intake, and prototype
     scripts become library features.
  4. Write-up: the instrument's `start_here.py` in autoreduce_workspace from
     library code, plus the concise downstream script for LENS findings.
  5. Gate: the human rules the maturity rows, the record changes, and the
     generated surfaces and assistant skills follow.
- Cortex: a `writeup:` field in `projects.yaml` (target workspace);
  `cortex retire` and the drift check warn when a project with
  `writeup: autoreduce_workspace` has no handoff file or has handoff rows
  with no prompt, issue or epic phase against them. Reduction projects set
  `assistant: autoreduce_assistant` once phase 8 lands.
- The science-project birth template gains the handoff file and the STAR /
  LENS tagging rule.
- A naming rule for reduction projects (`reduce_<instrument>_<filter>`),
  already followed twice.

## Out of scope

- Filing the existing projects' findings (phase 0).
- The maturity record itself (phase 2) and the write-ups (phase 7).
- Switching the Cortex `assistant:` field (waits for phase 8).

## Dependencies

None inside the epic; independent of phases 0, 1, 1b, 2 and 4. The witness's
"no unrouted rows" reads cleanly only once phase 0 has filed or mapped B's
rows. Rulings D1-D3 do not affect it; rung 5 uses whatever D1 rules.

## Evidence

- `Science/development/reduce_hst_f160w/wiki/project/handoff_pyautoreduce.md`
  (template source).
- Brain `skills/sampler_pipeline/reference.md`.
- PyAutoPulse `decisions.yaml`.
- Cortex `projects.yaml:576-599` (the two reduction projects).
