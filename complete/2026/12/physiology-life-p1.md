## physiology-life-p1
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/825
- completed: 2026-12-07
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/826
- library-pr: https://github.com/PyAutoLabs/PyAutoMind/pull/624
- epic: physiology-life, phase 1 (ledger `draft/feature/pyautobrain/physiology_life_epic.md`)
- tier: judge — merged by human /prm 2026-12-07 (Brain 42c77d0b, Mind 3462f41f); both PRs GREEN on every completed check (Mind: one named non-test skip, Spawn Drift)
- summary: |
    Wrote the human's rulings of 2026-12-07 into doctrine. Prose, comments and doctrine tests only; no behaviour change.
    AUTONOMY.md gained "Life (master orchestrator) and its interventions — 2026-12-07": reflexes (deterministic checks in the tick, no LLM) and attention (a session started only when a reflex fires, ending at its intervention record), the may and may-never lists, propose-only organ fixes, the intervention record and digest table, the tick rule, a revert condition (one intervention ruled harmful returns Life to report-only).
    ORGANISM.md gained "Physiology: processes and Life": three layers; Growth (dev orchestrator), Homeostasis (maintenance orchestrator), Metabolism (science orchestrator), Adaptation (experiment orchestrator); Life (master orchestrator). "Growth rule" heading became "No new organs by default". Feature Agent "Growth Agent" became "Capability Agent".
    Mind batches/AGENTS.md documents the `maintenance:` brief block.
- decisions:
    - The Life section grants nothing yet. Today a steering command counts only from the human's login and any other login retires the watcher to fake mode, and the watcher starts only worker sessions. Phase 5 must bring the human dated amendments to "Shift brief = launch" and "The watcher's network surface" before Life may start a session or issue a command.
    - "Testing" means Homeostasis (human, 2026-12-07): four processes and Life, no fifth.
- gates: Brain 3452 passed, 1 skipped; doctrine tests 33; Mind 1079 passed; hook byte-identical; independent Opus review FINDINGS (9) all fixed; Heart RED at the start_dev door under the human's development-only override ("Override for phase 1"); scoped dev readiness GREEN at ship.
- traps:
    - A task worktree's `activate.sh` sets paths only; activate `~/venv/PyAuto313` first or `python` is not found.
    - `pyauto-heart readiness --dev` reads the local snapshot and goes STALE after 6 h; `pyauto-heart tick` (about 40 s) refreshes it. The start_dev door reads the published feed instead.
    - The intake slug truncates long titles; rename the file before the first commit if other files will cite its path.
- follow-ups:
    - `PyAutoPulse/AGENTS.md:102` still says "growth-rule state" (outside this task's repos).
    - Phase 2 (registry and naming) has no prompt yet.

## Original prompt

# Physiology and Life phase 1: doctrine and names (prose only)

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoMind
Themes:
- autonomy
- orchestration
Difficulty: medium
Autonomy: human-required
Priority: high
Status: issued (PyAutoBrain#825)
Filed: 2026-12-07
Issued: 2026-12-07
Epic: physiology-life
Phase: 1
Consequence: judge
Witness: the Brain doctrine tests pass with one new test asserting the Life section of `AUTONOMY.md` has a dated heading and a revert condition; `python3 scripts/lifecycle.py check` in the Mind is green; the end-at-deliverable hook is byte-identical and its sample payloads still exit 2; `grep -ri "growth agent" agents/conductors/feature` in the Brain returns nothing
Review-minutes: 20
Unattended: never
Lane: any

## Why

The epic ledger `draft/feature/pyautobrain/physiology_life_epic.md` holds the human's
rulings of 2026-12-07. This phase writes them into the documents every later phase and
every session reads, before any code changes. No behaviour changes.

## What to write

1. **`PyAutoBrain/AUTONOMY.md`**: a new dated section, "Life (master orchestrator) and its
   interventions". It states:
   - Life has two halves: reflexes (deterministic checks in the tick, no LLM) and
     attention (a session started only when a reflex fires, which ends at its
     intervention record). Life is never a long-lived session; the end-at-deliverable
     rule is unchanged.
   - What an attention session may do: read anything; the existing steering commands; an
     allowlist of reversible repair ops; one keyed bug draft per intervention.
   - What it may never do: merge beyond the Consequence tiers, acknowledge Heart, set a
     force flag, raise the brief's total budget, edit dotfiles, touch another campaign's
     RAL jobs, merge a fix to an organ mid-shift (propose-only: workaround, opened PR,
     draft).
   - Every intervention is recorded and ruled on by the human in the digest.
   - A revert condition, in the form the other sections use (propose one: a single
     intervention ruled harmful returns Life to report-only).
2. **`PyAutoBrain/ORGANISM.md`**: the three layers (anatomy = organs, cognition =
   conductors and faculties, physiology = processes supervised by Life), the four
   processes with their descriptive names, and the vocabulary (shift = circadian cycle,
   shadow shift = dreaming, M3 gate = maturation). Always pair the names: "Growth (dev
   orchestrator)", "Life (master orchestrator)".
3. **The tick rule.** Write down, in `AUTONOMY.md` or the batch conductor's `AGENTS.md`,
   that decisions belong in conductors and processes and never in the watcher's tick
   logic. Today this is only in a session memory.
4. **The Growth collision.** Rename the Feature Agent's "Growth Agent" tagline
   (`agents/conductors/feature/AGENTS.md:3`, `_feature.py:4`). Leave the lower-case
   "growth rule" in `ORGANISM.md` unless it reads as ambiguous next to the new section.
5. **Stale state lines.** In `PyAutoMind/draft/feature/pyautobrain/autonomous_orchestrators_epic.md`
   the phase 14 row says "not started" although slices 14.0 to 14.5 merged and maintenance
   shifts ran; in `PyAutoMind/epics.md` the autonomous-orchestrators status ends at
   "4c IN PROGRESS" although 4c closed and the M3 gate was granted 2026-11-29. Correct
   both and add one line pointing at this epic.
6. **`PyAutoMind/batches/AGENTS.md`**: a short note that the brief will gain a `process`
   key in phase 3 (and that `maintenance:` is listed by `_brief.py:44` but missing from
   this schema today; add it).

## Boundaries

- Prose and the one doctrine test only. No change to `_orchestrator.py`, the brief
  parser, the hook or any systemd unit.
- People-facing pages follow `PyAutoBrain/skills/WRITING_STYLE.md`.
- If the human has answered the ledger's open question (is "testing" a new process,
  proposed name Immunity?), record the answer; if not, leave it open and do not add a
  fifth process.

<!-- formalised by the Intake (Conception) Agent on 2026-12-07 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/6bfa335c-4e28-4a9a-9855-fb764194c730/scratchpad/physiology_life_p1_doctrine_and_names.md -->
