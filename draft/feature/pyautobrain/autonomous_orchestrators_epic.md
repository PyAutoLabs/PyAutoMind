# Autonomous orchestrators epic: a Dev and a Science orchestrator, a human review cadence

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoMind
- PyAutoCortex
- PyAutoHeart
Themes:
- autonomy
- orchestration
Difficulty: large
Autonomy: human-required
Priority: high
Status: campaign map — phases route through /start_dev one at a time; this file is never issued itself
Epic: autonomous-orchestrators
Filed: 2026-11-03
Consequence: judge
Review-minutes: 25
Unattended: never
Lane: local-dev

## Why

With Opus 5.5 a token allocation does far more work. The `/batch` door (review-minute
budgets, `review-at:`, Consequence tiers, `Witness:`) was built for exactly this, but only one
batch record exists (`batches/2026-08-31-pm.md`). Instead the human drives 4–5 chats at once
and mostly approves steps Claude already knows how to take, hits `/prm`, or watches long
test runs. **The constraint is now the human's attention, not tokens.** The target metric is
**verified useful work per minute of human review**. Token spend is a ceiling, not a target.

Target experience: two human-facing conversations, a **Dev orchestrator** (the
PyAutoScientist ecosystem through Mind + Brain) and a **Science orchestrator** (Cortex +
Insight). Each spawns full worker sessions the human can open, read and redirect. The human
checks in every 2–3 hours, reads one digest, gives a few judgements and revises priorities.

## Why the batch door went unused (read the 2026-08-31-pm record), and what this design does about it

