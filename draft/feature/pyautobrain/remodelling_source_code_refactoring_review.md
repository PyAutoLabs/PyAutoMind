# Remodelling — continuous architectural improvement across PyAutoLabs

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoMind
Difficulty: large
Autonomy: supervised
Priority: normal
Status: formalised
Filed: 2026-12-22
Consequence: judge
Witness: Replay a duplicated numerical routine and a superficially similar pair with distinct semantics. Recommend a behaviour-preserving change only where justified, with callers and equivalence checks. Leave the reviewed trees unchanged.
Review-minutes: 14
Unattended: never
Lane: any

## Purpose

Review **source code refactoring** opportunities across the libraries. Look for duplicated numerical routines, obsolete abstractions, awkward dependency boundaries and modules that repeatedly need coordinated edits. A useful proposal would identify the simplest common implementation, the affected callers and the tests needed to establish equivalence.

## First deliverable

Build a read-only pilot in PyAutoBrain with a reviewable example report and replay tests. Survey existing Brain capabilities first and reuse the closest fit.

Inspect a bounded library area and its downstream callers for repeated edits, duplicated logic, obsolete abstractions and misplaced dependencies. Use complexity metrics as leads. Establish an observed cost and explain when leaving the code alone is preferable.

Return up to five ranked opportunities with file and symbol evidence, expected benefit, risk, smallest useful change and proposed Growth handoff. Specify checks for public API compatibility, numerical equivalence, gradients, JAX compilation and runtime where applicable. Identify where independent scientific review is needed. Defer source changes and task filing to a separate human decision. Judge later impact by simpler changes and regressions.

## Decision after the pilot

Document how to run the pilot, its evidence requirements and what it reports when evidence is missing. Recommend whether a recurring Physiology process is warranted or an existing process can host it. Identify the next bounded step. Keep live dispatch, scheduling and registry changes outside this pilot.

## Origin

PyAutoBrain research/future_orchestrators.md, Remodelling. Human request after selecting Metacognition, Consolidation and Remodelling:

> Intake all 3 properly into Mind

<!-- formalised by the Intake (Conception) Agent on 2026-12-22 from file:/tmp/brain-intake.FQ1Naf/Remodelling -->

## Approved direction, 2026-12-22

This is the ledger for epic `remodelling`. Never issue the umbrella. Phases 1 to 8 have shipped. The human approved phases 4, 5 and 6 on 2026-12-23, and phases 7 and 8 on 2026-12-24 ("then do 8 and 7 in auto mode"). Phase 9 needs human approval to start. Work in order with one issue and PR per child. Record evidence, decisions, dates and updated links here as each phase ships. Do not schedule or automatically advance children.

## Phases

