# Phase 5: shared RAL packets, the `/go` command, a counted allowance and a RAL reflex

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoMind
- autolens_inference
- autolens_profiling
- autofit_inference
Difficulty: large
Autonomy: human-required
Priority: normal
Status: draft
Filed: 2026-12-20
Issued: 2026-12-20
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/873
Epic: autonomous-orchestrators
Phase: 5
Consequence: judge
Blocked-by: PyAutoLabs/PyAutoBrain#871 (phase 15d, done 2026-12-20, `complete/2026/12/adaptation-step-executor.md`)
Witness: `hpc/sync act submit <campaign.yaml> --dry-run` writes exactly one `actions.log` line in each of autolens_inference, autolens_profiling and autofit_inference; then, in `PYAUTO_ORCHESTRATOR_FAKE` mode, a packet parks, a `/go` comment releases it, the session's fake `act submit` is recorded in `actions.log` and decrements the allowance, a finished packet flips its dev task from `awaiting-ral-witness` to its ship step and resumes an Adaptation campaign, an over-allowance packet is refused before any submit and digested, an Adaptation and a Metabolism process drawing on one allowance from separate processes cannot together exceed it, and a CPU array on `gpu` makes the RAL reflex report; no real RAL job is submitted.
Review-minutes: 30
Unattended: never
Lane: any

## Why

Today every RAL run needs the human's explicit go in a session, and the brief's `ral-allowance:`
is shape-checked but never counted. The plan (`draft/research/pyautobrain/adaptation_orchestrator_plan_report.md`,
question 3) builds epic phase 5 as one shared packet module used by Adaptation and Metabolism
(ruling 4), with a go for each packet (ruling 1).

## Depends on

Start after `complete/2026/12/adaptation-process-live.md` (phase 15c, done 2026-12-20) and
`complete/2026/12/adaptation-step-executor.md` (phase 15d, PyAutoLabs/PyAutoBrain#871, recorded in
the `Blocked-by:` header) have shipped. It needs 15c's `adaptation:` brief
block and 15d's step executor, which resumes a campaign.

## What to build

### Step 1, prerequisite: `act submit` in the producer repos

`hpc/sync act submit` does not exist in the target projects yet. `autolens_inference`,
`autolens_profiling` and `autofit_inference` expose only `hpc/sync submit`; `act` exists only in
`euclid_strong_lens_modeling_pipeline/hpc/sync`. AUTONOMY.md "Scheduler actions" makes
`act submit <campaign.yaml> [--stage S] [--indices SPEC] [--dry-run]` the only way a campaign's
jobs start, and it takes a campaign YAML.

- Give each producer repo a campaign-compatible `hpc/sync act submit` that reads a campaign YAML,
  mirroring the euclid pipeline's.
- Every action appends one line to `campaign/<name>/actions.log`, in the euclid format
  (`utc`, `user`, `campaign`, `action`, `args`, `exit`). The log is checked first and nothing runs
  if it cannot be written. autolens_inference already logs `submit --campaign` this way; reuse
  that code. autolens_profiling and autofit_inference have no `actions.log` yet.
- `--dry-run` writes the log line and submits nothing. That is the step's integration witness,
  one line in each repo.
- One PR per producer repo, shipped before the packet module.

### Step 2: the shared packet module

- A packet format: commit, script, partition, resources, estimated cpu-hours or gpu-hours, and the
  pass/fail rule. One module in PyAutoBrain, used by every process that needs RAL.
- A step that needs RAL parks the packet as `awaiting-compute-go` and posts it on the shift issue.
- A `/go <packet>` steering command on the shift issue. After the go, the submit goes only through
  `hpc/sync act submit`, which appends to the campaign's `actions.log`. Pilot and full run are
  separate packets, each with its own go.
- Each submitted packet is counted against the brief's `ral-allowance:`. Add a `gpu-hours` field.
  Autonomic still may never raise the totals.
- The allowance is one ledger shared by every process (ruling 4). Count it under a lock, so
  Adaptation and Metabolism in separate processes cannot together exceed it. A packet that would
  exceed it is refused **before** any submit, and the refusal is digested.
- When a packet finishes, its result returns as the originating dev task's `Witness:` and
  un-parks it from `awaiting-ral-witness` to its ship step. For an Adaptation packet it also
  resumes the campaign through 15d's step executor.
- A RAL reflex that watches job state, partition misuse (CPU arrays on `gpu`, `ral,gpu` or
  `gpu,ral`) and cpu-hour burn. It is the detector behind the existing "RAL breach" push class.

### Who does what (AUTONOMY.md)

AUTONOMY.md keeps decisions out of the watcher's tick ("The tick rule") and limits the watcher's
network reach and comments to a named list. So:

- A worker session (Adaptation's campaign step worker, Metabolism's, or a conductor) prepares the
  packet and posts it on the shift issue.
- The watcher's tick reads `/go` in its existing one comments read per tick and records it. The
  tick and the RAL reflex are deterministic: they report and record, and decide nothing.
- The submit runs in a session after the human's `/go`, through `act submit` only.
- Any widening of the watcher's network surface, such as reading scheduler state (`squeue`,
  `sacct`) for the RAL reflex, goes into the AUTONOMY.md amendment below. The watcher does not
  reach RAL today; it never even runs the RAL probe.
- A dated `AUTONOMY.md` amendment for packets, `/go` and any widened surface (ruling 1), brought
  to the human for approval. Update Mind's `policy/hpc_ral.md` wording to point at it.

## Out of scope

- An unattended submit grant. It is revisited only on evidence, counted by the human.
- Local GPU runs (lane `gpu`), which need no packet.
- Reordering, holding or cancelling any job.

<!-- filed from the phase 15 plan (PyAutoBrain#866) -->
