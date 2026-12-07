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