1. [Replay a bounded interferometer architecture review](../../../complete/2026/12/remodelling-pilot.md) — approved, [#934](https://github.com/PyAutoLabs/PyAutoBrain/issues/934) → [PR #935](https://github.com/PyAutoLabs/PyAutoBrain/pull/935) merged at 8e3015a. Gate A approved on 2026-12-22.
2. [Find recurring maintenance costs independently](../../../complete/2026/12/remodelling-discovery.md) — [#936](https://github.com/PyAutoLabs/PyAutoBrain/issues/936) → [PR #941](https://github.com/PyAutoLabs/PyAutoBrain/pull/941) merged at b114fe4 on 2026-12-23.
3. [Rank changes by demonstrated maintenance benefit](../../../complete/2026/12/remodelling-judgement.md) — approved, [#944](https://github.com/PyAutoLabs/PyAutoBrain/issues/944). Second case: Emcee and Zeus chain conversion. [PR #945](https://github.com/PyAutoLabs/PyAutoBrain/pull/945) merged at 43f3054 on 2026-12-23.
4. [Remember findings and human decisions](../../../complete/2026/12/remodelling-findings.md) — approved on 2026-12-23, [#946](https://github.com/PyAutoLabs/PyAutoBrain/issues/946) → [PR #947](https://github.com/PyAutoLabs/PyAutoBrain/pull/947) merged at dcff7a1 on 2026-12-24.
5. [Register the Remodelling review process](../../../complete/2026/12/remodelling-process.md) — approved on 2026-12-23, [#948](https://github.com/PyAutoLabs/PyAutoBrain/issues/948) → [PR #949](https://github.com/PyAutoLabs/PyAutoBrain/pull/949) merged at d6ed888 on 2026-12-24.
6. [Allocate bounded read-only reviews in Auto](../../../complete/2026/12/remodelling-shift-reviews.md) — approved on 2026-12-23, [#950](https://github.com/PyAutoLabs/PyAutoBrain/issues/950) → [PR #951](https://github.com/PyAutoLabs/PyAutoBrain/pull/951) merged at c6fafe0 on 2026-12-24.
7. [Report reviews in the shift digest and activity feed](../../../complete/2026/12/remodelling-digest.md) — approved on 2026-12-24, [#952](https://github.com/PyAutoLabs/PyAutoBrain/issues/952) → [PR #953](https://github.com/PyAutoLabs/PyAutoBrain/pull/953) merged at e4f400ea on 2026-12-24.
8. [Route explicitly approved findings to Growth](../../../complete/2026/12/remodelling-handoff.md) — approved on 2026-12-24, [#954](https://github.com/PyAutoLabs/PyAutoBrain/issues/954) → [PR #955](https://github.com/PyAutoLabs/PyAutoBrain/pull/955) merged at 738022f8 on 2026-12-24.
9. [Publish the dedicated Remodelling dashboard](remodelling_dashboard.md) — held
10. [Measure whether subsequent changes became simpler](remodelling_effectiveness.md) — held
11. [Extend review coverage one repository boundary at a time](remodelling_cross_repo_coverage.md) — held

## Decisions required

Gate A passed on 2026-12-22. Gate B: on 2026-12-23 the human asked for phases 4, 5 and 6 together ("Do 4 5 6 auto mode"), having been told that Gate B follows phase 4. That instruction came before the Gate B evidence existed, so the evidence was gathered and reported below, and the human then said to go ahead on 2026-12-24. Gates C and D are pending. At each gate record the human ruling and supporting evidence. A hold keeps later work paused.

- A after 1. Does the pilot distinguish genuine duplication from necessary differences and produce actionable evidence? Decide whether to continue or host reviews in an existing process.
- B after 4. Do distinct recurring costs justify a dedicated process beyond Homeostasis and existing reviews? Compare repeat findings, maintenance overlap and review burden.
- C after 7. Can Auto run bounded investigations reliably without crowding out recovery or generating review noise? Inspect mixed shifts, budget use and attribution before enabling handoff.
- D after 10. Do comparable later changes show less maintenance work with preserved behaviour? Require adequate evidence before expanding coverage.

## Operating model

Detect complexity accumulating across many individually reasonable AI-assisted changes. Inspect repeated fixes, pass-through layers, backend forks, special cases and configuration proliferation. Treat metrics as leads. A review may preserve everything.

Reuse the Physiology contract and Auto allocation. Keep discovery read-only. Homeostasis owns health repairs, Adaptation owns experiments and Heart owns readiness. Mind records intent and human decisions. Only an explicitly approved finding may become a refactor prompt for Growth through the existing development workflow. No independent merge authority.

Before proposing a change record callers, cost, smallest intervention, reason to leave alone and a measurable prediction. Preserve public imports, signatures, defaults, types, shapes, dtypes and physical conventions. Require known answers, justified tolerances, NumPy and JAX parity, gradient checks, tracing, JIT, compile and warm runtime, memory and inference checks where applicable. Explain exclusions. Missing evidence stays unknown. Require independent scientific review for ambiguous or high-risk semantics. Route behaviour changes separately.

Render the dashboard, activity feed and shift digest from common attributed records. Track each finding through decisions, Growth and subsequent comparable edits. Measure recurrence, change amplification, regressions, performance and investigation cost. Never reward volume, lines removed or a merge alone.

## Gate A evidence, 2026-12-22

[Phase 1 review](https://github.com/PyAutoLabs/PyAutoBrain/blob/7cbbc90b0e5a6b2db66e425c8bf1202cc235f47b/docs/concepts/remodelling.md) found no justified refactor at PyAutoArray 73fe33df and PyAutoGalaxy ea3412d0. The UV sign correction already shares the conversion. Keep the distinct phase signs. Nine offline tests passed, including a paired correction and different input frames. The serial Brain suite passed with 5,969 passes and 3 skips after an earlier parallel fixture failure. No numerical code changed.

The rule is narrow and recurring benefit is unproven. Recommend a second independently chosen historical case before considering recurring discovery. The human approved proceeding to phase 2 on 2026-12-22. The human subsequently authorised sharing with #932 for phase 2 only.

## Phase 2 evidence, 2026-12-23

The [discovery replay](https://github.com/PyAutoLabs/PyAutoBrain/blob/7e1b899f4cef72dd4ef2a192a397a094b1331cef/docs/concepts/remodelling.md) inspected 93 Python file revisions in 37 commits. It surfaced the two Sibson corrections among 19 pairs. Eleven pairs included tests. Broad line-ending churn yielded zero leads. Both reports reproduced byte for byte. The full serial suite passed with 6,096 passes and 3 skips. The human approved starting phase 3 only on 2026-12-23, with a test-file filter and a second historical case chosen by the human from two or three candidates.

## Phase 3 evidence, 2026-12-23

Test-file pairs no longer become leads. The Sibson replay gives 8 leads and excludes 11 pairs. For the second case, chosen by the human, a blind reviewer saw PyAutoFit history ending at a7f2aa98, before Emcee and Zeus shared their chain conversion. From 84 leads it proposed that pair first, held an NSS change that would alter behaviour, and preserved seven pairs. PyAutoFit aeadaae4 later confirmed the suspected NSS assertion failure. The rules were committed before the replay and corrected afterwards, as recorded in the docs on PR #945.

One case picked for a known cost does not show how often the method succeeds. Open question for the human: counting commits before confidence and impact can favour a minor change. Filed as [a held follow-up](remodelling_ranking_order.md). Fixes that reach only one copy are still not reported. Phase 4 remains held.

## Gate B evidence, 2026-12-23

A fresh reviewer read PyAutoGalaxy as it is now: 255 commits, 65 leads, no gaps, 840ffde0 to d7886d59. The 13 findings are in `batches/remodelling/findings.jsonl` and await the human's rulings.

- **Repeat findings.** Two proposals. The stored interferometer format is spelled out in both its writer and its reader, and two fields had been lost on reload (6c6c8755, 3119bdb2). Two analysis constructors only forward their arguments; removing them is safe but of low benefit. Nine pairs were preserved and two deferred. 52 leads were not assessed. About 19 leads came from four causes.
- **Maintenance overlap.** A text search of open Mind drafts found no prompt for either proposal. Homeostasis works from CI, noise, docstring and similar sources, none of which reads joint edits. The Refactor Agent ranks prompts that already exist and does not look for new ones.
- **Review burden.** The review used about 334,000 tokens and seven minutes. The reviewer guessed 20 to 30 minutes of human reading for the proposals, deferrals and bug note.
- **By-product.** A suspected bug, read and not run: `nfw_virial_mass_conc.kappa_s_and_scale_radius` chooses NumPy or JAX from mass and concentration only, so a traced redshift would reach NumPy. `xp_from` says to pass every parameter. Not filed.

**Assessment:** the costs are distinct from existing maintenance, but the case for a dedicated process is thin: two libraries reviewed, one of them a case chosen for its known cost, and one proposal here with real benefit. This supports an opt-in process that runs rarely. It does not support scheduling one. The human was given this evidence and told Gate B was theirs to rule on. On 2026-12-24 they answered "yes merge 947 then 5 and 6 when green", so phases 5 and 6 go ahead. The two PyAutoGalaxy proposals still wait for their own rulings.

## Phases 5 and 6 evidence

- **Phase 5** registers Remodelling (architecture orchestrator) with a read-only `review` executor that the registry never lets merge.
- **Phase 6** lets a brief opt in by naming reviews. One runs at a time, in room no task wants, within 45 minutes and 500,000 tokens. The process becomes `live`, so naming the block is the only switch.
- **For Gate C:** a review waits while any task claims its library, and unused share moves to busy processes. On 2026-12-23 PyAutoGalaxy and PyAutoLens were both claimed. Busy shifts may therefore run few reviews. No real shift has run one yet.

## Gate C evidence, 2026-12-24

Gate C follows phase 7 and is the human's to rule on. This is the evidence so far. **All of it comes from replayed shifts in tests. No real shift has run a review.**

- **Mixed work:** in a replayed shift with development, maintenance and a review, the review started no PR worker and took no lease. It held one session slot and gave it up when a task needed it.
- **Budget:** each review is capped at 45 minutes, 500,000 tokens and its process's share. Tests cover each cap, a stop that fails, an unreadable review and the end of the shift.
- **Attribution:** the digest and the feed agree on reviews, findings and tokens, and no work is borrowed from another process. A mismatch is published as a problem.
- **Known gap:** no test covers losing the note written straight after a session launches. A crash at that moment could leave a session the shift does not know about.
- **Open doubt:** a review waits while any task claims its library, and busy processes take unused share first. Busy shifts may run few reviews.

**Assessment:** the limits and accounting are ready for one real trial. They do not yet show that reviews are useful or affordable in a real shift. The cheapest real evidence is one shift whose brief names one review.

**Ruling:** none yet. On 2026-12-24 the human was shown this evidence and the advice to try one real shift first. Asked whether to merge phase 7 and then open and merge phase 8, they answered "Merge prm". That is the go-ahead for phase 8, not a Gate C pass.

**PyAutoGalaxy proposals, 2026-12-24:** the human ruled "yes approve the constructors, defer the table, file the test". The constructors are filed as a refactor prompt, the first real handoff. The `SparseTerms` table is deferred. The test the review suggested instead is filed as its own prompt. All three follow-ups shipped on 2026-12-24: the constructors (PyAutoGalaxy#916), the field test (#917) and the suspected NFW bug, which was real (#918).

**First handoff shipped, 2026-12-24:** the constructor refactor merged as [PyAutoGalaxy PR #916](https://github.com/PyAutoLabs/PyAutoGalaxy/pull/916), closing [#913](https://github.com/PyAutoLabs/PyAutoGalaxy/issues/913) ([record](../../../complete/2026/12/analysis-constructor-forwarders.md)). Whether later constructor edits are simpler is not yet known. The test ([#914](https://github.com/PyAutoLabs/PyAutoGalaxy/issues/914)) is built and its PR is not open yet. This does not rule on Gate C.
