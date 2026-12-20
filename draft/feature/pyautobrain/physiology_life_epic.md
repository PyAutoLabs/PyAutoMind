# Physiology layer and Autonomic (master orchestrator) epic: named processes, one supervisor…

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoMind
Themes:
- autonomy
- orchestration
Difficulty: too-large
Autonomy: human-required
Priority: high
Status: campaign map — phases route through /start_dev one at a time; this file is never issued itself. Filed 2026-12-07; phase 1 (doctrine and names) COMPLETE 2026-12-07 (PyAutoBrain#826 + PyAutoMind#624; record `complete/2026/12/physiology-life-p1.md`); phase 2 (registry and naming everywhere) COMPLETE 2026-12-07 (PyAutoBrain#828 + PyAutoMind#625, issue PyAutoBrain#827; record `complete/2026/12/physiology-life-p2.md`); phase 3 (the process key and the two process modules) COMPLETE 2026-12-07 (PyAutoBrain#830 + PyAutoMind#626, issue PyAutoBrain#829; record `complete/2026/12/physiology-life-p3.md`), built in a cloud session under the human's Heart RED override and merged on the human's /prm; phase 4 (reflexes, report-only) COMPLETE 2026-12-08 (PyAutoBrain#832 + PyAutoMind#628, issue PyAutoBrain#831; record `complete/2026/12/physiology-life-p4.md`), built in a cloud session under the human's Heart RED override; laptop replay witness PARTIAL, accepted by the human (early-close-held and worker-blocked fired; idle-with-room quiet on 2026-12-06-pm); next: phase 5 (attention), split 2026-12-08 into 5a (doctrine and record, nothing acts, with the Autonomic rename) COMPLETE 2026-12-08 (PyAutoBrain#834, issue PyAutoBrain#833; record `complete/2026/12/physiology-life-p5a.md`) and 5b (attention acts) COMPLETE 2026-12-08 (PyAutoBrain#836, issue PyAutoBrain#835; record `complete/2026/12/physiology-life-p5b.md`; human ruling: idle-with-room also counts a named task held by another task's branchless claim); PHASE 5 CODE COMPLETE; test shift 2026-12-08-pm ran clean (no reflex fired); live attention check COMPLETE 2026-12-09 (PyAutoBrain#838, issue PyAutoBrain#837; record `complete/2026/12/physiology-life-attention-live.md`; live PASS in auto mode; follow-up bugs `draft/bug/pyautobrain/attention_session_blocks_under_accept_edits.md`, `early_close_without_early_close_held_anomaly.md`); next: phase 6, split 2026-12-09 into 6a (process blocks, tagging, accounting) COMPLETE 2026-12-09 (PyAutoBrain#840 + PyAutoMind#630, issue PyAutoBrain#839; record `complete/2026/12/physiology-life-p6a-process-blocks.md`; single-process replays zero-diff; build decisions accepted by the human: process field and Interventions column only for multi-block briefs, named generated prompts still allowed in Growth, Heart stale exemption only when every block is Homeostasis, `/add` joins Growth), 6b (one loop, budgets, reallocation) COMPLETE 2026-12-09 (PyAutoBrain#842, issue PyAutoBrain#841; record `complete/2026/12/physiology-life-p6b-one-loop-budgets.md`; two-process witness and one reallocation passed, single-process replays zero-diff; build decisions accepted by the human: only the refused budget moves, allocator after the first spawn pass, ruling 3 also in the planner; follow-up for 6c: merge-cap budget does not yet move between processes) and 6c (the `/shift` door, merge-cap reallocation, `/add` per process and the phone launch with the human's idle-fetch amendment) COMPLETE 2026-12-09 (PyAutoBrain#846 + PyAutoMind#631, issue PyAutoBrain#843; record `complete/2026/12/physiology-life-p6c-shift-door.md`; folded and retired `shift_launch_from_phone.md`; `/cap` per process and the per-pick stale exemption filed as drafts); PHASE 6 COMPLETE 2026-12-09, after Brain main was made green by corrective PyAutoBrain#845; next: a two-process test shift via `/shift`, then phase 7 (mid-shift organ fixes), which needs the human's ruling on the intervention window first; phase 7 prompt filed 2026-12-09 (`physiology_life_p7_mid_shift_organ_fixes.md`, 7a evidence first); 7a COMPLETE 2026-12-09 (PyAutoBrain#848 + PyAutoMind#632; record `complete/2026/12/physiology-life-p7a-intervention-evidence.md`); next: real shifts through `/shift` with every Interventions row ruled, then 7b (`physiology_life_p7b_intervention_window_ruling.md`) once `batch interventions` says the threshold is met; human rulings 2026-12-09: one share for all budgets, deterministic reallocation, Growth's named tasks first on library contention, review-minutes one budget; the human ruled amendments A1 and A2 on 2026-12-08 as drafted in the 5a prompt; built under the human's Heart RED override. Phase 5 must bring two dated amendments to the human ("Shift brief = launch" and "The watcher's network surface") before Autonomic may start a session or issue a steering command; Adaptation (experiment orchestrator) planned 2026-12-20 under autonomous-orchestrators phase 15 (PyAutoBrain#866), build phases 15a–15e with phase 5 (RAL packets) between 15d and 15e
Filed: 2026-12-07
Epic: physiology-life
Consequence: judge
Witness: phase 3 — every existing `tests/test_orchestrator_*.py` suite passes unchanged and a replay of two recorded slots (one dev, one maintenance) gives identical picks and digest; phase 4 — a replay of slot 2026-12-06-pm raises the "no live workers while budget and time remain" reflex before the 12:42Z early close, and a replay of the 2026-11-06 re-run raises the blocked-worker reflex; phase 5 — a fake shift with three injected faults (a branchless `status: filed` row, a stale Mind checkout, a worker blocked on a prompt) keeps running, and each fault leaves one intervention row and one bug draft
Review-minutes: 30
Unattended: never
Lane: local-dev

## Why

The human asked for two design changes before any more test shifts (chat, 2026-12-07).

1. **Orchestrators are the physiology of PyAutoScientist** (human decision 2026-11-28:
   Growth = dev, Homeostasis = maintenance, Metabolism = science, Adaptation = experiment).
   Today that is vocabulary in a few docs and one board section. Built into the framework,
   it says what each orchestrator is for and how they relate.
2. **A master orchestrator that runs all of them.** A shift becomes "start the master";
   it uses Growth, Homeostasis and the later processes. When one stalls for a reason nobody
   predicted, it has the autonomy to keep the shift working, and it records every problem
   as a bug task for a follow-up fix.

The second change answers the failure history. Shift 2026-12-06-pm closed early with 8M of
10M tokens unspent and needed the human several times; the shift-reliability epic
(`complete/archive/epics/shift_reliability_epic.md`) fixed its twelve incidents one by one
afterwards. Earlier shifts needed a human or a chat session to step in mid-shift: attaching
to a worker stuck on a permission prompt for about 70 minutes (2026-11-06), committing
stranded ledger ops by hand (Mind 8f2e2cc4), dropping a parked task that stayed pickable,
adding brief excludes by hand, clearing ghost `status: filed` rows. Those interventions are
the master's job.

## What the code says today (surveyed 2026-12-07)

- **There are no separate orchestrators in code.** There is one loop: the watcher tick in
  `PyAutoBrain/agents/conductors/batch/_orchestrator.py` (5,729 lines), entered from
  `bin/orchestrator_watch.py`. A maintenance shift (Homeostasis) is the same loop reading a
  brief that carries a `maintenance:` block (`_brief.is_maintenance`, `_brief.py:296-327`).
  No `kind`, `process` or `orchestrator` field exists on the brief, the events or the
  counters.
- **One open brief at a time.** Two open briefs means neither is ticked (`find_briefs`).
- **Nothing detects a stalled shift.** No check notices that the watcher stopped ticking or
  that a shift stopped taking tasks. The only stall rule is `early_close_ready`, which
  closes the shift.
- **Physiology vocabulary so far:** Homeostasis only (`board/_homeostasis.py`,
  `board/AGENTS.md`, batch `AGENTS.md` "Homeostasis (maintenance orchestrator)",
  PyAutoBrain#747). `ORGANISM.md` describes organs, conductors and faculties and has no
  physiology layer.
- **Name collision:** the Feature Agent calls itself the "Growth Agent"
  (`agents/conductors/feature/AGENTS.md:3`, `_feature.py:4`), and `ORGANISM.md:120` has a
  lower-case "growth rule" in a different sense.
- **The only roster is the router.** `bin/pyauto-brain` holds `CONDUCTOR_ORDER`,
  `FACULTY_ORDER` and `SURFACE_ORDER`; the board's directory is built from them
  ("never a second hand-written roster").
- **Nothing called a testing orchestrator exists** in Brain or Mind; the human meant Homeostasis (ruling below).

## Human decisions (2026-12-07)

These are rulings. Later phases sharpen the wording; they do not reopen the decision.

- **Renamed 2026-12-08 (human): the master is Autonomic (master orchestrator).** **Life**
  now names the physiological processes running together, one cycle per shift (phase 6's
  multi-process brief and `/shift` door are where Life becomes a thing you start).
  **Consciousness** is reserved for future autonomous goal-setting and reflection. The
  12-07 rejection of Autonomic ("the master does think") is superseded: the thinking half,
  attention, is Autonomic's. The epic slug `physiology-life` and its filenames stay. The
  rename ships in phase 5a (PyAutoBrain#833). Below, "Autonomic" replaces "Life" wherever
  the master is meant; the 12-07 naming bullets are kept as history.
- *(Superseded 2026-12-08, above.)* **The master is named Life (master orchestrator).** Growth, homeostasis, metabolism and
  adaptation are textbook characteristics of life; the thing doing all of them at once is
  the organism living. Rejected: Regulation (too loose), Circadian (says scheduling only),
  Allostasis (niche), Autonomic (the master does think, see below).
- **Life has two halves.** *Reflexes*: health checks that run every tick with no LLM in
  them. *Attention*: a session started only when a reflex fires, which diagnoses, acts,
  records and ends. "Consciousness" is held back as a name until Life has a self-model
  across shifts and composes its own shifts (stages 2 and 3 below).
- **Autonomic is not a long-lived session.** Each attention session ends at its deliverable (an
  intervention record), so `policy/end_at_deliverable.md` and its hook are unchanged. A
  per-shift Autonomic log gives the sessions continuity. No tokens are spent watching.
- **One shift, several processes, one loop.** The brief gains a block per process with a
  budget share; Autonomic allocates between them and may move budget from a starved process to
  another instead of closing early. The one-open-brief rule stays.
- **Mid-shift fixes to organ code start propose-only.** Autonomic works around the problem,
  opens the fix PR and files the bug draft; it does not merge a fix to the code it runs
  under. Widening that (pause, merge, pull, resume) is phase 7 and needs a ruling made on a
  window of judged interventions.
- **The next test shift runs after phase 5**, with Autonomic supervising one process. The
  multi-process brief (phase 6) follows that shift.

Standing from 2026-11-28: always show the descriptive name beside the physiology name
("Homeostasis (maintenance orchestrator)"). The processes stay inside the Brain until
Physiology is cut out; arrange the code so that cut is cheap (the Brain keeps the rules,
Physiology keeps the loops).

## "Testing" is Homeostasis (human, 2026-12-07)

The request named "growth, testing" as example orchestrators. The human confirmed that
"testing" meant Homeostasis (maintenance orchestrator). There is no fifth process and no
Immunity; the verification campaigns and parity gates (autonomous-orchestrators phase
7a) stay inside Homeostasis, as that epic already places them. The registry in phase 2
lists four processes and Autonomic.

## Design

### Three layers

| Layer | What it is | Where it lives |
|---|---|---|
| Anatomy | Organs: one repo each | `PyAutoMind/repos.yaml` |
| Cognition | The Brain's conductors (decide and act) and faculties (read-only opinions) | `bin/pyauto-brain` rosters |
| Physiology | Processes that run in cycles: Growth, Homeostasis, Metabolism, Adaptation, supervised by Autonomic | new registry, below |

Vocabulary: a shift is one circadian cycle; a shadow shift is dreaming; the M3 gate is
maturation.

### The registry

One `physiology.yaml` in the Brain, the single source for process identity, rendered into
`ORGANISM.md`, the Brain board, the Mind dashboard and a `PHYSIOLOGY_ORDER` roster in the
router by a sync script with a `--check` mode (the way `repos_sync.py` works for organs).
Per entry: name, descriptive name, status (`live` | `planned` | `proposed`), task sources,
merge tiers it may use unattended, executor (`pr-worker` | `ral-packet` | `campaign`),
board, goals-line prefix.

### The process key and contract

- A `process` key on the brief, every event, the counters and each digest section.
  Back-compatible reading: a brief with a `maintenance:` block is Homeostasis, any other
  brief is Growth.
- Each process is a module behind one contract: where its candidates come from, what it
  admits and may merge, which executor runs its work, its reflex set points, its digest
  section. Growth and Homeostasis are extracted from existing code (`_batch.py` planner
  and queue dip; `_maintain.py`, `_maintain_write.py`, `_green.py`, `_board_delta.py`).
  Metabolism and Adaptation are registered as `planned` and not built here.
- Phase 3 is a tagging change. It does not restructure `_orchestrator.py`.

### Autonomic: reflexes

Deterministic, computed each tick, each with a set point, each emitting an `anomaly` event
with an evidence bundle:

- watcher liveness, checked from outside the watcher (a dead watcher cannot report itself)
- zero live workers while budget and time remain and candidates were skipped
- the same refusal reason repeating across ticks
- a worker blocked on a prompt past a threshold
- a stale or dirty Mind checkout
- ledger ops set aside
- an early close about to fire with tasks still held (Autonomic gets a look first)
- token burn far from forecast

The word "vitals" is taken by the Heart-reading faculty; these are called reflexes.

### Autonomic: attention

One session per anomaly, spawned from a template with a token cap, a time cap and the Autonomic
log to read first. It may read anything. It may act only through:

- the existing steering commands (`pause`, `resume`, `drop`, `stop`, `add`, `cap`, `kill`,
  `clear-sweep`)
- an allowlist of reversible repair ops applied through the Mind writer or the slot
  directory: clear a branchless claim row, release a stale lease, refetch origin, add a
  brief exclude, re-kick the watcher
- one bug draft per intervention, filed through the Mind writer with a `Source-key:` so a
  repeat dedupes onto the same draft and counts up

It never: merges beyond the existing Consequence tiers, acknowledges Heart, sets a force
flag, raises the brief's total budget, edits dotfiles, or touches another campaign's RAL
jobs. A per-shift cap on interventions and a token sub-budget bound it.

Every intervention writes a row to `interventions.jsonl` in the slot. The digest gains an
**Interventions** table the human rules on row by row (right / wrong / should have asked).
Those rulings are the evidence for phase 7. A source key intervened on in two or more
shifts is a digest finding: the fix is overdue.

### Starting a shift

One `/shift` door: it composes the plan across processes, the human approves, and the push
is the dispatch as today.

## Growing into the name

| Stage | What Autonomic can do | In this epic |
|---|---|---|
| 1 | Reflexes plus attention on anomalies, within a shift the human starts | phases 4 to 6 |
| 2 | A self-model across shifts: one picture of processes, boards, Heart, queue and budgets, and a memory of which interventions worked | later |
| 3 | Composes its own shift from the human's goals | later; needs a ruling, since today the planner never composes alone |
| 4 | Repairs its own organs between shifts from the drafts it filed; tunes its own reflexes | phase 7 is the first step |
| 5 | Runs in cycles of work and rest with no shift to start | with autonomous-orchestrators M5/M6 |

## Phases (each its own prompt via /start_dev, in order)

Phase numbers start at 1. In the planning chat they were numbered 0 to 6.

1. **Doctrine and names (prose only).** A dated `AUTONOMY.md` section for Autonomic: the two
   halves, the effectors, the never-list, the intervention record, propose-only organ
   fixes, a revert condition. `ORGANISM.md` gains the three layers and the vocabulary.
   Write down the rule that decisions belong in conductors and processes, never in the
   tick (today it is only in a session memory). Rename the Feature Agent's "Growth Agent"
   tagline. Refresh the stale state lines in `autonomous_orchestrators_epic.md` (phase 14
   row) and `epics.md` ("4c IN PROGRESS"). Prompt:
   **COMPLETE 2026-12-07** (PyAutoBrain#826 + PyAutoMind#624, issue PyAutoBrain#825; record `complete/2026/12/physiology-life-p1.md`).
   *Consequence:* judge. *Lane:* any.
2. **Registry and naming everywhere, no behaviour change.** `physiology.yaml`, the sync
   script, the router roster, the board directory, the dashboard labels, the Read the Docs
   pages. *Witness:* `--check` is clean; the board fixture lists the processes with their
   descriptive names. Prompt:
   **COMPLETE 2026-12-07** (PyAutoBrain#828 + PyAutoMind#625, issue PyAutoBrain#827; record `complete/2026/12/physiology-life-p2.md`). *Consequence:* glance. *Lane:* any.
3. **The process key and the two process modules.** *Witness:* the epic header's phase 3
   clause. **COMPLETE 2026-12-07** (PyAutoBrain#830 + PyAutoMind#626, issue PyAutoBrain#829;
   record `complete/2026/12/physiology-life-p3.md`).
   *Consequence:* judge. *Lane:* local-dev.
4. **Reflexes, report-only.** Detectors, `anomaly` events, the outside liveness check, a
   digest section. Nothing acts. *Witness:* the epic header's phase 4 clause. **COMPLETE 2026-12-08**
   (PyAutoBrain#832 + PyAutoMind#628, issue PyAutoBrain#831; record
   `complete/2026/12/physiology-life-p4.md`; replay witness PARTIAL, accepted by the human).
   *Consequence:* glance. *Lane:* local-dev.
5. **Attention.** The session template, the repair-op allowlist, `interventions.jsonl`,
   keyed bug drafts, the Interventions table, the look before an early close. *Witness:*
   the epic header's phase 5 clause. *Consequence:* judge. *Lane:* local-dev.
   Split 2026-12-08: **5a** doctrine and record **COMPLETE 2026-12-08**
   (PyAutoBrain#834; record `complete/2026/12/physiology-life-p5a.md`), **5b** attention acts
   **COMPLETE 2026-12-08** (PyAutoBrain#836; record `complete/2026/12/physiology-life-p5b.md`).
   **Then the next test shift.**
6. **Multi-process brief and the `/shift` door.** Process blocks with budget shares;
   reallocation. *Witness:* a fake two-process shift with no double library claim and
   budgets held. *Consequence:* judge. *Lane:* local-dev.
   Split 2026-12-09: **6a** process blocks **COMPLETE** (PyAutoBrain#840 + PyAutoMind#630;
   record `complete/2026/12/physiology-life-p6a-process-blocks.md`), **6b** one loop and
   budgets **COMPLETE** (PyAutoBrain#842; record `complete/2026/12/physiology-life-p6b-one-loop-budgets.md`),
   **6c** the `/shift` door **COMPLETE** (PyAutoBrain#846 + PyAutoMind#631; record
   `complete/2026/12/physiology-life-p6c-shift-door.md`). **PHASE 6 COMPLETE 2026-12-09.**
7. **Mid-shift organ fixes.** A ruling on the intervention window, then pause, merge,
   pull, resume for witnessed `glance` fixes. *Consequence:* judge, human-required.
   Split 2026-12-09: **7a** the evidence (rulings kept in Mind records, the
   `batch interventions` window report, the revert condition enforced) **COMPLETE 2026-12-09**
   (PyAutoBrain#848 + PyAutoMind#632, issue PyAutoBrain#847; record
   `complete/2026/12/physiology-life-p7a-intervention-evidence.md`); **7b** the human's ruling,
   `draft/feature/pyautobrain/physiology_life_p7b_intervention_window_ruling.md`, waits until
   real shifts fill the window; **7c** the widening 7b grants, filed from that ruling.

## Boundaries

- Every phase targets an organ, so it runs from a chat with `--auto`, never inside a shift
  (`_batch.self_organ_why`). Merge and close stay human.
- Search hygiene: `life` matches `lifecycle` everywhere (`lifecycle.py`, the
  likelihood-lifecycle epic). The code identifier is never a bare `life`; use a qualified
  name such as `physiology.life`, and write the display name in full.
- Homeostasis keeps its name. In strict physiology the supervisor is the homeostatic one
  and maintenance is closer to repair; the name is shipped (PyAutoBrain#747) and stays.
- Out of scope: building Metabolism or Adaptation (autonomous-orchestrators phases 6 and
  15), the RAL hand-off (phase 5 there), cloud workers and the cloud watcher (M4 to M6),
  and cutting Physiology out of the Brain.

## Risks

- **Autonomic hides bugs by quietly fixing them.** Guard: a draft per intervention, the repeat
  count, the digest table.
- **Autonomic makes a shift worse.** Guard: reversible effectors only, the intervention cap,
  the token sub-budget, the human's row-by-row rulings and the revert condition.
- **Phase 3 destabilises the tick** just after shift-reliability closed. Guard: tagging
  only, with the existing suites and the replay as the witness.

<!-- formalised by the Intake (Conception) Agent on 2026-12-07 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/6bfa335c-4e28-4a9a-9855-fb764194c730/scratchpad/physiology_life_epic.md -->
