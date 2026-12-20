Phase 15d of the autonomous-orchestrators epic shipped 2026-12-20: PyAutoLabs/PyAutoBrain#872 (issue PyAutoLabs/PyAutoBrain#871).

- **Campaign step executor.** An Adaptation pick spawns a campaign-step worker from `agents/conductors/batch/campaign_worker_template.md`, through the registry executor `campaign`.
  - Step id: `<organ>-<campaign>-<task>`. Producer repo: the task's `Target:`, else the campaign's `project:`, and it must be listed in `repos.yaml`. The tier is fixed at `judge`.
  - The worker runs one local pilot within `lanes:`, capped at 30 minutes. It commits on `adaptation/<slug>` in the producer repo, following that repo's `AGENTS.md` sequencing, and opens a results PR with the 15b wording.
  - It queues an `active.md` step row (`adaptation-step:`, `status: awaiting-merge`, `workspace-pr:`) and an `active/<slug>.md` prompt through the ledger.
  - A RAL step stops with "packet deferred to phase 5". The worker never merges, submits, writes a verdict, or edits the boards.
- **Parking and resume.** While the step row is open, the campaign is not a candidate.
  - The human's `/prm` resumes it: the close-out runs `pyauto-brain adaptation resume <step>`. That checks merge state (`gh pr view`, never checks), dispatches `pulse-refresh` or `insight-refresh`, and prints the `lifecycle.py close` line.
  - The human ruled on 2026-12-20 that the resume runs at `/prm`, not in the watcher. The watcher's network surface and AUTONOMY.md are unchanged.
  - `pyauto-brain adaptation status` lists the open step rows. The digest prints Adaptation's lines and each step PR's merge state.
- **Scope addition: Astra review Brain fixes.** Human ruling, 2026-12-20, in chat: "Brain to 15d, rest separate". Findings fixed: 1 and 2 (no-merge-tier processes merge nothing, on single-block briefs and through reallocation); 3 (campaigns only through an Adaptation block); 5 (board task paths contained in `tasks/`, fail closed); 6 (campaign identity through planning and accounting); 7 (ambiguous ids refused, `pulse:` and `insight:` qualify); the Brain half of 8 (mistyped cards are incomplete); 11 (merge state, never checks). Findings 4, the validator half of 8, and 9, 10 and 12–15 went to the separate fix session.
- **Witness:** `tests/test_adaptation_step_executor.py::test_witness_a_campaign_step_goes_card_to_results_pr_and_back` (fake shift: card → results PR → parked → test merge → resume dispatch → picked again; no RAL submit, no agent merge). Growth, Homeostasis and mixed plan replays are zero-diff. Brain suite: 4049 passed.
- **Not tested at runtime:** the template's runtime behaviour (pilot cap, sequencing, RAL deferral). Both real cards (`measurement-tools`, `multi-galaxy-hard-samplers`) need RAL or gpu packets, so a live step defers until phase 5.
- **Next in the epic:** phase 5 (RAL packets), then 15e (verdict proposal and the first live campaign).

## Original prompt

# Phase 15d: Adaptation's campaign step executor, from card to results PR and back

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
- autolens_inference
- autofit_inference
- autolens_profiling
Difficulty: large
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-20
Issued: 2026-12-20
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/871
Epic: autonomous-orchestrators
Phase: 15
Consequence: judge
Witness: in a shift (or `PYAUTO_ORCHESTRATOR_FAKE` replay), one local-only campaign step goes from its card through a local pilot to a worker-written results PR in the producer repo; after a test merge of that PR, the step executor detects the merge, fires the exporter refresh (`pulse-refresh` or `insight-refresh`) and moves the campaign to its next step; no RAL job is submitted and nothing is merged by an agent.
Review-minutes: 30
Unattended: never
Lane: any

## Why

Phase 15c makes Adaptation (experiment orchestrator) pick eligible campaigns, but nothing yet
runs a step. The plan (`draft/research/pyautobrain/adaptation_orchestrator_plan_report.md`,
questions 1 and 4) has a step end in a results PR that the human merges at `/prm` (ruling 3).
This prompt owns that step end to end, so phase 5 (RAL packets) and phase 15e (verdicts) build on
a step that already works locally.

## Depends on

Start after `complete/2026/12/results-pr-merge-human-read.md` (15b, done 2026-12-20)
(phase 15b) and `complete/2026/12/adaptation-process-live.md` (phase 15c, done 2026-12-20) have
shipped; add `Blocked-by: <issue>` for each when that prompt is issued.

## What to build

- **The campaign step worker** (executor `campaign` in `agents/physiology/_physiology.py`): the
  worker session the shift starts for an Adaptation pick. It reads the card, runs one step and
  stops at a parked state. It never merges, submits compute or writes a verdict.
- **Local pilot.** The step runs the card's pilot on the laptop within the brief's `lanes:`
  (local GPU included), never a multi-hour run. A step that needs RAL stops here and leaves the
  packet to phase 5.
- **Worker results PR.** The worker commits results on a branch in the producer repo and opens a
  PR. The human's `/prm` merge counts as reading them (ruling 3, wording from 15b). Keep each
  producer's own sequencing:
  - autofit_inference: commit the change under `results/` (or to the exporter) first, then
    regenerate `dashboard/summary.json` and `dashboard/records/` and commit them separately,
    because the summary stamps the latest commit touching its producer paths (its `AGENTS.md`).
  - autolens_inference: results are committed from the local checkout, never by a job on RAL.
  - autolens_profiling: `hpc/sync pull` lands under `LOCAL_PULL_ROOT`, not in the checkout;
    the worker brings the result rows into `results/` from there.
- **Detecting the human's merge.** The campaign stays parked until the results PR is merged.
  Detection uses the watcher's existing read-only `gh pr checks` reach for PRs its own leases
  name. Anything wider needs a dated AUTONOMY.md amendment that the human approves in this phase.
- **Exporter refresh.** After the merge, the producer's exporter summary is refreshed and the
  `pulse-refresh` or `insight-refresh` dispatch (or the nightly refresh) ingests it.
- **Resuming the campaign.** The merge moves the campaign to its next step (`ready` again, or on
  to a verdict proposal once phase 15e exists). Adaptation never resumes a campaign by itself.
- Tests for each part, and the end-to-end witness above.

## Out of scope

- RAL packets and submits (phase 5).
- Drafting verdicts (phase 15e).
- Any merge by an agent, or any change to the producers' exporters beyond what the step needs.

<!-- filed from the phase 15 plan (PyAutoBrain#866) -->
