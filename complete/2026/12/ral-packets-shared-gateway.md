Phase 5 of the autonomous-orchestrators epic shipped 2026-12-20, built as part of the Adaptation (experiment orchestrator) plan. Merged by human `/prm`: PyAutoLabs/autolens_inference#88, PyAutoLabs/autolens_profiling#562, PyAutoLabs/autofit_inference#22, PyAutoLabs/PyAutoBrain#874, PyAutoLabs/PyAutoMind#648 (issue PyAutoLabs/PyAutoBrain#873).

- **5a, producer `act submit`.** All three producer repos have `hpc/sync act submit <campaign.yaml> [--stage S] [--indices SPEC] [--dry-run]`.
  - It reads a small campaign YAML on the laptop (`hpc/campaign.yaml.example`), needs no PyAutoFit and no Python on RAL, and writes one `actions.log` line per act through the checked `logged_remote` writer. A dry run logs a line and submits nothing.
  - Refused before anything is logged:
    - CPU work on `gpu`, `ral,gpu` or `gpu,ral`;
    - a gres not of the form `gpu[:type]:N` with N ≥ 1;
    - a GPU stage without a `batch_gpu/` script;
    - dot names.
  - autofit_inference is CPU-only.
  - Decision A, approved by the human 2026-12-20: a bash `act`, not `autofit.campaign`.
- **5b, shared packet module** (`agents/physiology/_ral_packet.py`, `pyauto-brain ral-packet park|submit|finish|status`, ruling 4).
  - A packet is one stage of a campaign YAML: commit (the producer HEAD must match), partition, resources, an estimate above 0, and the pass/fail rule. It is sha256-digest-bound to the YAML and those fields.
  - The campaign worker parks it as `awaiting-compute-go` where 15d wrote "packet deferred to phase 5".
  - `/go <packet>` is human-only (ruling 1). The tick records it with the digest it released and starts one submit session. Dead submit sessions are relaunched three times, then the packet fails.
  - Submit recomputes the digest and checks HEAD, charges the allowance, then runs only `hpc/sync act submit`.
  - The allowance is one locked ledger per shift, snapshotted from the brief's `ral-allowance:`, with `gpu-hours` added (0 when absent). It refuses before submit, and refusals are digested.
- **5c, completion and reflex.**
  - `finish` needs every job COMPLETED in `ral_jobs.json`, or a recorded `--force`. It writes the result as the task's `Witness:` and moves `awaiting-ral-witness` to the ship step. Adaptation resumes through `process_adaptation.resume_packet`, with no results PR.
  - Decision B: the watcher's one filtered, read-only `sacct` read, at most every 15 minutes and only while a packet is submitted, or failed with job ids. It writes `ral_jobs.json`.
  - The `ral-breach` reflex is report-only and judges on ReqTRES.
- **Worker guard** (`bin/shift_worker_guard.py`). Human ruling 2026-12-20, finding 5 of the review: workers post under the human's login. Under `PYAUTO_SHIFT_WORKER=1` it refuses steering-command comments, and `hpc/sync act` or `ral-packet submit` outside the packet's own submit session.
- **AUTONOMY.md** "RAL packets, `/go` and the shared allowance — 2026-12-20", with one-line edits to the network surface, the never-raise list, the command set and the `act submit` row. The human approved the text as drafted, and again after the review fixes. Mind `policy/hpc_ral.md` points at it (PyAutoMind#648).
- **Review:** an independent Fable 5.2 review found 12 issues, and the human said "Fix all". All were fixed before merge.
- **Witness:**
  - Producers: `hpc/sync act submit hpc/campaign.yaml.example --dry-run` writes exactly one `actions.log` line in each repo (tests 104/68/68).
  - Brain: `tests/test_ral_packets.py::test_witness_a_packet_parks_goes_submits_finishes_and_resumes`, plus the cross-process ledger race, reflex, edited-packet and producer contract tests. Full suite 4138 passed. Plan replays are zero-diff.
  - No real RAL, ssh or sbatch ran.
- **Not tested at runtime:** a real submit session (`claude --bg`) and a real `sacct` read; a live packet waits for 15e and the human's first `/go`.
- **Guard registration:** after the merge, in the workspace `.claude/settings.json` (human: "Yes, after merge") and the Mind Codex hook list.
- **Next in the epic:** 15e (verdict proposal and first live campaign).

## Original prompt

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
