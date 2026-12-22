# Homeostasis Recovery — autonomous Heart failure diagnosis, repair and restoration of operational health

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
- PyAutoHeart
- PyAutoMind
- PyAutoHands
Priority: high
Difficulty: large
Autonomy: supervised

## Background

Heart frequently goes RED during normal PyAutoLabs development.

At present, I often have to initiate a separate chat, ask an agent to
investigate the failure, supervise its repair and subsequently restore
Heart to a healthy state.

This is consuming my time and slowing down autonomous development.

Growth, Homeostasis and Adaptation can all be affected by Heart failures.
A RED verdict can restrict autonomous execution, prevent shipping,
require human acknowledgement and interfere with release readiness.

Although some Heart failures are already recognised by the maintenance
orchestrator, there is no sufficiently comprehensive end-to-end ownership
of recovery.

I want to delegate this responsibility to Homeostasis.

Heart should remain the independent authority on ecosystem health.
Homeostasis should be responsible for restoring that health when it
deteriorates.

## Objective

Introduce a dedicated Recovery mode within Homeostasis, coordinated by
Auto, that takes ownership of Heart failures from detection through
diagnosis, corrective action and independent verification of recovery.

My intended experience is:

- Heart goes RED.
- The failure is automatically identified and assigned an owner.
- Homeostasis investigates the underlying cause.
- Safe corrective action is undertaken within existing permissions.
- Where human authorisation is required, I receive a concise, evidenced
  request with a recommended action.
- Corrective development is completed through the appropriate workflow.
- Heart independently reassesses the ecosystem.
- Recovery is recorded and normal operation resumes where permitted.

I should no longer routinely need to initiate separate debugging chats
simply because Heart has gone RED.

## Architectural responsibilities

Preserve the following separation of responsibilities:

- PyAutoHeart measures health and owns the authoritative readiness verdict.
- PyAutoBrain coordinates recovery reasoning and execution.
- Homeostasis owns maintenance and operational recovery.
- Auto coordinates recovery priorities alongside other orchestrators.
- PyAutoMind tracks recovery tasks, decisions and lifecycle state.
- PyAutoHands owns packaging and release execution.
- Growth handles substantial systematic development arising from incidents.
- The human retains authority over consequential scientific, release and
  autonomy decisions.

Avoid introducing a separate Recovery orchestrator unless the initial
architectural assessment demonstrates a compelling reason.

Recovery should be an explicit operating mode and responsibility of
Homeostasis.

## Phase 1 — Comprehensive survey of existing Heart recovery

Investigate the existing implementation before proposing changes.

Review:

- Heart readiness verdicts and individual failure reasons.
- Current RED, YELLOW, STALE and unknown classifications.
- Heart monitoring and published feeds.
- Release validation and integration workflows.
- The existing review_release, verify_install and related skills.
- The existing maintenance writer and Heart failure classification.
- The existing fixable-dev, local-checkout, release-scope and human-only
  classifications.
- Existing Heart acknowledgement requirements.
- Scoped development shipping gates.
- Heart RED development overrides.
- Corrective-PR exceptions.
- Auto's shift launch and execution architecture.
- Homeostasis maintenance task admission and prioritisation.
- Existing recovery, repair, release and maintenance prompts.
- Historical Heart RED incidents and their eventual resolutions.
- The active Homeostasis dashboard and effectiveness epic.

Understand which capabilities already exist, which are underused and
which require new infrastructure.

Reconstruct a representative sample of previous Heart failures.

For each failure establish where possible:

- What triggered it.
- When it was detected.
- Whether it genuinely affected development or release readiness.
- What human intervention was required.
- How it was resolved.
- How long recovery took.
- Whether automation could have reduced the intervention.
- Whether the same failure has recurred.

Distinguish genuine software defects from stale evidence, local checkout
conditions, transient infrastructure failures and obsolete validation.

Produce an evidence-based assessment before finalising the architecture.

## Phase 2 — Recovery ownership and incident lifecycle

Introduce an explicit recovery lifecycle for actionable Heart failures.

A recovery incident should support states such as:

- Detected.
- Diagnosing.
- Cause identified.
- Corrective action planned.
- Awaiting human authorisation.
- Repair in progress.
- Corrective PR available.
- Awaiting merge.
- Awaiting validation.
- Recovery verified.
- Blocked.
- Escalated.
- Recurring.