| What happened on 2026-08-31 | Design answer |
|---|---|
| The cloud wave was spawned bare (no repos, no skills) and all nine members died; ~13 min lost | Workers are spawned from a **session template** the orchestrator owns (phase 3), tested by a dry spawn whose first turn proves `pyauto-brain` and `gh` answer |
| Five members self-armed check-ins and drained usage overnight | Unchanged: sessions end at their deliverable; the only clock is a non-LLM watcher (phase 1 policy, phase 3 code) plus a usage-rate guard |
| The review was never submitted from the packet page; everything merged through `/prm` in chat and all nine rows read `decision: UNREVIEWED`; `review-minutes-actual` was never given | The **digest is text in the ledger and on a shift issue**, read where the human already reads; `/prm` close-outs are the review of record; the orchestrator asks for review-minutes-actual **once**, at the next brief, and refuses to open a new shift without the last one's number |
| Composition was human-pasted and the planner's proposal unused ("I'm very in the loop") | The brief is the human's composition act: named tasks first, then a backlog-dip policy the planner fills under; the planner never composes alone |
| Long-running laptop members were "carried" and blurred the collected-once model | Runs are not members: RAL work is a **packet** with its own lifecycle (phase 5) and science runs live on the Cortex board (phase 6); a dev member is only ever a PR or a draft |
| Dispatch needed a `review-at:`, a YELLOW ack with `expected-effects:` per member, and an HTML packet before anything started | The brief carries `review-at:` and the Heart ack in ten lines; the packet HTML becomes optional (`integration:`-style opt-in) |
| `Unattended: never` / `human-required` prompts (27 + 25 in today's backlog) and unwitnessed `judge` prompts (124 of 294 lack a `Witness:`) are rejected or priced at full cost | Goal decomposition files **drafts with proposed witnesses** for the human to approve in bulk; the verification campaigns (phase 7) convert whole classes of work to `notify`/`glance` |

## Human decisions (2026-11-03)

These are rulings. Later phases sharpen the wording; they do not reopen the decision.

- **Merging `glance` between check-ins is allowed**, extending "Merge authority follows
  Consequence" (AUTONOMY.md, 2026-10-02) from the shipping session's in-turn wait to a
  merge the watcher-started close-out performs after CI lands. Guards, all mandatory:
  - the `Witness:` is run by an **independent session** (not the author; a different model
    where one is available, as leg 5 already requires for the adversary);
  - merging **pauses on Heart RED, or on a YELLOW reason not matched by the brief's
    `expected-effects:`** (the existing leg-4 batch rule, applied per shift);
  - a **per-shift merge cap**, written in the brief;
  - the `glance` **Shadow window keeps appending rows**; a `reverted` row demotes the tier
    exactly as the 2026-10-02 section says;
  - **never `judge`-tier work, never a `decision-taken` PR, never a release.**
- **Push notifications only when absolutely necessary.** The test: *does waiting until
  `review-at` cause harm or waste the shift?* Qualifying classes: data loss or destructive
  risk; a breach of the RAL rules or runaway usage; the whole shift blocked on one human
  decision; a credential or security problem. Everything else goes in the digest.
  Budget ≈ 1 push per shift; a second push in a shift is itself a digest finding.
- **Lanes are routed by what a task needs, not its work type.** Ruled as a `Needs:` field;
  **implemented as values of the existing `Lane:` header** (see "Lane, not Needs" below —
  the planner, sizing faculty, intake and census already parse `Lane:`). Cloud sessions
  have no RAL, no laptop GPU and no `/mnt/c` (`policy/remote_sessions.md`). Dev tasks often
  need RAL test runs, so the **Science orchestrator is the single RAL gateway**: a dev
  worker hands it a **RAL test packet** (what to run, at which commit, the pass/fail rule)
  and parks as `awaiting-ral-witness` without holding a session open.
- **The human writes a shift brief.** It holds: primary goals in order; named tasks, done
  first; the backlog-dip policy (`none` / `fill-idle` / scoped to named epics, tags or
  tiers, plus exclusions); the review-minutes budget, `review-at:`, the allowed lanes and
  the merge cap. It **extends the `PyAutoMind/batches/` record schema** (one file per shift,
  same folder, same ledger-merge rules) and **the brief is the launch act**: writing it with
  `review-at:` is the human performing the dispatch that AUTONOMY.md "What a batch launch
  is" requires. The digest separates brief work from backlog picks and gives a one-line
  reason per pick.
- **Goals the orchestrator decomposes become DRAFTS only**, filed with proposed `Witness:`,
  `Consequence:` and `Lane:`, approved in bulk at check-in. Only already-formalised prompts
  run. Loosen this only after the Shadow window and the pilot's overrule rate say so.

## Lane, not Needs (decision taken in this review, 2026-11-03 — flagged as Q1)

`Lane:` already exists (`any` | `local-dev`; 41 backlog prompts carry it, 30 of them
`local-dev`), the batch planner rejects on it (`_lane_ok`), the sizing faculty parses it
(`LANE_VALUES`), and WORKFLOW.md fixes its meaning as "an intrinsic scheduling requirement".
A second routing field would have to agree with it on every prompt. So the ruling's
`Needs: ral | gpu | wsl-data | none` lands as:

```
Lane: any | local-dev | ral | gpu | wsl-data
```

`ral`, `gpu` and `wsl-data` each **imply `local-dev`** (they are refinements of it, never
alternatives), so every existing consumer keeps working: `_lane_ok` treats anything but `any`
as laptop-only; the new values add the RAL-gateway route (`ral` → packet to the Science
orchestrator), the GPU slot count (`gpu` → at most one at a time on the laptop) and the
`/mnt/c` guard (`wsl-data` → never a cloud session, outputs to a Linux scratch then copied).
`none` is spelled `any`. WORKFLOW.md's rule that `Lane:` never grows a product name
(`claude`, `codex`) is kept: these are resources, not products. (The spelling
`Lane: any | local-dev` appears only in two archived `complete/` records, never in the
backlog; the parser reads it as `any`, and phase 2 rejects it explicitly.)

## Design principles

- **Two rhythms.** AI execution is event-driven: CI finishes, a SLURM job completes, a
  dependency unblocks, a worker ends. The human review cadence (a 2–3 h digest, capped at
  the brief's review-minute budget) is separate and never drives execution.
- **A deterministic watcher with no LLM in it** polls `gh pr checks`, `squeue` (through the
  project's `hpc/sync jobs`, never raw) and Mind state, and starts a Claude session only when
  there is work to do. No tokens are spent watching. Claude sessions still never hold timers:
  the watcher is the one narrow exemption to `policy/end_at_deliverable.md`, written as a
  script that is not a session, and the hook keeps blocking every session as before.
- **One Mind writer per shift.** The shared Mind checkout has lost work to concurrent
  sessions repeatedly (reset --hard 09-30, `pull --rebase --autostash` conflict markers
  10-07, `prompt_sync_push` sweeping another session's files). Under a shift, **only the
  orchestrator commits to Mind**, from its own temporary worktree with cherry-pick; workers
  hand it ledger lines (their `active.md` claim, their close-out) as files in the lease
  directory, and never touch the canonical checkout. The dashboard self-heal bot is the only
  other mover of `main`, and the orchestrator rebases over it.
- **Spend spare tokens on cheaper review, not on more PRs:** independent witnesses; an
  adversarial second session; a one-screen **proof packet** per task (before/after numbers
  or a figure, the witness command and its output, what was *not* checked); bigger tasks,
  fewer PRs.
- **Background campaigns are bounded:** a hypothesis, a token budget, a stop condition and a
  measurable outcome. No refactoring to fill tokens.
- **The Science orchestrator is conservative.** It may produce diagnostics, compare seeds,
  and flag parameters at their bounds. It never gives a scientific verdict: Cortex records
  observed facts and the human's conclusions. It launches nothing the brief did not allow.
- **No new organ.** The orchestrator is the Brain's **batch conductor grown up** (`batch
  brief` / `dispatch` / `digest` verbs plus the watcher script), not a new conductor; Mind
  stays the task queue, Cortex the run record, Insight the campaign intent, Heart the gate.
- **A blocked decision sets that line of work aside** (decide-and-flag, or park with a
  question in the digest) and the orchestrator moves on. It never stalls the shift.
- **Every phase ships a machine-checkable `Witness:`** so its own review is minutes.

## External facts (verified 2026-11-03 against code.claude.com docs; recheck at phase 3)

- **Projects** (claude.ai/code and the desktop Code tab, under More): public beta on Pro,
  Max and Ultra, rolling out gradually; not on Team/Enterprise. Threads are cloud sessions by
  default, each on its own branch, sharing repos, instructions and memory; a thread can run
  **on this machine through Remote Control** (Claude Code ≥ 2.1.280, machine awake). Whether
  this account has it is a UI check, not a plan check.
- **Cloud scheduled tasks** (formerly routines): minimum interval **1 hour**; triggers are
  cron, an HTTP POST, and GitHub **pull request / release / issue** events only — no
  `check_run`, `check_suite` or `workflow_run`. Runs are fresh clones with no local files, no
  RAL and no `/mnt/c`. So the cloud lane cannot react to CI finishing on its own; a
  GitHub Action that labels a PR on green would be the only event bridge.
- **Desktop scheduled tasks** run only while the app is open and the machine is awake (one
  catch-up run after a sleep). `/loop` and CronCreate run only while that session is open.
  Nothing local survives a reboot.
- **Script-started sessions:** `claude --bg` starts a background session that survives
  sleep (not reboot) and is steerable with `claude attach <id>`; `claude -p` sessions are
  hidden from the picker but resumable by `--resume <id>` (a `--session-id` can be chosen
  up front). Whether either appears in the desktop app's session list is **not documented**
  and is phase 4's first witness.

Consequence for the launch mechanism: the watcher is **local** (a WSL systemd user timer or
cron, independent of the desktop app), workers are `claude --bg` sessions in per-task
worktrees, and the laptop stays awake for the shift (it must anyway for RAL SSH and `/mnt/c`).
A cloud scheduled task is at most an hourly fallback collector and is not in scope before
the pilot.

## Phases (each its own prompt via /start_dev, in order unless noted)

Phase numbers are integers (the dashboard's `Phase:` parser is `int()`); the original phase 1
split into 1 and 2 on size, so later phases moved up by one.

1. **Policy and formats (prose only).** Amend `end_at_deliverable.md` (watcher exemption),
   `AUTONOMY.md` (shift brief = launch; unattended `glance` guards; drafts-only decomposition;
   the push test; one-Mind-writer rule), `batch.md` + batch `AGENTS.md` (backlog dip under the
   brief), `batches/AGENTS.md` (brief and digest schemas, proof packet, `Lane:` doc in
   REFERENCE.md). *Witness:* hook still blocks timers (sample payloads exit 2); every new
   section carries a dated heading and a revert condition; `lifecycle.py check`,
   `repos_sync.py --check` and the Brain tests stay green. *Consequence:* judge. *Lane:* any.
2. **Lane values, brief schema and census (code).** `LANE_VALUES` grows `ral | gpu |
   wsl-data`; `_lane_ok` keeps them laptop-only; intake proposes a lane from the text and
   passes declared headers through; census counts lanes; `batch brief --check` validates a
   brief file against the schema. *Witness:* unit tests for each rule, a sample brief
   accepted and one lacking `review-at:` refused, a `Lane: any | local-dev` rejected.
   *Consequence:* glance. *Lane:* any.
3. **Orchestrator runtime: watcher, dispatch safety, digest.** The non-LLM watcher
   (systemd user timer), the session template, leases and claims, no duplicate dispatch,
   crash recovery, the kill switch, the usage-rate guard, the one-Mind-writer path, `batch
   dispatch` and `batch digest`, and the digest's delivery to the shift issue. *Witness:* a
   dry shift with fake workers (`PYAUTO_ORCHESTRATOR_FAKE=1`): two watcher ticks overlapping
   dispatch exactly one worker per lease; a killed worker's lease expires and is re-dispatched
   once; the kill-switch file stops the next tick; the usage cap refuses the N+1th spawn; the
   digest file validates and the issue comment is posted on a sandbox issue. *Consequence:*
   judge. *Lane:* local-dev.
4. **Dev orchestrator pilot.** Two shadow shifts first (the orchestrator proposes and
   digests, the human works as today, minutes are logged) to set the baseline; then 2–3
   workers, 2 h shifts, `glance` merges under the guards, only `notify`/`glance` work plus
   invariance or refactor tasks. Check Projects in the UI; if present, trial it for the
   cloud lane only, with Mind and auto-memory kept as the sources of truth. *Witness:* a
   `batches/pilot.md` table with one row per shift (planned vs actual review-minutes,
   merges, reverts, overrules, pushes, drafts filed, tokens) for ≥ 6 shifts, the baseline
   rows included; `claude --bg` workers confirmed attachable (and whether they show in the
   desktop app, recorded either way). *Consequence:* judge. *Lane:* local-dev.
5. **RAL handoff.** The RAL test packet format (commit, script, partition, resources, the
   pass/fail rule, the dev task it witnesses); the Science orchestrator submitting under
   `policy/hpc_ral.md` and AUTONOMY.md "Scheduler actions" **only against a packet
   allowance the brief names** (count, partition, CPU-hours; never bulk CPU on `gpu`; never
   `HPCPullPyAuto` on the shared mirror; private checkouts for A/B runs); the result
   returning as the dev task's `Witness:` and un-parking it. *Witness:* a packet submitted
   with `hpc/sync act submit --dry-run` leaves one `actions.log` line; a finished packet
   flips the dev row from `awaiting-ral-witness` to its ship step; an over-allowance packet
   is refused and digested. *Consequence:* judge. *Lane:* ral.
6. **Science orchestrator.** Bounded campaigns with explicit protocols, collect-on-completion
   via the watcher plus `cortex checkin`, automatic diagnostics (seed comparison,
   bound-hitting parameters, convergence flags), and human scientific checkpoints. Start with
   an analysis whose correctness can be checked independently. *Witness:* one campaign from
   brief to `awaiting-ruling` with zero human messages between; the ledger carries only
   `run` and `note` lines written by the machine and `result` lines written by the human.
   *Consequence:* judge. *Lane:* ral.
7. **Verification campaigns** (alongside phases 4–6), each with a hypothesis, budget and
   stop condition: golden-number invariance gates (so refactors become `notify`),
   numpy/JAX/numba parity, finite-difference vs autodiff gradients, simulate → fit →
   recover, metamorphic tests (equivalent lens descriptions, symmetries). *Witness:* each
   campaign lands as a CI leg or a `pyauto-brain` check with a stop condition in its prompt,
   and the sizing faculty regrades the affected backlog prompts to a cheaper tier.
   *Consequence:* glance per campaign. *Lane:* any.
   **Split 2026-11-17 into two parts** (the number stays 7; the parts are labels, not phase
   numbers): **7a** golden-number invariance and numpy/JAX/numba parity gates, run inside the
   Maintenance orchestrator (phase 14), because they are bounded changes with mechanical
   witnesses and they turn refactors into `notify` work; **7b** finite-difference vs autodiff
   gradient checks, simulate → fit → recover and metamorphic tests, run with phases 15 and 6,
   because they are experiments with verdicts.

Phases 8 to 13 are the programme milestones M1 to M6 (see "Programme" below).

14. **Maintenance orchestrator** (added 2026-11-17). Shifts that do the organism's important
    maintenance work from what the boards already report. Keep Heart green: the `_green.py`
    lane grows from filing drafts to owning the work. Work Brain's hygiene findings (slow
    tests, scripts and imports, CLI noise, dependency-cap drift, stale API docs, workspace doc
    blocks, git and packaging debris). Speed up unit, integration and smoke tests and CI legs
    (`/ci_speedup`). Do other code speed and quality upkeep whose fix is a bounded change with
    a mechanical witness. *Reuses:* the Dev orchestrator's watcher, briefs, digest and gates,
    with a maintenance-scoped backlog and its own goals line. *Plans:* where the work comes
    from (Heart reasons, the `/hygiene` ledger, CI timing records, the no-run census), how a
    finding becomes a sized prompt with no human writing it, which tiers it may merge
    unattended, and what its digest reports (board deltas: minutes saved, reasons cleared,
    debris removed). *Out of scope:* experiment and new-capability work (phase 15). Hosts
    phase 7a. Prompt: `draft/feature/pyautobrain/maintenance_orchestrator.md`.
    *Consequence:* judge. *Lane:* local-dev.
15. **Experiment and capability-speedup orchestrator, planning only** (added 2026-11-17). Covers
    PyAutoPulse and PyAutoInsight work and anything shaped like it: profiling campaigns,
    sampler trials (`/sampler_pipeline`), "make this likelihood faster" experiments, and new
    functionality whose purpose is speed (a new operator, route or search). These run
    experiments with verdicts or build new capability, so they are not maintenance and will
    likely need their own orchestrator or way of running. *Settles:* how a campaign is
    briefed, who judges a verdict, how RAL and GPU compute is allowed for, and how results
    reach Pulse, Insight and the Cortex. *Relates to:* phase 5 (RAL packets), phase 6 (Science
    orchestrator) and the likelihood-lifecycle epic's later phases, which already run this way
    by hand. No build. Prompt:
    `complete/2026/12/adaptation-orchestrator-plan.md` (plan: `draft/research/pyautobrain/adaptation_orchestrator_plan_report.md`).
    *Consequence:* judge. *Lane:* any.

**Execution order (2026-11-17).** Phase numbers stay integers and the order is not the
number. After the M3 gate (phase 10): **14** Maintenance orchestrator, with **7a** inside it;
then **15** (planning, any time after the gate); then **5** RAL hand-off packets (after 15,
which settles how compute is allowed for); then **6** Science orchestrator, with **7b**
alongside 15 and 6. M4 to M6 (phases 11 to 13) run in parallel from phase 14 onwards. Phases
5, 6 and 7 had no prompt files on 2026-11-17 (nothing in `draft/`, `active/` or
`planned.md` names them outside this epic).

## Cross-cutting requirements (owned by the phases named)

- **Crash recovery and duplicate dispatch (phase 3).** A lease is a file in the watcher's
  state directory (`~/Code/PyAutoLabs-wt/.orchestrator/<slot>/leases/<task>.json`: task,
  worktree, session id, started, heartbeat, expires). A tick dispatches only against a
  free task with no live lease; a worker with a stale heartbeat past its expiry is declared
  dead once, its worktree inspected, and the task re-dispatched **at most once per shift**
  with the crash noted in the digest. The repo/worktree claim guard (`worktree_check_conflict`)
  still runs inside the worker; the lease is the orchestrator-side mirror of it.
- **Usage-rate guard (phase 3).** No usage API exists locally, so the guard is counted:
  a cap on concurrent workers, a cap on sessions per shift, and a token budget in the brief
  consumed from each session's final usage report (`claude -p --output-format json`
  carries it; `--bg` sessions write theirs at exit). At the cap the watcher stops spawning
  and the digest says why. The kill switch is a file (`STOP` in the slot directory) and the
  watcher's first check.
- **Mind write contention (phases 1 and 3).** See "One Mind writer per shift".
- **How the digest reaches the human (phases 1 and 3).** The digest is written to the
  shift's `batches/<slot>.md` (ledger, auto-merged) and posted **once** as a comment on a
  per-shift GitHub issue in PyAutoMind; the orchestrator chat shows the same text when
  opened. A push notification is the one tool call reserved for the push test. The HTML
  packet is opt-in.
- **What the pilot measures (phase 4).** Per shift: `review-minutes-planned` vs `-actual`,
  verified merges, `glance` auto-merges, reverts, human overrules of orchestrator picks,
  pushes sent, drafts filed and approved, tokens, workers crashed. The target metric is
  verified merges (plus accepted drafts and packets) per `review-minutes-actual`; the
  baseline is the two shadow shifts.

## Success measures (pilot)

Fewer routine interruptions. Zero critical decisions taken without the human. More
independent evidence per task. Planned review minutes within 25 % of actual by the sixth
shift. Corrective-PR and revert rates no worse than the current calibration log. Verified
work per human review-minute above the shadow-shift baseline.

## Open decisions for the human (from the 2026-11-03 review)

1. `Needs:` → `Lane:` values (recommended yes; see "Lane, not Needs").
2. Phase 1 split into prose (1) and code (2), later phases renumbered (recommended yes).
3. Digest delivery via a per-shift PyAutoMind issue comment plus the ledger (recommended).
4. The shift brief's RAL packet allowance counts as "the human asked for that run" under
   AUTONOMY.md "Scheduler actions" (recommended yes, bounded; lands in phase 5). — ruled 2026-12-20: no for now; per-packet `/go` (Adaptation plan ruling 1)
5. Launch mechanism: local watcher + `claude --bg` workers; Projects only for the cloud lane
   after a UI check (recommended).
6. Shadow shifts first in the pilot (recommended, two shifts).

<!-- formalised by the Intake (Conception) Agent on 2026-11-03 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/b15ff817-f0d9-4ab3-b23f-735fcbb990f5/scratchpad/autonomous_orchestrators_epic.md; reviewed and restructured 2026-11-03 (design review session) -->

## Programme: from the review to autonomous runs (adopted 2026-11-12)

Adopted by the human on 2026-11-12 (kickoff session) from the roadmap written after the ecosystem
review of 2026-11-10: `Science/scratch/ecosystem_review_2026-11/PROGRAMME.md` (now history; this
section is the source of truth) and the report, private Artifact
https://claude.ai/artifact/4A94P1cevvkESoM22QoMWm. Each session starts from the programme prompt in
PROGRAMME.md, reads the state table below and carries on from the first unfinished row.

**End state.** Scheduled cloud shifts that pick work from a ranked, premise-checked backlog,
dispatch 5–20 workers, and verify and merge `notify`/`glance` work unattended under gates GitHub
enforces; the human reads one digest per shift and rules only on judge-tier items.

**Numbering.** Milestones M1–M6 are epic phases 8–13 (the dashboard's `Phase:` parser is `int()`);
a task's prompt carries its milestone's phase number and names its task id (e.g. M1.1) in its
first line.

**Changes made at adoption (human-approved 2026-11-12):**
1. **Phase 4c folds into M3.** No further live shifts run on the watcher before M1 closes its
   confirmed state-machine gaps. 4c's existing rows (2 shadow, 2 live) stay as the baseline; its
   remaining live shifts are M3.1/M3.2; 4c closes at the M3 exit with its write-up.
2. **Phases 5–7 are parked behind M3**, unchanged. Phase 7 campaigns (glance per campaign) are
   candidate M3.2 shift workload. *(Order after the gate superseded 2026-11-17: see "Order after
   the M3 gate" below.)*
3. **M1.3's draft is `Consequence: judge`.** Slices 1–2 are re-graded when sliced; if they stay
   judge, the merge is the human's.
4. **M1.4 runs before M1.3**, so every later merge records its actor.

**Human gates.** M1: none (all glance). M2: five rulings in one sitting (decision sheets prepared
during M1). M3: the unattended `glance` grant (after ten stage-2 rows). M4: the worker definition.
M5: the design, then each step up in workers. M6: each widening of a grant. Always the human's:
off-schedule release approval, manual release version, forcing YELLOW / accepting a named RED, the
kill switch, quarantine doctrine, judge-tier merges, the timing of any live shift.

**Exit tests.**
- **M1:** every task merged with its witness (command + observed result); the batch conductor's
  suite passes; one shadow shift whose digest and ledger row agree with GitHub and with what the
  workers did.
- **M2:** each ruling recorded in doctrine with its date; the builds merged; for M2.1 the 228 logged
  ships replayed through the new scope, with the share still needing an override.
- **M3:** ten stage-2 rows in `autonomy_log.md`; every path in M3.1 exercised at least once with
  evidence; in every shift the merge count equals GitHub's and every PR is recorded. Then the
  human rules on the unattended `glance` grant.
- **M4:** a cloud session holding only the declared bundle takes a glance task from start to an
  open PR, fixed load measured; Mind `main` receives no generated-file commits and its drift check
  is green.
- **M5:** at the target worker count, a run of consecutive shifts (count: human) reviewed by digest
  alone, no failure needing hand recovery.
- **M6:** scheduled cloud shifts; digest and shift numbers on the Brain board; the nightly kept
  green by a shift; grants widened only on evidence; the laptop watcher retired.

"Re-check first" = the review did not verify the finding: the task starts by re-checking it at
source and is dropped or reshaped if it does not hold. Side-lane rows are off the critical path.

### M3.6 and the route to the M3 gate (2026-11-17)

Added after the review of shift 2026-11-16-pm (rulings R1 to R5 given by the human on
2026-11-17, recorded in the M3.3 and M3.6 prompts that build them). The shift was unattended,
but the sittings at each end were not designed: the human spent longer launching and closing
it than the 45 review-minutes it was planned around (about 26 min at kick-off, 85 min after;
`review-minutes-actual: 20` as the human counts it). M3.6 is the friction fixes; M3.3 is the
two sheets that design those sittings.

**Build order.** A shift never changes its own watcher, writer or release path, so these are
built and merged first, in chat, with the human's `/prm`:

1. M3.6a (launch), M3.6d (writer) and M3.6e (merge counting), in parallel: different files.
2. M3.6b then M3.6c (planner and tick). They touch the same file, so one after the other.
3. M3.3 slice 1 (the readiness pass). Slice 2 (the decisions block) may follow the shift.

These may ride in the next shift's own brief: M3.6f (tests, skill text, worker PATH), M3.6g,
M3.6h (ruled), and the `autonomy_log.md` heading if M3.6d has not already landed it.

**Supply, the human's two acts.** Before a shift can reach ten rows it needs ready `glance`
work:

- the witness sitting (`draft/maintenance/pyautomind/witness_backfill_scan.md`): 115 drafts
  have no `Witness:`, and a draft without one is never `glance`;
- release the PyAutoArray and PyAutoFit claims (merge or park those two tasks), which frees
  152 drafts.

**The M3.2 shift.** Three hours, `first: glance`, at least twelve ready `glance` tasks for the
eight rows still needed, `merge-cap: 4` and a token budget at about 70% of the plan's
estimate, so both refusals happen live. If it lands fewer than eight, the carry-over step
(M3.6c) makes the next shift finish them. Then the gate: the human's ruling on the unattended
`glance` grant, and 4c closes with its write-up.

### M3.7 Shift speed: the chat loop in the worker, the full sweep after merge (2026-11-19)

Added after the speed review of shifts 2026-11-18-pm, -pm2 and 2026-11-19-am
(`Science/scratch/orchestrator_speed_review_2026-11-19/review.md`) and the human's rulings in
chat on 2026-11-19 ("approved, all rulings yes"). The real work takes 10 to 16 minutes per
task; the rest was the full local suite, the serial smoke (0 failures in 7 tasks), ticks and
the merge chain. Target: worker to PR in 10 to 16 minutes, merged when PR CI is green, the
full workspace sweep in the cloud once per shift and nightly.

**Rulings S1 to S7** (each recorded in the prompt that builds it):

- S1 leg 1: changed test modules and the witness locally; PR CI is the full-suite verdict (M3.7a).
- S2 leg 2: no full smoke before an unattended merge; the worker's targeted smoke stands.
  Revert: one red sweep traced to an unattended merge (M3.7b).
- S3 leg 5: one independent review in the worker, no adversary pass (M3.7a).
- S4: the watcher dispatches `workspace-smoke.yml` at shift close and reads its runs; nightly
  CI minutes accepted; a red sweep blocks unattended merges on the affected repos and files
  one bug draft; reverts are draft PRs for the human; bisection from chat (M3.7d, M3.7e).
- S5: a close-out may start at PR-open and wait in-turn for CI (M3.7b).
- S6: M3.6j ruling (a) amended, branch update and CI rerun only on file overlap or a
  conflict. Revert: one red `main` traced to two disjoint shift PRs (M3.7b).
- S7: `decision-taken` refused at PR-open with no close-out; it stays an "earlier" PR in the
  merge order (M3.7c).

**Build order.** In chat, Opus 5.5 workers at medium effort, every PR merged by the human's
`/prm`: M3.7a, then M3.7b, then M3.7c (same files, one at a time); M3.7d in parallel (Heart);
M3.7e last. Deploy by pulling the canonical Brain and Heart checkouts only when no shift is
live.

**Later, filed 2026-11-19 as drafts.** Two workers on one library on disjoint files; decide after M3.7 has run
in a shift (`draft/feature/pyautobrain/two_workers_one_library_disjoint_files.md`). PR CI is the remaining floor (PyAutoFit 10 minutes): a `/ci_speedup` task (`draft/maintenance/ci/pyautofit_ci_speedup.md`). M3.7e review follow-ups: both merged 2026-11-19 (PyAutoBrain#695, `complete/2026/11/sweep-followups.md`).

### Order after the M3 gate (2026-11-17)

This replaces the 2026-11-12 "phases 5–7 parked behind M3" for the order only; that text stays
above as history. Phase numbers stay integers; order is not number.

| order | phase | what | against M4 to M6 |
|---|---|---|---|
| 1 | M3 gate (10) | unattended `glance` grant | |
| 2 | 14 Maintenance orchestrator (new) | shifts fed by Heart reasons, the hygiene ledger, CI timings and the no-run census | runs on the laptop watcher alongside M4; the natural workload for M5's cloud shadow shifts |
| 2a | 7a (split from 7) | golden-number invariance and numpy/JAX/numba parity gates | inside phase 14: bounded changes with mechanical witnesses that turn refactors into `notify` work |
| 3 | 15 experiment and capability-speedup orchestrator (new), planning only | research prompt | any time after the gate; no build |
| 4 | 5 RAL hand-off packets | | after 15, which settles how compute is allowed for |
| 5 | 6 Science orchestrator | | after 5 |
| 5a | 7b (rest of 7) | gradient checks, simulate-fit-recover, metamorphic tests | with 15 and 6: experiments with verdicts |
| | M4, M5, M6 (11 to 13) | cloud worker, cloud watcher, scheduled shifts | unchanged, in parallel from step 2 |

### For the infrastructure review, not M3.6 (2026-11-17)

Findings from shift 2026-11-16-pm that belong to the infrastructure review the human plans
after M3:

- workers have no SSH keys, so no `sacct` and no GitHub over SSH;
- the auto-mode classifier denying Mind lifecycle commands inside workers;
- the worker environment as a whole (venv, PATH, `pyauto-heart`);
- sessions idling for an hour after their deliverable;
- the watcher reading the shared Mind checkout (M4.3 already plans one write path);
- how long-lived `active.md` claims shut out the backlog;
- Heart counting behind or dirty local checkouts as RED;
- the scheduler guard blocking a test job the human had asked for;
- `autofit.__version__` printing 2026.8.17.1 at the 2026.11.12.1 tag.

### Programme state table

| milestone | task | state | evidence |
|---|---|---|---|
| M1 (ph 8) | M1.1 Close the four watcher state-machine gaps — record `complete/2026/11/shift-watcher-state-gaps.md` (CODE-1, CODE-2, ORCH-1, ORCH-3; confirmed) | **merged 2026-11-12** (PyAutoBrain#604, eecd2d505; Heart RED dev override by human) | `python -m pytest tests/test_orchestrator_*.py tests/test_batch_watch.py -q` → 134 passed, 1 skipped; 4 witness tests pass, all new tests fail on base; independent review CLEAN after fix 1898e11; CI pytest 3.12/3.13 green. Follow-ups: `draft/bug/pyautobrain/shift_watcher_followups_after_state_gaps.md` |
| M1 (ph 8) | M1.2 `prompt_sync_push` commits only the paths it is given — record `complete/2026/11/prompt-sync-explicit-paths.md` (FB-1, MIND-1; confirmed) | **merged 2026-11-12** (PyAutoMind#555 7ae138d5f + PyAutoBrain#605 3dfe3707d; Heart RED dev override by human) | `grep -n "add -A" scripts/prompt_sync.sh` → nothing; prompt_sync tests 21 passed (9 fail on old script); Mind suite 750 passed; independent review CLEAN after fix; close-out committed via the new helper with close's printed line. Follow-ups: `draft/maintenance/pyautomind/prompt_sync_explicit_paths_followups.md` |
| M1 (ph 8) | M1.4 Merge-actor column + random-sample audit — record `complete/2026/11/merge-actor-audit.md` (FLOW-2; confirmed) | **merged 2026-11-12** (PyAutoMind#558 dbc9affaf + PyAutoBrain#607 68e263a1f; human authorized the doctrine edit live; Heart RED dev override by human) | `lifecycle.py close … --actor in-turn-human-commanded` wrote the close row `in-turn-human-commanded (mergedBy Jammy2211)`; `lifecycle.py shadow-recount` → 69 ruling rows: human /prm 31, automatic/in-turn 10, not stated 28; `audit-sample --seed 20261112` → 19 of 93, same twice; Mind suite 772, Brain closeout 21; review CLEAN after fix. **Judge question for the human:** re-mark historical rows (38 counted would remain vs target 20) |
| M1 (ph 8) | M1.3 Premise check before dispatch + Lane backfill, slices 1–2 — record `complete/2026/11/premise-lane-checks.md` (MIND-2, MIND-3; confirmed) | **merged 2026-11-12** (PyAutoMind#559 + PyAutoBrain#609; block-gate RED override by human); backfill applied (e25156929) | `pyauto-brain batch premise --at 2026-11-06T11:20Z` → both 11-06 drafts `obsolete` with evidence; `lane_backfill.py` → 0 pool drafts without Lane after apply (119 written: 109 any/8 ral/2 wsl-data); Brain 1718, Mind 772; review CLEAN after fix. Follow-ups `draft/feature/pyautobrain/premise_check_followups.md` |
| M1 (ph 8) | M1.5 Shift numbers right and kept — record `complete/2026/11/watcher-numbers-and-push.md` (re-checked on Brain 68e263a: CODE-4/ORCH-7/ORCH-8 partly, FLOW-6/SIG-5 hold) | **merged 2026-11-12** (PyAutoMind#560 + PyAutoBrain#612, with M1.6; RED dev override by human) | `test_orchestrator_tokens.py`, `test_digest_counters.py` pass (live/parked/close-out tokens, dedupe, unreadable→refuse, tick-1 reservation, exits→counters, human merge counted, one pilot.jsonl line amended by late arrival); Brain 1747; review clean after 3 rounds |
| M1 (ph 8) | M1.6 A blocked worker reaches the human off the laptop (ORCH-13 re-checked: holds) — same record | **merged 2026-11-12** (PyAutoBrain#612); rulings: GitHub @mention on the digest issue, posted by a **bot token** (`PYAUTO_SHIFT_GH_TOKEN`, human to create); AUTONOMY network-surface amendment signed off | `test_orchestrator_mentions.py` (one comment then none, retry, no mention on finish/crash), `test_the_watchers_posting_token_never_reaches_a_worker_or_closeout` pass. **Human act pending:** bot token + `mention_login` |
| M1 (ph 8) | side: nightly outcome record + same-night bug tasks — `draft/feature/pyautobrain/nightly_outcome_record_and_same_night_bug_tasks.md` (NIGHT-1, NIGHT-2) | not started | |
| M1 (ph 8) | side: unit-test trends + hygiene ledger on boards — record `complete/2026/11/dev-metrics-boards.md` (SIG-2, SIG-3 re-checked: both hold) | **SIG-2 merged 2026-11-12** (PyAutoHeart#339); SIG-3 split to `draft/feature/pyautobrain/brain_board_hygiene_ledger.md` | local cloud-style render: 12/12 suite cards 2 charts, 12/12 import cards 1 chart, total 9,777; Heart 1334; review CLEAN; live board to confirm after next daily run |
| M1 (ph 8) | prep: M2 decision sheets (M2.1–M2.5 + quarantine side) | **done 2026-11-12** (Fable, read-only) | `Science/scratch/ecosystem_review_2026-11/m2_decision_sheets/README.md` + 6 sheets; M2.1 replay: 267 logged ships, 231 RED, under the draft scope 6 (2.2%) would still block (upper bound 11%); MIND-4 re-checked: holds; extra ruling surfaced: dev gate treats STALE as pass (`heart/readiness.py:67-68`) |
| M1 (ph 8) | exit test (see above) | **PASSED 2026-11-13**: tasks 6/6 merged; batch suite green; shadow shift `batches/2026-11-13-am.md` — digest posted once on PyAutoMind#561 at 11:03:32Z, ledger 790ded32 on main (one pilot.jsonl line, one pilot.md row), row agrees with the workers (0 dispatched, 0 tokens, merged []) and GitHub (no worker PRs; 5 human merges in the window = the shadow baseline cell). Findings → `draft/bug/pyautobrain/shadow_shift_m1_exit_findings.md`. **M1 COMPLETE** | |
| M2 (ph 9) | M2.1 Heart branch-scoped dev verdict + feed age / event triggers — `active/dev_ship_reason_scope_and_feed_age.md` (REL-1, DASH-3); feed-age slice is glance, may build early | **merged 2026-11-13** (PyAutoHeart#342; record `complete/2026/11/heart-dev-scope.md`); post-merge `readiness --dev --repos PyAutoBrain` correctly STALE on a 13 h snapshot, then on Brain CI still running. **Unpolled repos ruled 2026-11-13: not Heart-gated + PR-check guard** (to build) | |
| M2 (ph 9) | M2.2 Server-side merge gate + `gh pr merge --auto` — `draft/maintenance/ci/server_side_merge_gate.md` (PR-3); needs the human's admin credential | **applied 2026-11-13 to 12 of 14 stage-1 repos** (human approved; `apply.sh --apply --with-bot-bypass`; required status checks, no reviews, allow_auto_merge on). Heart + Hands deferred: GitHub rejects an Actions bypass; their board commits must move to the bot token first (follow-up item 12) | |
| M2 (ph 9) | M2.3 Absent Lane fails closed; importance signal replaces `queue.md` — premise/lane draft slice 3 (MIND-3; MIND-4 re-check first) | **merged 2026-11-13** (PyAutoMind#564 + PyAutoBrain#620; record `complete/2026/11/lane-fail-closed.md`); AUTONOMY "M2 rulings — 2026-11-12"; **first ranked queue.md written (12 entries, human-approved at the M2 gate)** | |
| M2 (ph 9) | M2.4 Release builds the rehearsed commits — `active/release_builds_rehearsed_shas.md` (REL-4) | **merged 2026-11-13** (PyAutoHands#339; record `complete/2026/11/release-rehearsed-shas.md`) together with its Brain callers (#620) and Heart ancestry (#342) | |
| M2 (ph 9) | M2.5 Where the always-apply rules live on the laptop (TOK-3) — human's home folder | ruled 2026-11-12; **draft ready, not applied**: `Science/scratch/ecosystem_review_2026-11/m2_5_home_rules/` (loads 26.5 KB → 12.6 KB; MEMORY.md 128 → 41 lines; 37 stale entries flagged). Finding: the home CLAUDE.md suppresses every repo AGENTS.md on the laptop. Human applies | |
| M2 (ph 9) | side: script-level retry + expiring quarantine in Stage 3; shift-owned nightly lane (REL-2 plausible, REL-3 re-check first) | **merged 2026-11-13** (Heart#345 + Hands#340; record `complete/2026/11/m2-finish.md`); ruled at gate: quarantine-only YELLOW may let the nightly ship (to build, judge) and no retry for timeouts | |
| M2 (ph 9) | gate: five rulings + exit test | rulings recorded (AUTONOMY, dated); M2.1/M2.3/M2.4 + unpolled guard + quarantine **merged**; M2.1 replay done. **Remaining for M2 exit: human acts M2.2 (rulesets) + M2.5 (home rules)**; build nightly-on-quarantine-YELLOW (judge) | |
| M3 (ph 10) | M3.1 One designed live shift ≥ 3 h exercising every unexercised path (absorbs 4c live shifts) | **done 2026-11-16** | warm-up #569 + shifts A/B #570/#571; human accepted the merge-cap and token-cap refusals on offline tests + dry run (not seen live); findings `draft/bug/pyautobrain/m31_live_shift_findings.md` |
| M3 (ph 10) | M3.2 Further shifts to ten stage-2 rows (stage-2 table: 0 rows on 2026-11-12) | **4 of 10 rows (2026-11-24)**; ten shifts 2026-11-18-pm to 2026-11-24-am added two (PyAutoGalaxy#722, #728). Since 2026-11-19-pm every brief sets `merge-cap: 0` (human: stop at PR-open for `/prm`). Route A chosen 2026-11-24: one gate shift (see gate row) | rows #185, #861, #722, #728. Of about 18 `glance` PRs since 11-18: 2 merged unattended, about 8 refused for `decision-taken` (mostly dark-matter profile fixes, likely graded `glance` too generously), 2 by `merge-cap: 0`, 1 public-name rename, about 5 `glance` tasks parked on a question. Review minutes 1 to 15 per shift. Ready supply: 93 `glance` drafts with `Witness:` |
| M3 (ph 10) | M3.3 A fixed sheet per shift — defined 2026-11-17 (ruling R4) as the two sheets: a readiness pass that files rulings in the questions inbox before a shift, and one numbered decisions block at the end of the digest; two slices | **slice 1 shipped 2026-11-18** (PyAutoBrain#674, PyAutoMind#585); slice 2 item 1 (numbered decisions block) folded into PyAutoBrain#718 (numbered review table at the top of the digest, human ask 2026-11-24; **shipped 2026-11-25**, PyAutoBrain#719 + PyAutoMind#606, `complete/2026/11/digest-review-table.md`); rest of slice 2 remains a draft | `complete/2026/11/shift-readiness-pass.md`; slice 2 `draft/feature/pyautobrain/shift_decisions_sheet.md` |
| M3 (ph 10) | M3.4 Chat cockpit: live event stream + watch/steer a shift from a Claude chat (human ask 2026-11-14; doctrine carve-out needs the human's word) | **built 2026-11-16**: engine PyAutoBrain#647 (record `complete/2026/11/m34-engine.md`); carve-out, hook and `/cockpit` PyAutoMind#575 + PyAutoBrain#648 + PyAutoMind#577 (record `complete/2026/11/m34-cockpit.md`). Ran in shift 2026-11-16-pm. Remainder folded into M3.6g | `draft/feature/pyautobrain/shift_chat_cockpit.md` |
| M3 (ph 10) | M3.5 Questions inbox: parked worker questions collect in one list the human clears in bulk after a run; calm FYI pushes; an answer makes the task startable again (human ask 2026-11-14, shift A) | **built 2026-11-16**: PyAutoMind#576 + PyAutoBrain#649 (record `complete/2026/11/m35-inbox.md`). Ran in shift 2026-11-16-pm (Q3). Remainder (an answer restarts its task in the same shift) folded into M3.6c | `draft/feature/pyautobrain/questions_inbox_bulk_answering.md` |
| M3 (ph 10) | M3.6a Launch preflight: `brief --new` makes the shift issue, `--check` refuses a live brief without `issue:`, login probe, the watcher finds the one open brief on Mind origin/main and stops after the late window | **merged 2026-11-17** (PyAutoBrain#664 55b7d3073 + PyAutoMind#582 43ea49b42; record `complete/2026/11/shift-launch-preflight.md`); Heart RED dev override by human, merged by human /prm | witness 7/7 + 5 review-round tests fail on base, pass; Brain 2217 (1 env failure also on main), Mind 1040; Fable 5.2 review FINDINGS (stale override hid the open brief; digest lost after downtime; orphan issue) → fixed → CLEAN; login probe is `claude auth status --json` (no model call); AUTONOMY: login-probe amendment + fourth network exception |
| M3 (ph 10) | M3.6b Named tasks and the planner: per-epic limit on `Phase:` tasks only (R5), a reason for every task not started, skip claimed-repo (R2) and no-`Witness:` drafts, backlog scope default, organ rule for renderer tasks | **merged 2026-11-17** (PyAutoBrain#668, #667) | `complete/2026/11/shift-named-tasks-and-planner-skips.md` |
| M3 (ph 10) | M3.6c Throughput: carry-over at the first tick, in-shift restart with > 30 min left, `first: glance`, session cap from the token budget | **merged 2026-11-17** (PyAutoBrain#670, #669) | `complete/2026/11/shift-throughput-carryover.md` |
| M3 (ph 10) | M3.6d Ledger: refuse at queue time, an edit op, hold the completion when a sibling write is set aside, heading for the `autonomy_log.md` table, mechanical set-asides are not "needs you" | **merged 2026-11-17** (PyAutoMind#581 cf57daefa + PyAutoBrain#663 419c15c08; record `complete/2026/11/shift-ledger-edit-op.md`; shadow row merged-unchanged); Heart RED dev override by human, merged by human /prm | witness 7 + 9 review-round tests fail on base, pass; Brain 2217 (1 env failure also on main), Mind 1040; Fable 5.2 review FINDINGS (empty-`new` edit read as mechanical; closing ops order-dependent; replay of committed ops) → fixed → CLEAN |
| M3 (ph 10) | M3.6e Tier consistency: in-shift merges count against `merge-cap`, R3 in AUTONOMY, `start_dev` prints the effective level and merge mode | **merged 2026-11-17** (PyAutoMind#583 f7b4986f3 + PyAutoBrain#665 c2dce4e53; record `complete/2026/11/shift-notify-merge-cap.md`); Heart RED dev override by human, merged by human /prm | witness 7 Brain + 3 Mind tests fail on base, pass; Brain 2218 (1 env failure also on main), Mind 1046; Fable 5.2 review FINDINGS (PR-key collision let two merges share a slot; wrong-row delete in `lifecycle.py close`; release ignored task) → fixed → CLEAN; R3 H3 in AUTONOMY "Merge authority follows Consequence"; watcher closes out `notify` on `glance` terms |
| M3 (ph 10) | M3.6f Worker cost: impact-scoped smoke and PR before long smoke, hermetic Brain tests, no `pgrep -f` waits, `ruff format`, worker PATH | not started (may ride in the shift's brief) | `draft/maintenance/pyautobrain/shift_worker_cost_tests_smoke_and_path.md` |
| M3 (ph 10) | M3.6g Cockpit: same-chat hand-over from the batch skill, watch to the end of the late window, `collect` on a brief shift | **merged 2026-11-27** (PyAutoBrain#729; record `complete/2026/11/cockpit-same-chat-late-window.md`) | `draft/feature/pyautobrain/shift_cockpit_same_chat_and_late_window.md` |
| M3 (ph 10) | M3.6h Heart report-only RED needs no acknowledgement (R1) | **merged 2026-11-27** (PyAutoBrain#730; human rulings (a) mechanised ack incl. old/unreadable reads, (b) R1 on YELLOW, (c) touched set = named tasks + plan; record `complete/2026/11/heart-report-only-red-no-ack.md`) | `draft/feature/pyautobrain/heart_report_only_red_needs_no_shift_ack.md` |
| M3 (ph 10) | M3.7a Worker runs the chat loop: changed tests, witness, targeted smoke, one review (S1, S3) | **merged 2026-11-19** (PyAutoBrain#687, 66ae0cf37; human /prm) | `complete/2026/11/shift-speed-worker-chat-loop.md` |
| M3 (ph 10) | M3.7b Close-out at PR-open, merge on green CI, no pre-merge full smoke, branch update only on overlap (S2, S5, S6) | **merged 2026-11-19** (PyAutoBrain#689, 1a120cbc1; human /prm) | `complete/2026/11/shift-speed-closeout-at-pr-open.md` |
| M3 (ph 10) | M3.7c Watcher latency: 60 s tick and `.done` trigger, early shift close, `decision-taken` refused at PR-open (S7) | **merged 2026-11-19** (PyAutoBrain#691, 1f51de13e; human /prm) | `complete/2026/11/shift-speed-watcher-latency.md` |
| M3 (ph 10) | M3.7d Workspace Smoke nightly when a `main` moved, `commit_shas` input (S4) | **merged 2026-11-19** (PyAutoHeart#355, 8ab527dfd; human /prm); witness items 2 to 4 observed 2026-11-19 (runs 44573385455, 44581790051, 44579050941) | `complete/2026/11/workspace-smoke-nightly.md` |
| M3 (ph 10) | M3.7e Shift-end cloud sweep: dispatch, verdict in the digest, red blocks unattended merges and files a bug draft (S4) | **merged 2026-11-19** (PyAutoBrain#693, 730d06548; human /prm) | `complete/2026/11/shift-end-cloud-sweep.md` |
| M3 (ph 10) | gate: unattended `glance` grant; close 4c (PyAutoBrain#574) with write-up | **done 2026-11-29**: two trial maintenance shifts (2026-11-28-pm, -pm2) took stage 2 to 12 rows, first 10 clean; human ruled "Grant" (AUTONOMY "Stage-2 unattended `glance` granted — 2026-11-29", PyAutoBrain#755); 4c (PyAutoBrain#574) closed with its write-up, `complete/2026/11/autonomous-orchestrators-p4c.md` | |
| M4 (ph 11) | M4.1 Cloud rehearsal (library, workspace, organ task + two `mobile_shift_operation.md` prompts) — BRAIN-4, ORCH-4; re-check first | **done 2026-12-20** as a phone Growth mini-shift. One cloud session was both watcher and workers (8 Opus subagents, at most 3 at a time). Result: 6 PRs at PR-open, all later merged by human /prm, plus bug 1 shipped after a human decision (PyAutoLens#947). 1 bug was dropped as stale. No laptop step was needed. Surface: no `mcp__github__*` tools; preinstalled `gh` with REST working. Fixed by PyAutoBrain#867 and PyAutoMind#646, plus the Heart and Hands copies. Pushes and PRs worked in 6 repos. Editable installs took 27 s. numba was missing. PyAutoReduce was attached mid-session. Then deferred with the rest of the mobile track | digest + evidence: PyAutoMind#644; M4.2 inputs in `cloud_worker_bundle_and_profile.md` "Evidence 2026-12-20"; M5.1 note in `shift_watcher_in_the_cloud.md` |
| M4 (ph 11) | M4.2 Cloud worker bundle, `doctor`, slim profile, travelling rules — `draft/feature/pyautobrain/cloud_worker_bundle_and_profile.md` (BRAIN-1, TOK-2, TOK-3) | not started | |
| M4 (ph 11) | M4.3 One network write path to Mind `main` (MIND-1; PR-1, PR-2 re-check first) | not started | |
| M4 (ph 11) | M4.4 Boards and indexes rendered in CI, not committed (PR-6; DASH-1, MIND-5, KNOW-2 re-check first) | not started | |
| M4 (ph 11) | M4.5 Lessons move from laptop memory into the repos (KNOW-1, FB-3; re-check first) | not started | |
| M4 (ph 11) | M4.6 Cross-repo effects in the gate: one CI-verdict script, dependants' tests after a library merge (FB-4, FB-5, REL-6, FLOW-3; re-check first) | **part 1 merged 2026-11-14** (PyAutoBrain#629; record `complete/2026/11/ci-verdict.md`): one `ci-verdict` for /prm, close-out and pr_health; part 2 (dependants' tests) drafted | |
| M4 (ph 11) | M4.7 Machine-readable completion record (FLOW-4, FLOW-5; re-check first) | not started | |
| M4 (ph 11) | gate: worker definition + exit test | not started | |
| M5 (ph 12) | M5.1 Cloud watcher design vs the report's thirteen constraints — from `draft/feature/pyautobrain/shift_watcher_in_the_cloud.md` | **evidence gathered 2026-12-20, deferred** (human: no mobile development for a while); hosting ruling open | evidence and options in that draft's "Evidence 2026-12-20" section |
| M5 (ph 12) | M5.2 Build behind the tick's existing interfaces, state-store seam (CODE-3, CODE-6, ORCH-6; re-check first) | not started | |
| M5 (ph 12) | M5.3 Cloud shadow shifts → live 2–3 workers, merge cap 1 → 5 → 10 → 20 | not started | |
| M6 (ph 13) | Scheduled cloud shifts; laptop watcher retired | not started | |
| after M3 (ph 14) | Maintenance orchestrator, with 7a (invariance and parity gates) inside it — order 2 after the gate | **slices 14.0 to 14.5 merged 2026-11-27 to 2026-11-29; 14.6 plan approved 2026-11-29** (slice table in the phase 14 prompt; row corrected 2026-12-07) | `draft/feature/pyautobrain/maintenance_orchestrator.md` |
| after M3 (ph 15) | Experiment and capability-speedup orchestrator, planning only — order 3 | **plan done 2026-12-20** (PyAutoBrain#866; plan `draft/research/pyautobrain/adaptation_orchestrator_plan_report.md`; four human rulings: per-packet go, verdicts in Pulse/Insight decisions, merge = read, shared packet module); build: 15a–15e with phase 5 between 15d and 15e | `draft/research/pyautobrain/adaptation_orchestrator_plan_report.md` |
| after M3 (ph 5) | RAL hand-off packets — order 4, after 15 | **DONE 2026-12-20** — shared packet module, `/go`, counted allowance, ral-breach reflex, shift-worker guard; producer `act submit` in the three producer repos (PyAutoLabs/PyAutoBrain#873) | `complete/2026/12/ral-packets-shared-gateway.md` |
| after M3 (ph 6) | Science orchestrator, with 7b (gradients, simulate-fit-recover, metamorphic) alongside 15 and 6 — order 5 | not started; no prompt yet | |

## Progress

- 2026-11-03 — **phase 1 COMPLETE** (PyAutoMind#522, PyAutoBrain#552; record
  `complete/2026/11/autonomous-orchestrators-p1.md`). `policy/end_at_deliverable.md` left
  byte-identical; the watcher exemption is `policy/shift_watcher.md`, and its one-line pointer
  rides with the next stanza refresh. Next: phase 2.
- 2026-11-03 — **phase 2 COMPLETE** (PyAutoMind#523, PyAutoBrain#554; glance auto-merge; record
  `complete/2026/11/autonomous-orchestrators-p2.md`). `Lane: ral|gpu|wsl-data`, `batch brief --check`,
  `batch plan --brief`, intake header pass-through + lane inference, census lane histogram. The
  merge-cap rule is refined: refused only when every named task is `judge` **and** `backlog: none`.
  Next: phase 3 — prompt filed 2026-11-03 and sliced 3a (watcher core) → 3b (dispatch) → 3c (Mind writer) → 3d (digest), chained by Blocked-by; next 3a.
- 2026-11-03 — **phase 3a COMPLETE** (PyAutoMind#524, PyAutoBrain#556; record
  `complete/2026/11/autonomous-orchestrators-p3a.md`): STOP-first watcher tick, exclusive-create
  leases, crash re-dispatch once per shift, usage caps, fake workers; AUTONOMY "The watcher's network
  surface — 2026-11-03". The timer is not installed (human act). Next: 3b, unblocked.
- 2026-11-03 — **Shadow-window ruling (human):** grant `glance` narrowed after a spot audit
  (recorded `complete/2026/11/glance-tier-ruling.md`); **unattended `glance` merges
  get a separate stage-2 sub-window** (first 10 need the independent different-model adversary
  leg). Phase 4 must not auto-merge unattended before that sub-window exists.
- 2026-11-03 — **phase 3b COMPLETE** (PyAutoMind#525, PyAutoBrain#558; record
  `complete/2026/11/autonomous-orchestrators-p3b.md`): real `claude --bg` workers from one session
  template, `claude agents --json` liveness, blocked → parked after 15 min, transcript token budget;
  worker mode `auto` (human). Real dispatch is `sandbox: yes` only until 3c. CLI facts (2.1.316):
  `--bg` ignores `--session-id`, state word `working`, untrusted folders refused fast. Next: 3c.
- 2026-11-04 — **phase 3c COMPLETE** (PyAutoMind#526, PyAutoBrain#560; human /prm; record
  `complete/2026/11/autonomous-orchestrators-p3c.md`): one Mind writer — worker ledger ops in
  `<slot>/ledger/`, committed by the orchestrator from a temporary worktree on `origin/main`, worker
  pre-commit hook refuses direct Mind commits; the 3b sandbox fence is lifted. Next: 3d (digest), unblocked.
- 2026-11-04 — **Shadow-window ruling RECORDED** (PyAutoMind#529, PyAutoBrain#567; record
  `complete/2026/11/glance-tier-ruling.md`): audit 8/8 `ok`; `glance` granted, narrowed (non-PASS witness →
  human `/prm`); stage-2 sub-window table open in `autonomy_log.md`. Phase 4 unattended merges still
  need the shadow-row verb to write into that table.
- 2026-11-04 — **phase 3d COMPLETE — phase 3 COMPLETE** (PyAutoMind#531, PyAutoBrain#569; record
  `complete/2026/11/autonomous-orchestrators-p3d.md`): the shift digest, written into the record
  through the one Mind writer and posted once (marker before the post). Next: phase 4 Dev pilot —
  prompt not yet filed; it must route unattended merges into the stage-2 sub-window table.
- 2026-11-04 — **phase 4 SLICED** 4a (shadow shifts + `batches/pilot.md`) → 4b (unattended `glance`
  close-out + stage-2 Shadow rows) → 4c (the pilot run, ≥ 6 shifts), chained by Blocked-by; prompts
  `draft/feature/pyautobrain/autonomous_orchestrators_p4{a_shadow_shifts,b_unattended_closeout,c_pilot_run}.md`
  (agent proposal, human approved filing). Next: 4a.
- 2026-11-04 — **phase 4a COMPLETE** (PyAutoMind#532, PyAutoBrain#571; record
  `complete/2026/11/autonomous-orchestrators-p4a.md`): `shadow: yes` shifts propose without spawning;
  `batches/pilot/pilot.md` gains one row per shift. Next: 4b, unblocked.
- 2026-11-04 — **phase 4b COMPLETE** (PyAutoMind#533, PyAutoBrain#573; record
  `complete/2026/11/autonomous-orchestrators-p4b.md`): unattended `glance` close-out by one independent
  Opus close-out session; stage-2 rows via `table-append`; AUTONOMY "Stage-2 adversary amendment —
  2026-11-04" (same model allowed). Next: 4c, the pilot run.
- 2026-11-12 — **Programme ADOPTED** (human approval, kickoff session): the review-to-autonomy
  roadmap is filed above as phases 8–13 (M1–M6) with a state table; 4c folds into M3; phases 5–7
  parked behind M3. Next: M1.1 (watcher state-machine gaps).
- 2026-11-12 — **M1.1 MERGED** (PyAutoBrain#604; record `complete/2026/11/shift-watcher-state-gaps.md`). Next: M1.2 (`prompt_sync_push` explicit paths).
- 2026-11-12 — **M1.2 MERGED** (PyAutoMind#555, PyAutoBrain#605; record `complete/2026/11/prompt-sync-explicit-paths.md`). Next: M1.4 (merge-actor column + random audit).
- 2026-11-12 — **M1 side fix MERGED: prompt_sync detached-HEAD push** (PyAutoMind#557; record `complete/2026/11/prompt-sync-detached-push.md`): the temp-worktree Mind-write route now pushes via `PROMPT_SYNC_PUSH_TO=main`, publishing only the helper's own commit. Next: M1.4.
- 2026-11-12 — **M1.4 MERGED** (PyAutoMind#558, PyAutoBrain#607; record `complete/2026/11/merge-actor-audit.md`); AUTONOMY "Merge actor and random audit — 2026-11-12". Next: M1.3 (premise check + Lane backfill, slices 1–2).
- 2026-11-12 — **Block gate (human): M1.3 slices 1–2 + Heart side lane MERGED** (PyAutoMind#559, PyAutoBrain#609, PyAutoHeart#339); Lane backfill applied; 30 historical glance rows re-marked `human-/prm` (count 63; `fixed-model-json` stays counted). **M1.6 channel ruled: GitHub @mention on the shift digest issue.** Next: M1.5, then M1.6 (both PyAutoBrain batch).
- 2026-11-12 — **M1.5 + M1.6 MERGED** (PyAutoMind#560, PyAutoBrain#612). **All six M1 tasks are merged.** M1 exit test remaining: one shadow shift whose digest and ledger row agree with GitHub and the workers (timing is the human's; needs the watcher timer). Side lane open: nightly outcome record.
- 2026-11-12 — **M1 GATE (human, one sitting):** M2 rulings taken — M2.1 scope + 6 h feed age (STALE never passes); M2.2 staged rulesets, status checks, `--auto` notify/glance; M2.3 fail closed unattended/cloud + keep a validated queue.md; M2.4 rehearsed SHAs; M2.5 split safety rules + memory budget (human applies); quarantine bounded (7 d, ≤3, bug task, YELLOW). M1 exit test: shadow brief `batches/2026-11-13-am.md` landed for the human to run. Next: M2 builds (M2.1 feed-age slice first), doctrine records dated 2026-11-12.
- 2026-11-12 (evening) — **M2 builds**: Heart#340, Brain#614 (+ Mind), Hands#337 built and independently reviewed (every one had must-fix findings, all fixed); M2.2 runbook and M2.5 draft ready for the human. **Merge plan:** one gate after the 11-13 shadow shift; order Mind#614-half → Hands#337 + Brain#614 (callers) → Heart#340. Open decision for the gate: unpolled repos (profiling/inference/assistants) are STALE under the scoped gate (~1/3 of past ships).
- 2026-11-12 (night) — **M2 set READY, held for the gate after the 11-13 shadow shift.** All reviews clean: Heart#340 `feature/heart-dev-scope` (head 1f6829f; scoped dev verdict, per-declared-workflow CI, 6 h age, STALE never passes, rehearsal ancestry); Brain#614 `feature/lane-fail-closed` (head 87c8658; M2.3 + AUTONOMY "M2 rulings — 2026-11-12" + scoped gate callers + nightly/manual-door rehearsal run id + scoped close-out); Mind `feature/lane-fail-closed` (head 7e4f96d22); Hands#337 `feature/release-rehearsed-shas` (head 14ee4e0). Merge order in one sitting: Mind → Hands → Brain → Heart, then pull canonical Heart/Brain. Gate decisions: (1) unpolled repos (profiling/inference/assistants) STALE under the scoped gate (~1/3 of past ships park) — poll them or rule them out of Heart scope; (2) queue.md is empty after M2.3 → unattended backlog dips stop until the human writes the first ranked list. Follow-ups: `draft/maintenance/pyautobrain/m2_build_followups.md`.
- 2026-11-13 — **M1 COMPLETE** (shadow-shift exit test passed). **M2 gate (human):** override + merge of the M2 set; queue.md first list applied; unpolled repos → not Heart-gated with a PR-check guard. **M2.1, M2.3, M2.4 MERGED** (PyAutoMind#564, PyAutoHands#339, PyAutoBrain#620, PyAutoHeart#342), canonical Brain/Heart/Hands/Mind fast-forwarded. Next: quarantine build + unpolled-repo guard; human acts M2.2/M2.5.
- 2026-11-13 — **M2 finish built + reviewed CLEAN, held for the human gate**: branch `feature/m2-finish` (Heart d6f0766/c704320/95b7418, Brain 07fbe98, Hands af9e378/9e17e20/e5e8e52). Heart#343 not-Heart-gated list + merge guard (≥1 completed check, all green; replay parked share 36.9% → 4.7%); Heart#344 Stage 3 one retry (FAILED only, output of the attempt cleaned, flaky shown) + quarantine (bug ref, ≤7 d, ≤3, YELLOW; a rehearsal that skipped a script whose entry is gone reads RED). REL-3 re-checked: holds. Gate questions: may a quarantine-only YELLOW let the nightly ship; retry timeouts too?
- 2026-11-13 — **M2 finish MERGED** (PyAutoHands#340, PyAutoHeart#345, PyAutoBrain#621) — the **first ship through the scoped gate: dev-ship GREEN, no RED override**. Human rulings: quarantine-only YELLOW may ship the nightly (drafted, judge); no timeout retry. M2 now waits only on the human acts M2.2/M2.5.
- 2026-11-13 — **Human feedback after reading the review end to end:** wants the priority input on the Mind dashboard (priority ticks + a written Goals box) rather than queue.md in the repo; live feedback on a running shift (Claude window + dashboard) with the ability to edit it; a shift-owned lane keeping Heart green without eager releases; all of REL-1…15 worth doing. Lane coverage now 296/296 drafts (remaining backfill applied). Intake: REL map (`Science/scratch/intake_2026-11-13/REL_map.md`: shipped REL-1/2/4; partly REL-3/5/10/15; M4.6 REL-6; new REL-7/8/9/11/14; preserve REL-12/13) and 8 new drafts — live_shift_feedback_and_steering, dashboard_priority_and_goals_input, shift_keeps_heart_green_lane (judge, before/with M3), plus verdict_history_and_cause_classes, organ_workflow_red_self_clears, post_release_tail_unattended, release_window_after_rehearsed_shas, release_verdict_state_off_the_laptop.
- 2026-11-13 — **Human rulings:** (1) live shift view APPROVED as drafted — one edited status comment per shift, `/pause` `/drop <task>` `/stop` comment commands read each tick, `/batch watch` for a Claude window, dashboard shows the same; the AUTONOMY watcher network-surface amendment for this is authorized; (2) dashboard priority/goals input: issue forms REJECTED as clunky — must be one action in the page (re-design: in-page write vs Artifact); (3) order before M3.1: live view → dashboard input → keep-Heart-green lane. Next: build the live view.
- 2026-11-13 — **Human chose dashboard Option 1** (editable Pages dashboard: ★ per task + Goals box, writes queue.md/goals.md via a per-device fine-grained token, CI validates/reverts). Build 2 after build 1 (same repos).
- 2026-11-13 — **Pre-M3 build 1 MERGED: live shift view + steering** (PyAutoMind#566, PyAutoBrain#623; record `complete/2026/11/live-shift-view.md`); Heart dev-ship GREEN, no override. Next: build 2, the editable dashboard (design B, PyAutoMind#565).
- 2026-11-13 — **Pre-M3 build 2 MERGED: editable dashboard, design C** (PyAutoMind#567, PyAutoBrain#624; record `complete/2026/11/dashboard-input.md`); human chose C after review showed B (Actions token) unsafe; 4 Mind workflows hardened + injection lint; inert until the human's one-time setup. Next: build 3, the keep-Heart-green lane.
- 2026-11-13 — **Pre-M3 build 3 MERGED: keep-Heart-green lane** (PyAutoMind#568, PyAutoBrain#626; record `complete/2026/11/heart-green-lane.md`). **All three pre-M3 builds done** (live view #623, editable dashboard #624/#567, Heart-green lane #626). Next: M3.1 design + brief; human acts before it: watcher bot token + `mention_login`, dashboard one-time setup, and (recommended) the old-branch secrets fix.
- 2026-11-13 — `shift_watcher.mention_login` set (PyAutoBrain#627, human-asked; tests made hermetic). M3.1 prep (brief design + fake dry-run) running; **M4 track started alongside M3**: M4.6 one CI-verdict script (re-check first).
- 2026-11-13 (night) — **Session paused by the human. Resume here:**
  1. **M4.6 ci-verdict** (PyAutoBrain#628): built, commit `9ddd9f3` on `feature/ci-verdict` in `~/Code/PyAutoLabs-wt/ci-verdict` (NOT pushed); re-check posted on #628 (FB-4 partly, FB-5/REL-6/FLOW-3 hold). Independent review was running at pause — re-run it if no verdict is recorded, then the merge gate (glance; Heart dev-ship gate). Follow-ups: point the batch collector (`_batch.py:1068/1149/1225`) at `ci_verdict.judge`; the dependants'-tests half filed as `draft/feature/pyautobrain/dependants_tests_after_library_merge.md`.
  2. **M3.1 prep**: brief design + path plan + fake-worker dry run + human checklist were being written to `Science/scratch/m3_1_prep/` at pause — read `brief_draft.md`, `path_plan.md`, `dryrun.md`, `human_checklist.md`; if incomplete, re-run.
  3. **Human acts pending**: watcher bot identity (`PYAUTO_SHIFT_GH_TOKEN`, or the `pyautolabs-bot` App key if on the laptop); dashboard one-time setup (`policy/github_tokens.md`); old-branch secrets fix (`draft/maintenance/pyautomind/old_branch_workflow_secret_exposure.md`); M2.5 home rules (`Science/scratch/ecosystem_review_2026-11/m2_5_home_rules/`); Heart/Hands rulesets after their board commits move to the bot token (m2_build_followups item 12); the M3.1 timing.
  4. Then: M4.2 cloud worker bundle (draft `draft/feature/pyautobrain/cloud_worker_bundle_and_profile.md`), M4.7, M4.4, M4.5; queue.md drives shift workload.
- 2026-11-13 (night, after pause) — **M4.6 independent review: CLEAN** (no must-fix; live checks: re-run attempts, fork PR, failed-run-with-zero-jobs → RED, commit statuses). Ready to ship next session: push `feature/ci-verdict` (9ddd9f3), PR, merge on green (glance; Heart dev-ship gate). Follow-ups for a draft: pin `gh pr merge --match-head-commit <sha>` in /prm; zero checks right after a push → PENDING not RED; add job log URLs to rows; `has_hooks` treated as clean; point the batch collector at `judge`.
- 2026-11-14 — **Human decision:** the watcher posts as its own minimal GitHub App `pyautolabs-watcher` (Issues r/w on PyAutoMind only), not `pyautolabs-bot` (ruleset bypass + org push). Human creating it; Brain#630 adds App-token minting. M4.6 PR open (Brain#629). M3.1 prep resumed. First seeded audit drawn: seed 20261114, 13 of 63, due 2026-11-21.
- 2026-11-14 — **M4.6 part 1 MERGED** (PyAutoBrain#629; also fixed a Brain time-bomb test that turned main red at 01:30Z). **Watcher App `pyautolabs-watcher` created by the human and verified read-only** (Issues write + metadata only, selected repos; minted + read #561). Brain#630 (App-token minting) built, in review.
- 2026-11-14 — **Watcher App identity MERGED** (PyAutoBrain#631; record `complete/2026/11/watcher-app-identity.md`): shifts now post as `pyautolabs-watcher[bot]` (minimal App, human-created, key in Bitwarden); @mentions will notify the human; steering on (`mention_login` set). **M3.1's blocking prerequisite is cleared.** Remaining before M3.1: the brief + checklist (prep agent resumed) and the human's choice of time.
- 2026-11-14 — **M3.1 prep done** (`Science/scratch/m3_1_prep/`: brief_draft, path_plan, dryrun, human_checklist). The dry run (real tick code, fake claude/gh) found **B1** (re-dispatch jams the Mind writer — blocker), **F1** (close-out running at review-at → unattended merge not counted), **F2** (a verdict `.done` triggers a push), **F3** (refusal noise), **F4** (shift B can re-pick A's tasks from stale canonical draft/). **Human rulings:** fix all as one task before M3.1; **F5 — close-outs may exceed the token budget but count against it, show in the digest, and stop starting at 1.5× the budget** (AUTONOMY edit authorized). Shadow shift 2026-11-13-am review-minutes-actual = 10 (human).
- 2026-11-14 — **`claude stop` probe (human):** a stopped `--bg` session reads `state: "stopped"` in `claude agents --json --all` → the watcher treats it as ended → hand-kill re-dispatches once (M3.1 path 3 works as designed). Human read the M3.1 prep docs: fine at a high level; next is the human's choice of D (shift A dispatch time).
- 2026-11-14 — **M3.1 timing (human): shift A dispatched Monday 2026-11-16 09:30 UK (09:30Z)**; B follows at D+3:15. Human asked whether a 5.5 h shift is too big a jump given the new code; lead proposed (not adopted yet) a ~90 min warm-up live shift today/tomorrow (2 workers, merge-cap 1, minimal hand acts) before Monday — awaiting the human's word.
- 2026-11-14 — **M3.1 dry-run blockers MERGED** (PyAutoBrain#633; record `complete/2026/11/m31-blockers.md`). All active dev work landed; warm-up brief ready (`Science/scratch/m3_1_prep/warmup/`); integration dry run of the warm-up brief against merged main started. Next: the human's go/no-go for the ~90 min warm-up live shift today.
- 2026-11-14 — **Warm-up live shift PASSED** (`batches/2026-11-14-pm.md`, PyAutoMind#569, 12:25–13:55Z): two real workers; one unattended close-out merge (autofit_workspace#185, stage-2 row, pilot row `actor: unattended-watcher`); PyAutoHeart#347 refused on red CI (worker hard-coded a repo name; tenant firewall) and left for `/prm`; status comment posted and edited by the App; `/pause` (13:33Z) and `/resume` (13:36Z) each acknowledged within one tick; 568 626 of 600 000 tokens. **Human review: 5 min** (on a phone) — "pretty good"; digest links land on Mind (and 404) instead of the work; wording a bit wordy. Findings filed as `draft/bug/pyautobrain/warmup_shift_findings.md` (items 1–3 before shift A). Next: build that, swap the shipped task out of brief A, land the A/B briefs.
- 2026-11-14 — **M3.4 added (human):** chat cockpit — the watcher stays the engine; a Claude chat attaches to a per-shift event stream, posts plain updates and turns plain-word requests into the existing steering commands (+ `/add`, `/cap`). Needs the human's carve-out to `end_at_deliverable` for a watch bounded by the shift. Draft `draft/feature/pyautobrain/shift_chat_cockpit.md`. Order: after the M3.1 shifts tonight (2 h + 1.5 h, being prepared; run without the cockpit), before M5 scaling. Also filed: warm-up findings build PyAutoBrain#634 (in build); Heart#347 firewall fix pushed (cf94aca).
- 2026-11-14 — **Warm-up findings MERGED** (PyAutoBrain#635; record `complete/2026/11/warmup-shift-findings.md`): PR-first links, plain outcome-first wording, daemon out of the watcher unit (`systemd-run --scope`), organ firewall pre-push, close-out queue retire, N1. Follow-ups shipped 2026-12-20, PyAutoBrain#865 (record `complete/2026/12/closeout-cleanup-followups.md`). **PyAutoHeart#347 merged in-turn** after a lead firewall fix (record `complete/2026/11/unit-trend-followups.md`, merged-after-substantive-change). Tonight's M3.1 (human, 2026-11-14): A = 2 h (`2026-11-14-pm2`), B = 1.5 h (`-pm3`), simple real queue work, dry run GO (`Science/scratch/m3_1_prep/tonight/`); re-run on merged main, then land briefs once the human picks D.
- 2026-11-14 — **M3.1 live (human: start now)**: shift A `batches/2026-11-14-pm2.md` 17:35–19:35Z (PyAutoMind#570), shift B `batches/2026-11-14-pm3.md` 19:50–21:20Z (PyAutoMind#571), on Brain 7be8e94. Both briefs `brief --check` OK, all four named premises ok, Heart dev-ship GREEN for the touched repos. Human acts: run `tonight/setup_units.sh`; say "kill" ~18:05Z; A's review-minutes at 19:35Z.
- 2026-11-14 — **M3.5 added (human):** questions inbox. Parked questions wait in one list that the human works through in bulk, usually after the run; notifications are FYI only. Built with or just before M3.4, whose cockpit answers from the same inbox. Shift A so far: PyAutoLens#861 merged unattended (first library); kill seen as crashed, but no re-dispatch because max-sessions 4 was used by an early backlog dip (`cluster_regime_narrative`, not in queue.md); kill test moved to shift B; brief B narrowed to exclude organ drafts.
- 2026-11-14 — **M3.1 shifts RAN** (A `2026-11-14-pm2` #570, B `2026-11-14-pm3` #571, Brain 7be8e94). Seen live: unattended library merge PyAutoLens#861 (stage-2 rows now 2 of 10: #185, #861), kill→re-dispatch (B), backlog dips, question @mentions, /drop, back to back with no re-pick. **Not seen live:** merge-cap refusal (B's PyAutoGalaxy#716/PyAutoLens#863 refused earlier on decision-taken, #863 also a Witness clause) and token-cap spawn refusal (session cap bound first). A review-minutes 5; **B review-minutes not yet given** (the next brief is refused until they are). Findings 1–8 in `draft/bug/pyautobrain/m31_live_shift_findings.md` (re-dispatch session reserve, killed-shows-Not-started, parked stays pickable, repo claims across shifts, calibration-gate lag, dips beyond queue = human ruling, organ excludes by rule, token reservation). **Resume tomorrow:** (1) B's review-minutes; (2) human runs `Science/scratch/m3_1_prep/tonight/teardown_units.sh`; (3) human after-run pile: answer autolens_workspace#669/#670 (#672 waits on the autolens_workspace claim), /prm PyAutoGalaxy#716, PyAutoLens#863, autolens_workspace#671; (4) the ruling on item 6; (5) M3.1 gate: decide if merge-cap + token-cap refusals need one more short shift or can be accepted on dry-run evidence; then build the findings and move to M3.2 (shifts to 10 stage-2 rows), with M3.4/M3.5 queued.
- 2026-11-16 — **M3.1 CLOSED (human).** The merge-cap and token-cap refusals are accepted on their offline tests and the dry run. M3.2 shifts use tighter caps so both are seen live. **Human ruling: backlog reach.** A shift takes the queue first, then only `Difficulty: small` single-repo backlog tasks. Anything bigger must be queued by the human. This is findings item 6; the planner change and an AUTONOMY sentence recording it go in the findings build (authorized). Shift B review-minutes 5. PyAutoGalaxy#716 and PyAutoLens#863 merged on the human's command (record `complete/2026/11/plot-rst-missing-exports.md`). autolens_workspace#671 postponed by the human. #672 authorized to coordinate alongside it and now running in-session. Human asked to do the optional acts too: audit sheet, dashboard setup, old-branch secrets, Heart/Hands rulesets.
- 2026-11-16 — **M3.1 findings MERGED** (PyAutoBrain#638; record `complete/2026/11/m31-live-shift-findings.md`): the 9 findings plus close-out clean-up items 1–2; backlog-reach ruling in AUTONOMY. Also today: #672 docs merged (autolens_workspace#675, merged by the lead); three-autos complete (PyAutoFit#1776), so the PyAutoFit claim is released; **M2.2 rulesets now on all 14 repos** (Heart/Hands board commits push as the bot App: PyAutoHeart#350, PyAutoHands#342; Heart's first bot board commit landed under the ruleset); **old-branch secrets:** `mind-main` environment + PyAutoMind#573 merged, the human set both env secrets (new App key; spawn_drift dry run minted inside the env); 193 merged pre-hardening Mind branches pruned (bundle backup in `Science/scratch/mind_branch_prune_2026-11-16/`); 50 unmerged ones await the human's (a) delete / (b) merge-main choice; human step 2 (remove the repo/org copies) pending. Audit sheet ready (14 rows, `Science/scratch/autonomy_audit_2026-11-21/`). Dashboard: label + HUMAN_LOGIN set; the machine account is the human's. **Next:** M3.2 shifts (10 stage-2 rows; 2 so far) on the fixed watcher, with tight caps so the merge-cap and token-cap refusals are seen live; M3.4/M3.5 builds.
- 2026-11-16 — **Seeded audit done (human, seed 20261114, 14 rows):** 13 merged-unchanged, row 08 `latent-profile-declarations` (PyAutoGalaxy#656) → merged-after-substantive-change. **RULED (human, option b): `glance` kept, narrowed:** adding or renaming a public library name is a human `/prm` (AUTONOMY.md "Public-name narrowing of `glance` — 2026-11-16", PyAutoBrain#639 merged). Enforcement build: `draft/feature/pyautobrain/glance_public_name_check.md` (next, before M3.2 shifts). Rename follow-up (judge): `draft/refactor/autogalaxy/convert_latent_prefix_naming.md`. Old-branch secrets task COMPLETE (env-only secrets, new App key, old key deleted, Mind heads 32 with 0 unsafe).
- 2026-11-16 — **Human ruling: the queue is maintained by chat only.** The design C dashboard input path (issue per tap, machine-account PAT) is overkill and is being removed. The dashboard becomes read-only, with ★ and rank on queued tasks and a copy-prompt button per task, and a `/queue` chat skill takes a pasted prompt as "add to queue", never start dev (PyAutoBrain#640, in build). The `dashboard-input` label and the `HUMAN_LOGIN` variable are deleted. Queue edits fold into the M3.4 cockpit.
- 2026-11-16 — **Human: M3.4/M3.5 decisions H1–H11 "all recommended"** (`Science/scratch/m3_4_m3_5_design/HUMAN.md`), including the H1 doctrine carve-out for a bounded cockpit watch, H3 Monitor/Bash GitHub-poll guard, H5 `/kill` as a watcher verb, and the watcher-network amendment (DESIGN §3.3). Builds A (engine), B (inbox) and C (doctrine, hook, `/cockpit`) start now. Also merged today: queue-by-chat (PyAutoBrain#643, PyAutoMind#574; `/queue` installed by the human), the public-name check (PyAutoBrain#642, watcher-deterministic, network amendment human-approved), and the `_dict_from` rename (PyAutoGalaxy#718, human /prm).
- 2026-11-17 — **RESUME POINT. Shift 2026-11-16-pm reviewed** (record `batches/2026-11-16-pm.md`: `reviewed-at` 19:54Z, `review-minutes-actual: 20`; 8 workers, 2 merged in-shift, 0 unattended `glance` merges, so M3.2 is still 2 of 10 rows). **Human rulings R1–R5:** R1 a Heart RED of report-only reasons on no touched repo needs no ack (M3.6h); R2 no dispatch onto a repo another active task claims, counted in the digest (M3.6b); R3 the bug cap does not stop a `notify` self-merge under `--auto`, and it counts against `merge-cap` (M3.6e); R4 M3.3 is the two sheets; R5 option (a), the per-epic limit is for `Phase:` tasks only, order by `Blocked-by:`, every named task not started listed with its reason (M3.6b). **M3.6a–h and M3.3 filed** (state table rows); phases 14 and 15 added, phase 7 split 7a/7b, order after the gate set (Programme, "Order after the M3 gate"). **Next:** build M3.6a, M3.6d, M3.6e first (in parallel), then M3.6b then M3.6c, then M3.3 slice 1; then the M3.2 shift. **Human supply acts pending:** the witness sitting (`witness_backfill_scan.md`, 115 drafts); release the PyAutoArray and PyAutoFit claims (152 drafts). **Open loose ends:** PyAutoGalaxy#720 green and unreviewed; PyAutoMind#579 open; Q3 (PyAutoFit#1777) answered, waiting for a shift.
- 2026-11-17 — **M3.6a, M3.6d, M3.6e built (Opus 5.5, in chat), six PRs open, CI green, awaiting the human's /prm.** M3.6a PyAutoBrain#664 + PyAutoMind#582 (#659); M3.6d PyAutoBrain#663 + PyAutoMind#581 (#660); M3.6e PyAutoBrain#665 + PyAutoMind#583 (#661). Each task needed a Mind PR as well (human approved; M3.6e `Repos:` gained PyAutoMind and its witness glob was fixed). Built in parallel, test-first, each reviewed by Fable 5.2 (FINDINGS → fixed → CLEAN; review caught a merge-slot key collision and a wrong-row delete in `lifecycle.py close`). Human approved: the parallel repo claims (alongside community-close-due), the two M3.6a doctrine amendments, the wider R3 reading (the watcher closes out `notify` on `glance` terms), and the **Heart RED dev override for all three** (RED reason "PyAutoMind: Tenant Firewall Gate failure on main": generated-hook drift from PyAutoMind#575, not touched here). **Merge order for /prm:** PyAutoMind#581, PyAutoBrain#663, then #582/#664, then #583/#665. #665 will need a one-line rebase after #664 (both add an import in `_orchestrator.py`: keep both). Trial merge of all three: Mind suite 1045 passed; Brain only layout-dependent failures that also fail on main. On PyAutoMind#581 and #583 a `drift` leg shows `skipping` (the PRs do not touch `active.md`); /prm judges it. No shift runs until all three merge. **Follow-ups (not filed):** the Mind firewall hook drift (the RED); `review --task <name>` exits 4 "could not resolve any repo checkout" for worktree tasks (reviewers used `--repo`); `test_grouped_organ_consumers` fails under activate.sh's `PYAUTO_MIND`; cockpit `batch watch --stream` still reads `PYAUTO_SHIFT_BRIEF`; the abandoned-slot line reaches only the journal; a queued Mind op that keeps failing keeps late leases alive up to the 24 h catch-up cap; a pending closing group can wait forever on a held sibling that never becomes valid (not reachable from the CLI); the `notify`-without-Witness close-out refusal is template text only; "fetch first" missing from the batch skill pointer. **Next:** /prm the six PRs, then M3.6b then M3.6c, then M3.3 slice 1; then the M3.2 shift. The shared Mind checkout holds another session's uncommitted `batches/2026-11-16-pm.md` cap edit (left alone).
- 2026-11-17 — **M3.6a, M3.6d, M3.6e MERGED (human /prm)**, all six PRs, CI green on merged heads: PyAutoMind#581 + PyAutoBrain#663 (M3.6d, shadow row merged-unchanged, stage 2), PyAutoMind#583 + PyAutoBrain#665 (M3.6e), PyAutoMind#582 + PyAutoBrain#664 (M3.6a; #582's cancelled Spawn Drift check re-run on the human's word; #664 took main to keep both `_login` and `_merge_slots` imports, full Brain suite 2263 passed). Issues #659/#660/#661 closed; records `complete/2026/11/shift-{launch-preflight,ledger-edit-op,notify-merge-cap}.md`. The launch, writer and merge-counting fixes are on main, so a shift may run again once the laptop watcher's Brain checkout is pulled. **Next:** M3.6b then M3.6c, then M3.3 slice 1; then the M3.2 shift. Follow-ups as in the line above.
- 2026-11-17 — **Heart firewall RED cleared, M3.6b MERGED (Opus 5.5, mobile, human /prm).** Task 0: the PyAutoMind Tenant Firewall Gate RED (run 43881901227) was half stale — the propagator had pushed the hooks a minute after the gate ran — and half real: the generated end-at-deliverable AGENTS.md block, which the propagator never writes. Regenerated in Brain, Heart, Hands and Cortex (PyAutoBrain#666, PyAutoHeart#351, PyAutoHands#343, PyAutoCortex#94; PyAutoMind#584); gate re-dispatched on main, green (run 44151670657). M3.6b: PyAutoBrain#668 (#667) — R5 phase-only epic limit, a reason for every named task not started at `brief --check` and in the digest, R2 (a coordination line frees a repo only for the task it names), no-`Witness:` dip skip, `brief --new` scoped default, organ rule for named tasks at `--check`; four Fable 5.2 review rounds; first CI red on the tenant firewall (instance names in organ code), fixed. Filed: `shift_launch_from_phone.md` (overlaps M4.3). **Follow-ups (not filed):** ~45 repos still carry the old deliverable block (wave, or let the propagator carry it: human's call); firewall gate and propagator race on a hook push; `Blocked-by:` never clears; queued `judge` tasks fall outside the `brief --new` default; spawn-gate reasons not in the digest; run the firewall check locally before Brain pushes. **Next:** M3.6c, then M3.3 slice 1; then the M3.2 shift.
- 2026-11-17 — **M3.6c MERGED (Opus 5.5, mobile, human /prm):** PyAutoBrain#670 (#669) — carry-over of the last shift's late `glance`/`notify` PRs at the first tick (open PRs only; never dropped or question-parked), in-shift restart on an answer with > 30 min left (release held until spawn; bounded fetch, network-surface amendment human-approved), `first: glance` (spawn order), session cap from the token budget. Two Fable 5.2 review rounds, both FINDINGS, fixed (one high each). M3.6a–e are on main. **Next:** M3.3 slice 1 (the readiness pass), then the M3.2 shift.
- 2026-11-18 — **M3.3 slice 1 and worker effort: PRs open (Opus 5.5, laptop).** The watcher's Brain checkout was pulled to `07db03a` (M3.6a–e). M3.3 slice 1 (PyAutoBrain#671): PyAutoMind#585 (the `ruling` inbox kind; merge first) and PyAutoBrain#674 (`batch ready`, run at shift end; the digest ends "The next shift needs N rulings from you."). Witness red on main, then 26 tests green; Fable 5.2 review round 1 FINDINGS (M1–M4, L2–L4, L6), fixed; round 2 CLEAN. A dry run on the real queue finds 7 rulings (likelihood-lifecycle p4 `unattended` ×2 and `claimed`; hpc-campaign `no-next-phase`; results-library p5 `claimed`, `unattended` and `human-required`), held back until Mind#585 merges. Human ruling: spawned workers and close-outs run Opus 5.5 at medium effort; PyAutoBrain#673 (#672), live `claude --bg --effort medium` spawn passed, Fable review three lows fixed. PyAutoBrain#674's commit says `Closes #671`: keep the prompt active for slice 2. **Open for the human:** L1 (an answered ruling is re-filed every shift end while its gate holds), L5 (shadow shifts file rulings too). **Follow-ups (not filed):** a campaign map with no `Epic:` header is graded as a prompt; a working-tree-only draft gets the advice "rerun after a pull". **Next:** /prm Mind#585, then Brain#674 and #673; pull the watcher's Brain checkout; clear the 7 rulings with /questions; then the M3.2 shift.
- 2026-11-18 — **M3.3 slice 1 and worker effort MERGED (human /prm, Opus 5.5, laptop).** PyAutoMind#585, PyAutoBrain#673 and PyAutoBrain#674, all CI green; #674 gained the human's L1 ruling (a gate ruled on once, in any state, stays quiet) before merge; L5 kept (shadow shifts file rulings). Records `complete/2026/11/{shift-readiness-pass,worker-model-effort}.md`; slice 2 re-filed as `draft/feature/pyautobrain/shift_decisions_sheet.md`. **Next:** pull the watcher's Brain checkout, file the readiness rulings, the human clears them with /questions, then the M3.2 shift.
- 2026-11-19 — **M3.7 Shift speed filed (Fable 5.2, laptop chat).** From the speed review of shifts 2026-11-18-pm, -pm2 and 2026-11-19-am: 176 of 314 worker-minutes were the serial smoke, which failed nothing; real work is 10 to 16 minutes per task. Human rulings S1 to S7 ("approved, all rulings yes"; section "M3.7 Shift speed"). Five drafts filed, M3.7a to M3.7e (state table). `workspace-smoke.yml` dispatched by hand at 12:09Z (PyAutoHeart run 44521331980) to cover the library PRs merged since the 2026-11-16 run. **Next:** build M3.7a, then b, then c, with M3.7d in parallel, then M3.7e; the human's `/prm` on each; pull the canonical Brain and Heart checkouts when no shift is live.
- 2026-11-19 — **M3.7a and M3.7d built, PRs open (Opus 5.5 workers at medium effort, reviewed by Fable 5.2), awaiting the human's /prm.** M3.7a PyAutoBrain#687 (#686): rulings S1 and S3 in AUTONOMY.md "Shift speed — 2026-11-19", worker template and `ship_library`; review round 1 FINDINGS (leg 5 kept for batch launches outside a shift; the Heart leg stated as unchanged), fixed, then a CI red on the skill line budget, fixed. M3.7d PyAutoHeart#355 (#354): nightly Workspace Smoke with a SHA gate that skips when no `main` moved, a SHA record per run, smoke runs pinned to the gate's SHAs, a full sweep at least every 7 days; review round 1 FINDINGS, fixed: pinned runs moved to their own entry `workspace-smoke-pinned.yml` (witness amended), a red latest run is swept again, `test_run` reads only runs on `main`, a `force` input. Witness items 2 to 4 of M3.7d need a run on `main` after merge. **Next:** /prm #687, then build M3.7b, then M3.7c; /prm #355; M3.7e last; pull the canonical Brain and Heart checkouts when no shift is live.
- 2026-11-19 — **M3.7a and M3.7d MERGED (human /prm; Opus 5.5 close-out for Fable 5.2).** M3.7a PyAutoBrain#687 (66ae0cf37; record `complete/2026/11/shift-speed-worker-chat-loop.md`) and M3.7d PyAutoHeart#355 (8ab527dfd; record `complete/2026/11/workspace-smoke-nightly.md`); issues #686 and #354 closed. M3.7d's witness items 2 (a skipped night), 3 (a pinned dispatch) and 4 (the SHA record on a real run) stay outstanding until runs on `main`. M3.7e's `Blocked-by:` on M3.7d removed. **Next:** M3.7b, then M3.7c, then M3.7e; pull the canonical Brain and Heart checkouts only when no shift is live.
- 2026-11-19 — **M3.7b built, PR open (Opus 5.5 session, Opus 5.5 worker at medium effort), awaiting the human's /prm.** PyAutoBrain#689 (#688): rulings S2, S5, S6 and the human's plan decisions A (the close-out takes its own merge slot just before merging; the watcher only checks the cap has room) and B (network-surface amendment: changed-file lists of a waiting library PR and the earlier shift PRs merged ahead of it, once per PR per shift). Tests first (21 of 27 new tests failed on main); full suite 2452 passed. Independent review round 1 FINDINGS (CI wait could pass review-at; unreadable file list re-read; take outside a shift exited 0; `--until` vs tool timeout; merge not pinned to the witnessed head), all fixed; round 2 CLEAN. **Next:** /prm #689, then build M3.7c, then M3.7e; pull the canonical Brain and Heart checkouts only when no shift is live.
- 2026-11-19 — **M3.7b MERGED (human /prm; Opus 5.5 close-out).** PyAutoBrain#689 (1a120cbc1; record `complete/2026/11/shift-speed-closeout-at-pr-open.md`); issue #688 closed. Not yet deployed: the canonical Brain checkout still lacks #687 and #689. **Next:** M3.7c, then M3.7e; pull the canonical Brain and Heart checkouts only when no shift is live.
- 2026-11-19 — **M3.7c built, PR open (Opus 5.5 session, Opus 5.5 worker at medium effort), awaiting the human's /prm.** PyAutoBrain#691 (#690): ruling S7, 60 s tick, a kick-file path unit (decision 1), early shift close (paused shifts never close early, decision 2; a park on a question does not hold the shift open, decision 3), digest lines for merges that waited behind a /prm-bound PR. Full suite 2484 passed. Independent review round 1 FINDINGS (failed steering/Mind reads let the shift close; systemd start limit; unbounded label reads; carried merged PR misreported; missing guard tests), round 2 FINDINGS (label refusal after 2 minutes), all fixed. Deploy (human, no shift live): copy the three units, daemon-reload, restart the timer, enable the path unit. **Next:** /prm #691, then M3.7e.
- 2026-11-19 — **M3.7c MERGED (human /prm; Opus 5.5 close-out).** PyAutoBrain#691 (1f51de13e; record `complete/2026/11/shift-speed-watcher-latency.md`); issue #690 closed. Not yet deployed: the canonical Brain checkout lacks #687, #689 and #691, and the new path unit is not installed. **Next:** M3.7e; pull the canonical Brain and Heart checkouts and install the units only when no shift is live.
- 2026-11-19 — **M3.7e built, PR open (Opus 5.5 session, Opus 5.5 worker at medium effort), awaiting the human's /prm.** PyAutoBrain#693 (#692): ruling S4; human decisions `/clear-sweep` (new steer command), the dispatch under the human's `gh` login (b), artifact downloads and compare reads approved. Full suite 2520 passed. Independent review round 1 FINDINGS (fail-open gaps, 6 low), round 2 FINDINGS (unknown state refused too early; now a wait), round 3 CLEAN; two low follow-ups listed in the PR. **Next:** /prm #693; then deploy when no shift is live: pull the canonical Brain and Heart checkouts, install the M3.7c units.
- 2026-11-19 — **M3.7e MERGED; M3.7 complete (human /prm; Opus 5.5 close-out).** PyAutoBrain#693 (730d06548; record `complete/2026/11/shift-end-cloud-sweep.md`); issue #692 closed. M3.7a to M3.7e all merged. Deploy (canonical Brain/Heart/Mind pull, M3.7c units) per the human's go when no shift is live. **Next:** run M3.7 in a shift; then decide the later items (two workers on one library, `/ci_speedup` for PyAutoFit CI); low follow-ups from M3.7e review (`fail_since` across shifts, the digest's per-PR sweep-wait row).
- 2026-11-19 — **Before the next shift (Opus 5.5 session).** Deployed: canonical Brain at 730d065 (M3.7a–e), Heart current with #355, Mind pulled; the M3.7c systemd units are the human's to install. M3.7d witness items 2–4 observed on `main` (record amended). The first sweep went red on a `group/slam.py` test-mode flake; its re-run passed (bug draft `draft/bug/autolens_workspace/group_slam_sigma_upper_zero_flake.md`). M3.7e follow-ups built: PyAutoBrain#695 (#694), awaiting /prm. Filed: `draft/feature/pyautobrain/two_workers_one_library_disjoint_files.md` (decide after a shift), `draft/maintenance/ci/pyautofit_ci_speedup.md` (with a read-only survey). Two stale Heart drafts re-scoped for the nightly sweep.
- 2026-11-24 — **Review of shifts 2026-11-18-pm to 2026-11-24-am; route to the M3 gate (Opus 5.5 session).** Ten shifts ran cleanly (review 1 to 15 min each, no hand recovery; seeded audit 2026-11-16 13 of 14 merged-unchanged), but the stage-2 count is 4 of 10: since 2026-11-19-pm every brief set `merge-cap: 0`, and before that most `glance` PRs were refused for `decision-taken`. The carried-over-MERGED refusal noise was fixed 2026-11-22 (Brain c4e39e9). **Human decisions:** build the digest review table first (PyAutoBrain#718, numbered rows approved; folds M3.3 slice 2 item 1), then route A, one gate shift with unattended merges on. Filed: `draft/bug/pyautobrain/shift_closes_early_with_held_tasks_unstarted.md` (2026-11-24-am closed 08:34Z with two held tasks unstarted). Phase 14 planning (plan only, no build) may start alongside the gate shift. **Next:** /prm #718; gate-shift brief; Phase 14 plan.
- 2026-11-26/27 — **Gate shift 2026-11-26-pm and short shift 2026-11-26-pm2; joint review 2026-11-27 (Opus 5.5 session).** pm (7 tasks, merge-cap 7, PyAutoMind#609) made 3 unattended `glance` merges (PyAutoLens#900, PyAutoCTI#134, euclid#144), so stage 2 stands at **7 of 10**. The human read all three as ok. It closed early at 20:56Z, with 4 PRs going to /prm (3 `decision-taken`, 1 skipped smoke leg) and 1 judge. pm2 (7 tasks, merge-cap 4, PyAutoMind#610) made 0 unattended merges: 2 PRs `decision-taken`, 3 parked questions, 1 obsolete premise (xp_sum, retired), 1 deferred (ep_moments). Review: 10 minutes for both shifts in one sitting. All 7 PRs were merged unchanged at /prm, Q39–41 were answered, and the group_los_halos and group_subhalo_sensitivity tasks are released for the next shift. **Findings:** `decision-taken` is still the main refusal (5 of 6 refused PRs), so the next brief should pick only the most mechanical drafts. Workers inherit the previous shift's ledger env (`draft/bug/pyautobrain/shift_workers_inherit_previous_shift_ledger_env.md`). Two open briefs idle the watcher, so one record's review-at had to be moved by hand. **Next:** improve the orchestrator (the ledger-env bug, #720 parked-hold-grace), then a bigger shift to finish stage 2 (3 more unattended merges).
- 2026-11-27 — **Ledger-env fix shipped (PyAutoBrain#725, Opus 5.5 session).** Root cause, proven live: `claude --bg` runs sessions on daemon spares that keep the daemon-starter's env. Shift variables now travel via `claude --settings` env, and a ledger-slot guard refuses mismatches. The stale `PYAUTO_SHIFT_BRIEF` override is removed from orchestrator.env. Record: `complete/2026/11/shift-ledger-env-settings.md`. **Next:** finish #720 parked-hold-grace (rebase on #725), then a bigger shift for the last 3 stage-2 merges.
- 2026-11-27 — **Park hold grace shipped (PyAutoBrain#726 + PyAutoMind#611, Opus 5.5 session).** A park now holds its library for 15 minutes. A lease park is then stopped, and the library is released once its session is seen to end (human ruling 2026-11-27). The 11-24-am replay shows the two held tasks starting at 08:48Z instead of the 08:34Z early close. Record: `complete/2026/11/parked-hold-grace.md`. Follow-up: `draft/bug/pyautobrain/second_park_of_same_task_files_no_new_question.md`. **Next:** the bigger shift for the last 3 stage-2 merges, from the most mechanical `glance` drafts; Phase 14 plan.
- 2026-11-27 — **Phase 14 planned and sliced (Opus 5.5 session).** A read-only survey of the four sources found: census ready, Heart monitoring mostly ready, hygiene missing a ledger, CI timings a ranking only. 7a has no gate yet. **Human decisions:** build 14.0 to 14.2 before the M3 gate (read-only or draft-filing only); the live maintenance shifts (14.3 live, 14.4) wait for it; tier floors set; `_green` folds into the one filing path; worktree_drift stays out. Slices 14.1 to 14.6 filed; see the phase 14 prompt's "Plan and slices". Also in build: M3.6h (#727) and M3.6g (#728).
- 2026-11-27 — **M3.6g and M3.6h shipped (PyAutoBrain#729, #730, Opus 5.5 session).** The cockpit now watches in the launch chat until its stream ends. `brief --check` gates launch on Heart: R1 plus the human's rulings (a), (b) and (c) of 2026-11-27. Left in M3: M3.6f (worker cost), M3.3 slice 2, and the gate shift's last 3 unattended merges. Phase 14 slices 14.0–14.2 can be built before the gate.
- 2026-11-27 — **Phase 14.1 shipped (PyAutoBrain#732, Opus 5.5 session).** `batch maintain --dry-run` lists maintenance findings with stable keys and safe tier floors, read-only: 23 live findings, 2 of them glance. Next in Phase 14: 14.2 (the writer) and 14.0 (the hygiene ledger).
- 2026-11-27 — **Phase 14.2 shipped (PyAutoBrain#734, Opus 5.5 session).** `batch maintain --file` turns findings into sized, tiered prompts with no human writing them, and `_green` files through it (one path). In a live replay it filed 22 prompts, held the release run and the timing tests back for a human, and filed 0 on a re-run. Next in Phase 14: 14.0 (hygiene ledger), then the 14.3 shadow maintenance shift.
- 2026-11-27 — **Phase 14.0 shipped (PyAutoBrain#736, Opus 5.5 session).** The Brain board keeps a hygiene ledger (Pages sidecar, permissions unchanged) with per-finding keys and per-mode completeness, and the laptop and cloud scans agree on refs. Phase 14 now has 14.0, 14.1 and 14.2. Next: the 14.3 shadow maintenance shift (live runs wait for the M3 gate) and 14.5.
- 2026-11-27 — **Phase 14.3 code shipped (PyAutoBrain#738, Opus 5.5 session).** `brief --new --maintenance` writes shadow-by-default briefs whose tasks are generated prompts, with filing ranked glance-first. The M3 gate is enforced on the tasks, on /add and on resumes. Phase 14 now has 14.0–14.3. Next: a shadow maintenance shift on origin (human go-ahead), then 14.5 and 14.4; the live run waits for the gate.
- 2026-11-27 — **Phase 14.5 shipped (PyAutoBrain#740, Opus 5.5 session).** Hygiene (per-mode gated, from the now-live 14.0 ledger) and Heart-flagged timing sources: 41 live findings, 13 of them glance hygiene fixes. A shadow maintenance shift (2026-11-27-pm, the 14.3 witness) ran tonight, with its review pending. Left in Phase 14: 14.4 (board-delta digest, after the gate) and 14.6 (the 7a plan).
- 2026-11-28 — **Shadow maintenance shift 2026-11-27-pm reviewed (5 min): the Phase 14.3 witness is met.** The brief named 5 generated tasks and none by hand; it proposed the 2 glance ones (the Insight and Memory dashboard reds), skipped 3 judge ones and dispatched nothing. **Human rulings:** answered restarts stay out of maintenance shifts (`draft/bug/pyautobrain/maintenance_brief_excludes_answered_restarts.md`); a task parked before its first edit must not claim its repo (`complete/2026/11/parked-claim-not-a-claim.md`, shipped PyAutoBrain#744; the vmap task's PyAutoFit claim skipped 80 drafts). The 14.5 deploy, held overnight, was done 2026-11-28.
- 2026-11-28 — **Human direction: tasks spread over boards by type, each paired with its orchestrator (Physiology).** Sensors (Heart, Pulse, Insight, Eyes, Ears) measure. Each process owns a board of the work it generates. Mind keeps the human's intent and the record of work; agent-generated work enters Mind only when promoted (it needs the human, or becomes source work). First step: the Homeostasis (maintenance orchestrator) board on the Brain board (PyAutoBrain#747), not on Heart. The trial maintenance shift (option A, a bounded M3-gate trial with generated glance only, merge-cap 3) is approved and runs after #747.
- 2026-11-28 — **Trial maintenance shift 2026-11-28-pm reviewed (5 min). The M3 gate's stage 2 is at 9 of 10.** It was live, with the gate open for this one shift, glance only, merge-cap 3, and Heart release-scope STALE acknowledged by the human. Results: 2 unattended glance merges (autogalaxy_workspace#288 escapes, autolens_workspace#709 docstrings), #707 merged by human /prm (decision-taken: smoke cap raised under machine load), the PyAutoMemory Pages race fixed by a re-run, and Q46 answered (share the repo). Filed: the worker claim guard ignores conflict-override (`draft/bug/pyautobrain/worker_conflict_guard_ignores_conflict_override.md`), and a Pages deploy-race retry for Memory, Pulse and Insight (`draft/bug/pyautomemory/pages_dashboard_deploy_artifact_race_retry.md`). One more unattended glance merge closes stage 2.
- 2026-12-07 — **Epic `physiology-life` filed (Fable 5.2 session).** The human ruled that the orchestrators become first-class Physiology processes and that a master, Life (master orchestrator), supervises them all in one shift. That work has its own ledger, `draft/feature/pyautobrain/physiology_life_epic.md`; its phase 1 is PyAutoBrain#825. Phases 5, 6 and 15 here are unchanged and plug into it as processes later. The phase 14 state row above was stale and is corrected.
- 2026-12-20 — **Mobile track: evidence gathered, phone mini-shift running, then deferred (Opus 5.5, laptop).** Human goal: "the orchestrator runs fully off mobile" (no laptop). Findings: today a phone can already *launch* a laptop-run shift (6c idle fetch), steer it by issue commands and `/prm`; what needs the laptop is the watcher itself. Anthropic-hosted cloud sessions cannot yet be the watcher's workers: `claude --cloud "<task>"` is rejected headless and takes no repo/model/permission flags, and no CLI or API lists cloud sessions or their state (`claude agents --json` is local only); scheduled cloud routines run at most hourly and each run is a full LLM session (fire API is research preview) — per code.claude.com docs read 2026-12-20, not tested. Watcher survey: ~27k lines in `agents/conductors/batch/`, about 25 local state items under the slot dir with no state-store seam; spawners are already duck-typed (`FakeSpawner`, `RealSpawner`, `CodexSpawner`), liveness via `AgentsView`. Options put to the human: (1) the laptop hardened as host (linger, no sleep, WSL keep-alive) as a free stopgap; (2) an always-on host (VPS ~£5–10/month) running the existing systemd watcher unchanged, with a setup script — recommended, smallest change; (3) the manual cloud lane; (4) GitHub Actions tick + claude-code-action workers — large rewrite (state store, spawner, Actions-run liveness) and API billing; (5) wait for a cloud-session start/state API. **No hosting ruling taken.** Instead the human ran a **phone Growth mini-shift** as the M4.1 rehearsal (8 small bugs, stops at PR-open, digest issue on PyAutoMind; prompt kept at `Science/scratch/orchestrator_fully_mobile/`). **Human, 2026-12-20: "we won't do mobile development for a while"** — M4.1 closes when that digest is read and its PRs go through `/prm`; M4.2 onwards and M5/M6 are deferred, not dropped. Resume point: read the digest issue's M4.1 evidence, then take the hosting ruling (draft `shift_watcher_in_the_cloud.md`).
- 2026-12-20 — **Phase 15 plan done: Adaptation (experiment orchestrator) (Opus 5.5, PyAutoBrain#866).** Plan: `draft/research/pyautobrain/adaptation_orchestrator_plan_report.md`. Adaptation advances a campaign one step per shift, and every step parks: a results PR for `/prm`, a RAL packet at `awaiting-compute-go`, or a proposed verdict at `awaiting-ruling`. It never merges, submits compute or rules. The Cortex lesson (its verdict records were frozen 2026-09-12, never used outside a live session) shapes it: new statuses and one `kind: verdict` decision in stores already in use, no new verdict machinery. **Human rulings:** (1) per-packet `/go` on the shift issue, so open decision 4 is "no" for now; (2) verdicts live in Pulse/Insight `decisions/` beside `designation`, Cortex gets a line in the human's words only when the science changed; (3) the human's `/prm` merge of a worker-written results PR counts as the human reading the results; (4) phase 5 is built as one shared RAL packet module (one code path, one allowance ledger) used by Adaptation and Metabolism. **Build order** (revised the same day after an independent Astra review, ten findings fixed): 15a campaign card, statuses, `proposals/` and `kind: verdict` (`complete/2026/12/adaptation-campaign-card.md`) and 15b results-PR wording (`complete/2026/12/results-pr-merge-human-read.md`), independent; then 15c `process_adaptation.py` live in briefs (`complete/2026/12/adaptation-process-live.md`); then 15d campaign step executor, card to results PR and resume on merge (`complete/2026/12/adaptation-step-executor.md`); then phase 5, producer `act submit` first, then shared RAL packets (`complete/2026/12/ral-packets-shared-gateway.md`); then 15e verdict proposal and the first live campaign (`complete/2026/12/adaptation-verdict-proposal.md`).
- 2026-12-20 — **Phase 15a shipped: campaign card, parked statuses and `kind: verdict` (Opus 5.5).** PyAutoLabs/PyAutoPulse#108 and PyAutoLabs/PyAutoInsight#50 merged by human /prm; record `complete/2026/12/adaptation-campaign-card.md`. Pulse carries one real card (`measurement-tools`); Insight's witness used a fixture, so 15c must get an eligible Insight campaign from the human.
- 2026-12-20 — **Phase 15b shipped: a results PR merged by the human counts as reading the results (Opus 5.5).** The AGENTS.md rule landed in all three producer repos, merged by human /prm: PyAutoLabs/autolens_inference#87, PyAutoLabs/autofit_inference#21 and PyAutoLabs/autolens_profiling#560. autolens_profiling first needed an anchor re-pin, PyAutoLabs/autolens_profiling#561, merged separately. Record `complete/2026/12/results-pr-merge-human-read.md`.
- 2026-12-20 — **Phase 15c shipped: Adaptation (experiment orchestrator) live in shift briefs (Opus 5.5).** PyAutoLabs/PyAutoInsight#51 and PyAutoLabs/PyAutoBrain#870 merged by human /prm; record `complete/2026/12/adaptation-process-live.md`. `processes: adaptation: {share, campaigns}` picks only eligible named campaigns; Mind tasks never route to Adaptation; Adaptation's merge ceiling is 0. Insight's first real card is `multi_galaxy_hard_nss_phase1` under `multi-galaxy-hard-samplers` (human's choice; compute estimate unconfirmed). Next: 15d.
- 2026-12-20 — **Independent review of the merged phase 15 work (gpt-6.3-astra); fixes split by the human: "Brain to 15d, rest separate".** Brain findings go into 15d (PyAutoLabs/PyAutoBrain#871). The Pulse, Insight and Mind findings are PyAutoLabs/PyAutoPulse#109, merged 2026-12-20 by human /prm as PyAutoLabs/PyAutoPulse#110, PyAutoLabs/PyAutoInsight#52 and PyAutoLabs/PyAutoMind#647 (record `complete/2026/12/adaptation-review-fixes.md`): optimal records resolve only against `kind: designation`, verdict entries are authoritative only in their own organ, typed card checks, structural proposal evidence and reasoning, row-level status tests, and the Insight NSS card split into a retrospective re-read and a prospective confirmation (packets 2, gpu-hours 72; the numba_cpu live500 leg is its own uncarded task; human approval 2026-12-20). The phase 5 and 15e drafts now carry `Blocked-by:` on #871. **Ordering caveat:** Brain's planner starts only an epic's lowest unshipped `Phase:` (`agents/conductors/batch/_batch.py` `next_phases`/`pool_gate`), so phase 5 would sort before its phase 15 prerequisites; until Brain follows `Blocked-by:` across phases, start phase 5 and 15e by hand. Follow-up: `draft/bug/pyautobrain/epic_planner_orders_by_phase_number.md`.
- 2026-12-20 — **Phase 15d shipped: Adaptation's campaign step executor (Opus 5.5).** PyAutoLabs/PyAutoBrain#872 merged by human /prm; record `complete/2026/12/adaptation-step-executor.md`. A pick spawns a campaign-step worker (local pilot ≤30 min → results PR in the producer repo → parked as an `active.md` step row); the human's `/prm` resumes it via `pyauto-brain adaptation resume` (merge state, board refresh dispatch, step record). Human ruling 2026-12-20: resume at `/prm`, not in the watcher (no new network surface, no AUTONOMY amendment). Also carries the Astra review's Brain fixes ("Brain to 15d, rest separate"). Both real cards need RAL/gpu packets, so the first live step waits for phase 5. Next: phase 5.
- 2026-12-20 — **Phase 5 shipped: shared RAL packets, `/go`, counted allowance, RAL reflex (Opus 5.5).** Merged by human /prm: PyAutoLabs/autolens_inference#88, PyAutoLabs/autolens_profiling#562, PyAutoLabs/autofit_inference#22, PyAutoLabs/PyAutoBrain#874, PyAutoLabs/PyAutoMind#648; record `complete/2026/12/ral-packets-shared-gateway.md`. Producers gained a campaign-YAML `hpc/sync act submit` logging to `actions.log`; Brain gained the digest-bound packet module, the human-only `/go` steering verb, one locked allowance ledger per shift (`gpu-hours` added), the watcher's filtered read-only `sacct` read, the report-only `ral-breach` reflex and `bin/shift_worker_guard.py`. AUTONOMY.md section "RAL packets, `/go` and the shared allowance — 2026-12-20" approved by the human. An independent Fable 5.2 review's 12 findings were all fixed before merge. Next: 15e.
- 2026-12-20 — **Phase 15e shipped: Adaptation verdict proposals and the human's ruling (Opus 5.5).** Merged by human /prm: PyAutoLabs/PyAutoBrain#876, PyAutoLabs/PyAutoPulse#111, PyAutoLabs/PyAutoInsight#53; record `complete/2026/12/adaptation-verdict-proposal.md`. A campaign whose `stop:` is met gets an unindexed proposal in the card proposer's terms and parks at `awaiting-ruling`; `pyauto-brain adaptation rule` turns the human's own words into an indexed `kind: verdict`. Blind replay of phase 6 (Delaunay vs Hilbert) proposed Accept, matching the human's ruling. By the human's choice the first live campaign was not run here: it starts in its own chat from `Science/scratch/adaptation_first_campaign/FIRST_CAMPAIGN_PROMPT.md`, after the shift-worker guard is registered and the brief composer can write an Adaptation block. All Adaptation build phases (15a–15e, phase 5) are now shipped.
- 2026-12-20 — **First live Adaptation campaign unblocked (Opus 5.5).** The shift-worker guard is registered for Claude and Codex (PyAutoLabs/PyAutoMind#649, PyAutoLabs/PyAutoBrain#878), and the brief composer writes an Adaptation block (`--processes …,adaptation=K --campaigns <id>`, PyAutoLabs/PyAutoBrain#879, record `complete/2026/12/brief-composer-adaptation.md`). The live campaign starts in its own chat from `Science/scratch/adaptation_first_campaign/FIRST_CAMPAIGN_PROMPT.md`.
- 2026-12-20 — **Fable review of 15e and the composer, all eleven findings fixed (Opus 5.5).** PyAutoLabs/PyAutoBrain#881, PyAutoLabs/PyAutoPulse#112, PyAutoLabs/PyAutoInsight#54; record `complete/2026/12/adaptation-verdict-review-fixes.md`. Shift workers can no longer run `adaptation rule`/`withdraw` (code refusal plus the shift-worker guard); comment rulings must contain the human's words verbatim; the composer works from `/shift`'s temporary Mind worktree; a parked campaign no longer stops a mixed brief mid-shift. The suggested AUTONOMY.md line is left for the human.
