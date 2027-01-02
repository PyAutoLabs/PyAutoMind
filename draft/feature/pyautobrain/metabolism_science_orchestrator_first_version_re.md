# Metabolism (science orchestrator), first version: read the cluster runs and report

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoCortex
- PyAutoMind
Themes:
- orchestration
- science
Difficulty: large
Autonomy: human-required
Priority: high
Status: formalised
Consequence: judge
Witness: for every run the Cortex lists as open or running, one report names its state on the cluster with the evidence, or says why it is unknown, and no ledger line was written by the tool
Review-minutes: 14
Unattended: never
Lane: ral

The human asked for this on 2027-01-01, after a review of the orchestrators. It is a first,
read-only slice of phase 6 (Science orchestrator) of
`draft/feature/pyautobrain/autonomous_orchestrators_epic.md`. Read that phase and phase 5 first.

## Why

On 2027-01-01 the Cortex listed 28 cluster runs as open or running (25 and 3), the oldest from
2026-11-25. The last recorded check-in was 2026-11-28. Some of these runs may have finished:
nobody can tell from the ledgers. Every other kind of work has an orchestrator that notices
when something ends. Science runs do not.

## The first version

It starts nothing and writes no ledger.

1. **Collect.** List the open and running runs, and read the state of each on the cluster:
   queued, running, finished, failed, stalled, or unknown with the reason.
2. **Flag.** Put first what needs a person: a failure, a run past its expected time, a run
   that finished and was never read, and an output that is missing or cut short.
3. **Draft.** For a finished run, propose a `note` with where the outputs are and which basic
   checks they pass. The human approves each one before it is written.

## Limits

- **The human writes every `result`.** A draft never says what a result means for the science.
- It submits, cancels, resubmits and deletes nothing. Sending work to the cluster stays with
  phase 5 (RAL packets) and the human's `/go`.
- Reading the cluster needs the laptop's login, so it runs there. A cloud session can only
  report from what was last pulled, and must say how old that is.
- Unknown is unknown. A run that cannot be read is never called finished.
- The Cortex and the Mind are public. A report there says no more about a project than its
  ledger already does, and holds no cluster path, login or unpublished result.

## To settle in the plan

- What `cortex pull` and `cortex checkin` already do. Extend them rather than add a second
  reader.
- What counts as stalled, per kind of run.
- Whether a report belongs in the morning status, on the Cortex board, or both.
- The registry already has `metabolism` as `planned`, with the executor `ral-packet`. This
  version needs a read-only one until it may submit.

Later, each with its own ruling: writing approved notes, resubmitting a failed run, and bounded
campaigns.

<!-- formalised by the Intake (Conception) Agent on 2027-01-02 from a chat of 2027-01-01, at the human's request -->