Record:

- Stable incident identity.
- Original Heart verdict and exact failure reasons.
- Detection time.
- Last confirmed observation.
- Affected repositories and workflows.
- Relevant commits and validation runs.
- Suspected or established root cause.
- Assigned owner.
- Related Mind tasks.
- Related GitHub issues and PRs.
- Actions attempted and their outcomes.
- Outstanding decisions.
- Recovery evidence.
- Resolution time.

Ensure that the same continuing failure does not create a new recovery
task during every shift.

Group multiple symptoms under a single incident where the evidence
establishes a shared underlying cause.

Recognise when Growth, another maintenance worker or a human is already
addressing the failure.

Preserve the distinction between an individual incident being resolved
and the entire ecosystem returning to GREEN.

## Phase 3 — Automatic diagnosis

Develop a comprehensive, predominantly read-only recovery assessment.

When Heart is RED, Homeostasis should establish:

- Whether the verdict is current and authoritative.
- Whether the failure still exists.
- Whether fresher evidence is available.
- Which individual check first failed.
- Which downstream failures are consequences of that failure.
- Whether the failure is local, repository-specific or ecosystem-wide.
- Whether recent changes are implicated.
- Whether the cause is already known.
- Whether a corrective task or PR already exists.
- Whether the failure is transient or reproducible.
- Which repair and validation steps would establish recovery.

Inspect relevant CI logs, integration reports, workflow artefacts,
release-validation evidence and repository history where appropriate.

Reuse the existing diagnostic and review skills.

Avoid speculative attribution. Clearly distinguish established causes,
probable causes and unknown causes.

The initial diagnosis should proceed without requiring me to manually
launch a separate recovery conversation wherever existing permissions
allow.

A failure that blocks normal shift admission must still have a route
to permitted diagnostic assessment.

## Phase 4 — Recovery classification and playbooks

Design explicit recovery procedures for the major classes of Heart
failure.

### A. Stale or incomplete evidence

Examples:

- Outdated readiness snapshots.
- Missing validation results.
- Stale monitoring feeds.
- Previous failures superseded by successful runs.
- Incomplete CI evidence.

Determine which evidence refreshes can be performed automatically.

A stale or missing observation must never be treated as a successful
recovery.

### B. Local checkout and environment conditions

Examples:

- Main checkouts behind origin.
- Generated configuration drift.
- Manifest inconsistencies.
- Environment inconsistencies.
- Local installation problems.

Distinguish clean, safely recoverable conditions from active development
worktrees and human modifications.

Respect all existing worktree, branch and checkout protections.

Never discard changes, reset active worktrees or interfere with another
session's work to restore a health verdict.

### C. Transient infrastructure and CI failures

Examples:

- Intermittent GitHub Actions failures.
- Artifact availability races.
- Temporary infrastructure outages.
- Network failures.
- Expired or unavailable CI evidence.

Identify situations where a bounded retry is appropriate and authorised.

Prevent retry storms and repeated expenditure on deterministic failures.

Record retry outcomes and escalate persistent infrastructure problems.

### D. Software and workspace defects

Examples:

- Broken imports.
- Failing unit tests.
- Broken workspace scripts.
- Dependency incompatibilities.
- API mismatches.
- Packaging defects.
- Genuine numerical regressions.
- Configuration errors.

Route genuine corrective development through the appropriate existing
library or workspace workflow.

Require a reproducible failure, an appropriate regression test or
acceptance witness, relevant testing and independent review.

### E. Release integration and validation failures

This is a particularly important category because I frequently end up
investigating it myself.

Homeostasis should be able to investigate:

- Failed release integration stages.
- Failed wheel installations.
- Broken dependency combinations.
- Cross-library incompatibilities.
- Failed release rehearsal stages.
- Stale validation following development.
- Packaging and generated artefact inconsistencies.

Use existing release-review and verification infrastructure.

Identify the precise failing stage and underlying cause.

Determine which corrective action is necessary and which subsequent
validation will establish recovery.

Prepare the appropriate corrective tasks and human authorisation request.

Preserve the boundary between release validation, release recovery and
actual publication.

### F. Human-only failures

Examples:

- Scientific correctness decisions.
- Credentials and external access.
- Dependency policy changes.
- Changes to release requirements.
- Quarantine decisions.
- Destructive recovery actions.
- Production release execution.

