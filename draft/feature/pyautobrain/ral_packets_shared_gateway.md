# Phase 5: shared RAL packets, the `/go` command, a counted allowance and a RAL reflex

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoMind
Difficulty: large
Autonomy: human-required
Priority: normal
Status: draft
Filed: 2026-12-20
Epic: autonomous-orchestrators
Phase: 5
Consequence: judge
Witness: in `PYAUTO_ORCHESTRATOR_FAKE` mode, a packet parks, a `/go` comment releases it, a fake submit is recorded in `actions.log` and decrements the allowance, and a CPU array on `gpu` makes the RAL reflex fire; no real RAL job is submitted.
Review-minutes: 30
Unattended: never
Lane: any
Blocked-by: draft/feature/pyautobrain/adaptation_process_module_live.md

## Why

Today every RAL run needs the human's explicit go in a session, and the brief's `ral-allowance:`
is shape-checked but never counted. The plan (`draft/research/pyautobrain/adaptation_orchestrator_plan_report.md`,
question 3) builds epic phase 5 as one shared packet module used by Adaptation and Metabolism
(ruling 4), with a go for each packet (ruling 1). It needs the `adaptation:` brief block from
phase 15c.

## What to build

- A packet format: commit, script, partition, resources, estimated cpu-hours or gpu-hours, and the
  pass/fail rule. One module in PyAutoBrain, used by every process that needs RAL.
- A step that needs RAL parks the packet as `awaiting-compute-go` and posts it on the shift issue.
- A `/go <packet>` steering command on the shift issue. After the go, the submit goes only through
  `hpc/sync act submit`, which appends to the campaign's `actions.log`. Pilot and full run are
  separate packets, each with its own go.
- Each submitted packet is counted against the brief's `ral-allowance:`. Add a `gpu-hours` field.
  Autonomic still may never raise the totals.
- A RAL reflex that watches job state, partition misuse (CPU arrays on `gpu`, `ral,gpu` or
  `gpu,ral`) and cpu-hour burn. It is the detector behind the existing "RAL breach" push class.
- A dated `AUTONOMY.md` section for packets and `/go` (ruling 1), brought to the human. Update
  Mind's `policy/hpc_ral.md` wording to point at it.

## Out of scope

- An unattended submit grant. It is revisited only on evidence, counted by the human.
- Local GPU runs (lane `gpu`), which need no packet.
- Reordering, holding or cancelling any job.

<!-- filed from the phase 15 plan (PyAutoBrain#866) -->