Investigate as far as permitted, then present a concise recommendation
and the exact decision required from the human.

Avoid repeatedly escalating the same unanswered question.

## Phase 5 — Integration with Auto

Integrate Recovery mode into the existing Auto and Physiology
orchestration architecture.

When Auto is invoked, assess current Heart health before ordinary
task allocation where appropriate.

If Heart is RED:

1. Establish the authoritative current reasons.
2. Determine whether an existing recovery incident owns them.
3. Initiate permitted diagnosis or resume the existing recovery.
4. Establish which development activities are genuinely affected.
5. Allocate appropriate recovery priority and resources.
6. Continue independent work where existing policy permits.
7. Surface required human decisions as early as possible.
8. Record the recovery state in the shift digest.

A RED verdict should not result in a situation where all normal
automation is prevented from running and nobody assumes responsibility
for diagnosing the failure.

Design recovery ownership so that it persists across authorised shifts
and survives interruption, failed workers and incomplete validation.

Investigate how recovery should operate when Homeostasis has not been
explicitly allocated a share of a combined shift.

Investigate whether an explicit standalone Recovery invocation would
also be useful, for example:

/shift --recovery

or an equivalent command using existing conventions.

Respect session termination rules. Use durable incident records and
subsequent authorised invocations for continuation. Do not introduce
background agents, indefinite polling or persistent recovery loops
outside the approved execution architecture.

## Phase 6 — Heart RED autonomy policy and corrective development

Conduct a dedicated review of the current autonomy restrictions that
apply when Heart is RED.

There is a potential circular dependency:

- Heart reports a genuine software defect.
- The defect requires a corrective source change.
- Heart RED restricts autonomous shipping.
- Heart cannot recover until the corrective change is shipped and
  independently validated.

Review the existing corrective-PR exception and development-only
override in detail.

Prepare a proposal for a narrowly scoped corrective development
permission that could allow Homeostasis to prepare and, if subsequently
authorised under an explicitly approved policy, open a corrective PR
during Heart RED.

Consider requirements including:

- Exact identification of the current RED reason.
- Demonstrated causal relationship between failure and proposed fix.
- Current failure evidence.
- An appropriate regression test or acceptance witness.
- Strictly bounded corrective scope.
- Successful relevant testing.
- Independent adversarial review.
- No weakening of health measurements or release requirements.
- No unrelated development bundled into the corrective PR.
- Explicit audit records.
- Human merge authority.

Assess whether existing permissions already cover some of these cases.

Present separate options for:

1. Automatic diagnosis only.
2. Automatic diagnosis and local corrective preparation.
3. Human-authorised corrective PR creation under existing policy.
4. A future narrowly defined recovery permission for corrective PRs.

Do not implement changes to autonomy policy, release permissions,
Heart acknowledgement rules or RED overrides without a separate,
explicit human decision.

The initial Recovery implementation must operate within the existing
autonomy contract.

## Phase 7 — Independent recovery verification

A successful corrective PR is insufficient evidence of recovery.

After corrective action, determine which authoritative checks must
be repeated.

Depending on the incident, these may include:

- Unit tests.
- Workspace smoke tests.
- CI workflow results.
- Installation verification.
- Fresh wheel builds.
- Cross-library integration.
- Release validation.
- Readiness reassessment.

Use the existing permitted validation mechanisms and request human
authorisation for actions that require it.

Verify that new evidence corresponds to the corrected code, intended
repositories and relevant environment.

Record whether:

- The original failure is resolved.
- Related downstream failures are resolved.
- Other independent failures remain.
- Heart has returned to GREEN.
- The condition has subsequently recurred.

Only Heart can supply the authoritative health verdict.

Homeostasis must not mark the ecosystem healthy through its own
interpretation of incomplete evidence.

## Phase 8 — Recovery dashboard and digest

Coordinate with the active Homeostasis dashboard and effectiveness epic.

Introduce a prominent Recovery section near the top of the
Homeostasis dashboard.

When Heart is unhealthy, display:

- Current authoritative Heart verdict.
- Time since the failure was first observed.
- Active recovery incidents.
- Current owner and recovery stage.
- Identified root cause.
- Corrective action taken.
- Outstanding human decisions.
- Affected repositories.
- Impact on autonomous development.
- Links to failing workflows, evidence, issues and corrective PRs.
- Next required validation step.

Provide a clear recovery timeline showing progress from detection
through verified resolution.

When no recovery is active, show the most recent recovery, its cause,
resolution and duration.

Include a concise Recovery section in the Homeostasis digest and the
overall Auto summary.

I should be able to establish quickly:

- Why is Heart RED?
- Is somebody dealing with it?
- What has already been done?
- Is anything waiting for me?
- What is needed to restore normal operation?

Avoid duplicating the Heart dashboard. Link to its authoritative
evidence and provide the recovery-oriented interpretation in
Homeostasis.

## Phase 9 — Recovery metrics and historical reporting

Introduce persistent recovery effectiveness measurements compatible
with the Homeostasis historical metrics architecture.

Consider:

- Percentage of observed time Heart is GREEN, YELLOW, RED or unknown.
- Number of distinct Heart incidents.
- Mean and median time to diagnosis.
- Mean and median time to recovery.
- Recovery duration by failure category.
- Percentage of incidents recovered without human intervention.
- Human decisions and review minutes per incident.
- Incidents requiring manual development overrides.
- Shifts requiring manual Heart acknowledgement.
- Recurring failures within 7 and 30 days.
- Unsuccessful recovery attempts.
- Time spent waiting for validation.
- Worker sessions blocked by Heart.
- Development tasks delayed by Heart.
- Autonomous execution capacity lost to Heart failures.

Distinguish observed measurements from estimates.

Do not infer continuous historical health from occasional shift
snapshots without documenting the limitations.

Do not attribute unused capacity to Heart unless there is supporting
evidence.

Backfill historical incidents where sufficiently reliable records exist.

Use these measurements to establish whether Recovery is reducing my
workload and improving autonomous development throughput.

## Phase 10 — Prevention of recurring incidents

Recovery should progressively reduce future recovery demand.

Identify recurring failure modes and determine whether they indicate:

- Missing regression coverage.
- Inadequate integration checks.
- Weak release preflight validation.
- Repeated infrastructure races.
- Environment or dependency drift.
- Incomplete cross-library compatibility checks.
- Problems with the health collection infrastructure itself.

Where a systematic improvement is justified, propose an appropriate
Growth or Homeostasis development task.

Link the proposed preventative work to its historical incidents.

Track whether the failure recurs after preventative measures ship.

Avoid repeatedly applying temporary fixes to a known systematic problem
without surfacing the underlying issue.

## Safety and governance principles

The purpose of Recovery is to restore genuine software health.

Under no circumstances should the recovery process achieve a healthy
verdict by:

- Suppressing genuine errors.
- Weakening scientific acceptance criteria.
- Relaxing test tolerances without scientific justification and approval.
- Removing failing tests to clear a gate.
- Increasing timing budgets to conceal regressions.
- Silently quarantining failures.
- Disabling health checks.
- Falsifying or manually overriding readiness evidence.
- Treating stale or missing evidence as success.
- Bypassing release requirements.
- Inventing human acknowledgements or authorisations.
- Automatically publishing packages or executing production releases.

Preserve independent review and authoritative Heart verification.

Respect all existing approval, worktree, repository ownership, release
and autonomy policies unless explicitly changed through a separate
approved policy decision.

## Success criteria

I should be able to:

1. Launch Auto without first having to investigate every Heart failure
   in a separate chat.
2. See that every actionable Heart RED reason has a recovery owner.
3. Receive an automatic diagnosis of the failure wherever permitted.
4. Have routine recovery actions performed within existing permissions.
5. Receive a specific, evidenced authorisation request when required.
6. Review corrective changes without supervising the entire debugging
   process.
7. Continue unrelated development where permitted.
8. Track active recovery through the Homeostasis dashboard.
9. See independent confirmation that the original failure is resolved.
10. Establish whether recovery times and human involvement are decreasing.
11. Understand how much autonomous development is being delayed by Heart.
12. See recurring failure modes translated into preventative development.

The long-term ambition is that Heart going RED becomes an incident
managed by the organism itself, with my involvement concentrated on
genuine decisions and approvals.

## Execution instructions

Treat this as a substantial, high-priority multi-phase epic.

Begin with a comprehensive architectural survey and historical incident
assessment.

Coordinate with the active Homeostasis dashboard epic and any ongoing
Growth, Physiology, autonomy or release infrastructure development.

Produce:

- A current-state assessment.
- A historical failure taxonomy.
- A proposed Recovery architecture.
- A clear responsibility and permission matrix.
- An incident lifecycle and persistence design.
- An implementation sequence.
- Appropriately sized child prompts in PyAutoMind.
- Acceptance criteria and replay-based tests for each phase.
- A separate proposal for any necessary autonomy policy changes.

Prioritise an early useful release containing:

1. Automatic Heart RED assessment and diagnosis.
2. Persistent recovery ownership and incident deduplication.
3. Identification of the exact human decision required.
4. Integration with the Auto launch and shift digest.
5. Recovery reporting on the Homeostasis dashboard.
6. Independent verification of completed recovery.

Use historical Heart failures as replay fixtures to demonstrate how
the proposed system would have handled real incidents.

Defer more sophisticated automated corrective permissions until the
existing recovery capability is proven and separately approved.

Present the architectural plan for my approval before implementation.
Follow the normal PyAutoLabs development and shipping workflows for
each approved phase.

<!-- filed 2026-12-22 by start_dev, human request verbatim; architecture plan approved by the human in chat 2026-12-22 ("Approve the plan") -->

# Approved plan (2026-12-22)

Status: **approved by the human in chat, 2026-12-22**. Section 7 (policy) is NOT part of the approval.
Epic prompt (your request, verbatim): `PyAutoMind/draft/feature/pyautobrain/heart_recovery_epic.md`.
Date: 2026-12-22. All times are UTC.

## 1. The plan in brief

- **What is missing is ownership.** Homeostasis already classifies every Heart reason. It only files work for software defects it can key. A failed release validation becomes one line in the brief, "human: /review_release", and nobody owns it. On 21 December both shifts recorded `Filed: none` for exactly that.
- **We add a Heart incident record**, kept in PyAutoMind, that survives between shifts. Each incident has an owner, a cause, a next step and, if needed, one question for you.
- **The first diagnosis is ordinary code, not an agent.** It runs when a shift is composed, before the launch gate, so a RED verdict cannot stop it. It needs no new permission.
- **An incident closes only on a newer passing run** that contains the fix. Heart alone still says GREEN.
- **The early release is phases 1 to 6** and stays inside the current autonomy rules.
- **The policy change most worth considering is not corrective PRs.** It is permission to re-run validation once after a fix has merged (section 7).

Tier and merge mode: effective level: supervised; merge mode: human /prm (every phase).

## 2. What the history shows

I had 18 RED incidents reconstructed, from 17 September to 22 December.

| Class | Incidents | Typical cause |
|---|---|---|
| Obsolete validation | 5 | A library value or default changed on purpose; pinned numbers downstream did not follow |
| Software defect | 5 | Broken import, bad prior handling, strict API change |
| CI race or infrastructure | 4 | Tests that depend on the clock; a runner image change |
| Release integration or packaging | 2 | Thread-pool deadlock; Colab bootstrap |
| Stale evidence | 1 | Heart cited a CI run from April |
| Local checkout | 1 | Main checkouts behind origin |

What this means for the design:

1. **Most REDs are real work.** 14 of 18 needed a development fix. Only 2 needed just a rerun or a refresh, and 2 are unknown. Diagnosis and routing matter more than retries.
2. **RED outlives its fix.** In 3 of 18 the fix had merged and Heart stayed RED because nobody re-ran validation. In the 19 December case the fix merged at 09:59 and the next validation started at 02:30 the following night, about 16.5 hours later.
3. **The same sentence hides different failures.** On 21 December `release validation FAILED (stage integrate)` meant pinned-value failures in the morning and a broken import in the evening. Matching on the text would have merged two incidents into one.
4. **One RED can have several causes.** 26 November had 11 failures needing several fixes.
5. **Baseline to beat:** RED for about 200 of 1,345 hours since 27 October (15%), in 11 windows, median 18.8 hours.

Limits: classes are a judgement; early durations can be off by a day; your active time was never recorded, only elapsed time; laptop-only REDs are undercounted.

## 3. What exists and what is missing

| Capability | Today | Where |
|---|---|---|
| Classify each Heart reason | Exists | Brain `agents/conductors/batch/_green.py` |
| File software defects, deduplicated | Exists | `_green.py`, `_maintain_write.py` |
| Own release, human-only and laptop reasons | **Missing**: text only | |
| Record that persists across shifts | **Missing**: `first_seen` restarts each day | |
| Automatic diagnosis | **Missing**, parts exist | Hands `aggregate_results.py`, Brain `_sweep.py`, `stage_failure_summary.py` |
| Check that a merged fix worked | Exists for development fixes; release checks "can never be confirmed" | Brain `board/_homeostasis_recovery.py` |
| Stable reason identity in Heart's feed | **Missing**: keys exist inside Heart but are not published | Heart `readiness.py`, `dashboard.py` |
| History of the verdict | **Missing**: README keeps colour and score only | |

Two findings change the shape of the request:

- **The circular dependency in your Phase 6 has mostly gone.** Since November the development ship gate looks only at red `main` CI in the repos a branch touches and the repos that depend on them. A failed release validation is shown but does not block. A replay of 268 past ships under that gate left 6 blocked (2.2%).
- **"Recovery" is already taken.** The dashboard epic uses it for "did this merged fix work?". I suggest **Recovery** for the operating mode and **Heart incidents** for the records and the page section.

## 4. Architecture

No new orchestrator. Recovery is a mode of Homeostasis that runs whether or not Homeostasis has a share of the shift.

```
Heart (sole verdict) ──► read at shift compose, or by /shift --recovery
                              │
                              ▼
                  match or open a Heart incident ◄──► PyAutoMind record
                              │
                              ▼
              first-pass diagnosis (code, read-only)
                              │
        ┌─────────────┬───────┴────────┬──────────────────┐
        ▼             ▼                ▼                  ▼
   refresh or     Mind task via    one question      evidence-only:
   safe pull      the writer       for you           wait for a run
        └─────────────┴───────┬────────┴──────────────────┘
                              ▼
              newer passing run contains the fix
                              ▼
          incident verified; Heart gives its own verdict
```

### Identity
- An incident is keyed on **cause**, never on Heart's sentence.
- For CI: repo + workflow + failing test or script.
- For release validation: the set of failing scripts and their error signatures, read from the run's own report. `verify_install` failures also need the check letter, which Heart's saved report drops, so diagnosis reads the run's artifact.
- One Heart reason may open several incidents. Several reasons may join one, but only on evidence of a shared cause.
- The same cause returning after it was verified opens a new episode, linked to the old one.

### Lifecycle
`detected → diagnosing → cause known → awaiting you → repairing → PR open → awaiting validation → verified`, plus `blocked`.

This differs from your list in one way: **escalated** and **recurring** are marks on an incident, not stages, because an incident can be recurring and awaiting merge at once. "PR available" and "awaiting merge" are one stage.

### Record
`PyAutoMind/batches/incidents/incidents.jsonl`, one row per incident, with a readable page rendered beside it. The existing Mind writer already supports this format and path, so it needs no new write route. Each row holds your Phase 2 fields, plus where the verdict was read from: the published feed and the laptop can disagree, and did today (feed GREEN, laptop RED for "behind origin").

### Diagnosis
First pass, code only: fetch the failing run's report; list scripts, errors and failure class; find the last passing run; list the PRs merged between the two; look for an existing Mind task, issue or PR; mark the cause **established**, **probable** or **unknown**.

Second pass, only when the first leaves the cause unknown: a read-only worker started from your chat, bounded, returning a cause and a recommended next step.

### When it runs
- Every `/shift`, before task allocation, whatever the shares.
- `/shift --recovery`: the same steps alone, with no shift launched.
- The Homeostasis page already rebuilds every two hours by day. It will show a RED reason that has no incident yet as **unowned**, with the first-pass evidence.

**Limit to accept:** no background agents means a RED at 03:00 is *shown* within hours but *owned* only at your next `/shift`.

## 5. Permissions under today's rules

| Action | Homeostasis alone | Needs you |
|---|---|---|
| Read Heart, logs, artifacts, history | Yes | |
| Open, update and close incidents | Yes | |
| Refresh Heart's feed (`heart-health.yml`) | From chat only: current practice, not a written rule | |
| Pull a main checkout that is clean, on `main`, unclaimed and only behind | Yes, fast-forward only | Anything dirty, claimed or diverged |
| File a corrective task | Yes | |
| Corrective PR when the touched repos' `main` CI is green | Yes, normal workflow | Merge, per tier |
| Corrective PR when that CI is red | Prepare it | Your live authorisation; the exact reason is quoted for you |
| Re-run Release Integrate or a failed CI job | Prepare the command | Yes |
| Rehearsal, release, quarantine, re-baselining, credentials | Prepare the evidence | Yes |
| Shift launch while RED | | Your `heart-ack`, unchanged |

An incident never counts as an acknowledgement. Each question goes to the existing questions inbox once, and is not asked again while unanswered unless the evidence changes.

## 6. Phases

Each phase is its own Mind prompt, issue and PR. I will file the prompts when you approve this plan. "Replay" means running the code on saved evidence from a real incident.

| # | Phase | Repo | Done when |
|---|---|---|---|
| 1 | **Save the evidence.** Replay fixtures from 8 real incidents, with the taxonomy | Brain | Each fixture records its source run and expected class, cause and owner |
| 2 | **Heart publishes identity and history.** Add `reasons_detail` (id, key, repo, workflow, run, time) and a transition log | Heart | Verdicts are identical before and after on every existing test state; two readings of one failure give the same id |
| 3 | **Incident record.** Store, identity, lifecycle | Brain, Mind | 21 Dec replays as two incidents, 26 Nov as several; the same failure on three shifts gives one |
| 4 | **First-pass diagnosis** | Brain | On the fixtures, the known culprit PR is on the suspect list, or the result says "unknown"; never a wrong "established" |
| 5 | **Auto integration.** Compose step, `/shift --recovery`, your question, digest section | Brain | With RED and no Homeostasis share, every RED reason still ends with an owner and a next step |
| 6 | **Verification and dashboard section** | Brain | 19 Dec replays as "fixed, awaiting validation"; a run still in progress, or missing evidence, never closes an incident |
| | ***Early release ends here*** | | |
| 7 | **Playbooks** for classes A to F, reusing `/review_release`, `verify_install` and the ship workflows | Brain | Each class replays to the right action; no playbook touches a dirty or claimed checkout |
| 8 | **Metrics and backfill** | Brain | Durations carry "measured" or "estimated"; unknown time stays unknown |
| 9 | **Prevention.** Recurring causes become linked proposals | Brain, Mind | A second episode of one cause proposes prevention, and its recurrence is then tracked |

First prevention candidate: **pinned values that do not follow a deliberate library change**, the largest repeating cause (3 of 18, with two more seen outside the sample).

**Order and conflicts**
- Phase 2 goes first. PyAutoHeart is free, and verdict history not recorded now is lost for good.
- PyAutoBrain is held by the fairer-order PR (PyAutoBrain#918), which waits for tomorrow's six-task trial shift to be composed. The Brain phases start after it merges.
- Phase 1 has a deadline: October artifacts start expiring on 30 December. The saved reports (756 KB) exist only on this laptop. If #918 is still open by then, I will copy the evidence somewhere safe first.
- PyAutoHands needs no change in the early release. One gap to confirm in phase 7: from the code, a rehearsal that fails before integration never turns Heart RED.

## 7. Separate proposal: autonomy policy

**Not part of this approval.** Nothing below is implemented without its own dated decision from you.

Your four options for corrective work:

| Option | Assessment |
|---|---|
| 1. Diagnosis only | Early release; allowed today |
| 2. Diagnosis and local preparation | Phase 7; allowed today |
| 3. Corrective PR you authorise, existing exception | Works today; Recovery supplies the quoted reason and evidence |
| 4. New standing permission for corrective PRs | **Not recommended yet.** The scoped gate leaves few cases that need it |

Three narrower changes look more useful:

- **P1. Re-run Release Integrate once per merged fix.** Only for workspace-side fixes, on the same wheels, with no rehearsal and no release. It targets the 3 incidents where RED outlived its fix. **I recommend deciding this after phase 6.** The rules are silent on it today, so I treat it as needing you.
- **P2. Re-run a failed `main` CI job once** when diagnosis marks it a clock or timing failure. A second failure counts as real.
- **P3. Make `start_dev --auto` read Heart by repo at the door.** It currently parks on any RED, while the ship gate behind it only looks at the touched repos.

## 8. What Recovery will never do

Remove or weaken a test, tolerance, budget or health check; quarantine without you; write a `heart-ack`; treat missing or stale evidence as a pass; reset or clean a checkout; publish or release. Phase 7 tests these as refusals.
