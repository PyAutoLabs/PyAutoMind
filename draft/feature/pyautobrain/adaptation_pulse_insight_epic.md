# Adaptation — likelihood properties, gradients and inference experiments

Type: feature
Target: pyautobrain
Difficulty: large
Repos:
- PyAutoBrain
- PyAutoMind
- PyAutoPulse
- PyAutoInsight
- PyAutoScientist
- autolens_profiling
- autofit_profiling
- pyautolabs.github.io
Autonomy: supervised
Consequence: judge

Never issue this file. It is the ledger for epic `adaptation-pulse-insight`; each phase is its own prompt, issue and PR.

## Phases

1. [Record every Adaptation experiment](../../../complete/2026/12/adaptation-experiment-record.md)
2. [Give every likelihood a stable evidence row](../../../complete/2026/12/pulse-probe-contract.md)
3. [Show gradients on Pulse from the existing records](../../../complete/2026/12/pulse-gradient-section.md)
4. [Cards for small local experiments](../../../complete/2026/12/adaptation-local-cards.md)
5. [Measure likelihood properties](../../../complete/2026/12/lens-likelihood-properties.md)
6. [Measure gradient smoothness at more than one point](../../../complete/2026/12/lens-gradient-continuity.md)
7. [Show likelihood properties on Pulse](../../../complete/2026/12/pulse-likelihood-properties.md)
8. [Run bounded inference experiments](../../../complete/2026/12/insight-local-experiments.md)
9. [Schedule runtime, property and gradient experiments](../../../active/pulse_experiment_cards.md)
10. [Run Pulse and Insight independently](adaptation_tracks.md)
11. [Enforce limits and run on small machines](adaptation_mobile.md)
12. [Publish a Pulse digest and an Insight digest](adaptation_digests.md)
13. [Publish the Adaptation dashboard](adaptation_boards.md)
14. [Link Adaptation from the Cockpit and PyAutoScientist](adaptation_physiology_links.md)
15. [Adaptation finds its own experiments](adaptation_propose_experiments.md)
16. [Pair PyAutoFit likelihoods with the same checks](../autofit_profiling/fit_likelihood_probes.md)

Filing order is not start order: see "Order around Heart recovery" in the plan. Shortest useful route: 1, 2, 3.

## Log

- 2026-12-22: audit done, previews approved, plan filed on the human's word ("File the plan"). The 11 earlier drafts were rewritten in place and renumbered; phases 1, 3, 4, 14 and 15 are new. No phase started.
- 2026-12-22: the human launched three phases in auto mode ("do 3 phases in auto mode"): 1, 2 and 3. Each ends at an open PR for the human's /prm; 3 is stacked on 2.
- 2026-12-22: phases 1, 2 and 3 at PR-open, each with a clean independent review: PyAutoBrain#928 then PyAutoMind#657 (phase 1), PyAutoPulse#115 (phase 2), PyAutoPulse#116 (phase 3, merges after #115).
- 2026-12-22: finding, needs the human's decision before phase 10: the 2026-12-21-pm shift ran no experiment because a campaign step costs 30 review minutes and named tasks had used 41 to 45 of the 45 allowed. Adaptation's share does not cover review minutes, so this will recur. Options: set aside review minutes for Adaptation, or charge small experiments less than 30.
- 2026-12-22: for phase 5: a property probe or metric may not have "score" in its name (the no-overall-score rule), and `DAY_ZERO_EXCLUDED` in autolens_profiling must gain `properties` first.
- 2026-12-22: phases 1, 2 and 3 merged on the human's word ("Merge when green") and closed out.
- 2026-12-22: phase 4 started in auto mode on the human's word ("Start phase 4"): https://github.com/PyAutoLabs/PyAutoBrain/issues/929.
- 2026-12-22: phase 4 PRs open, reviewed CLEAN: PyAutoPulse#117 and PyAutoInsight#56 first, then PyAutoBrain#930 (re-run its tests once both are merged). `brief --check` shows a held step; `brief --new --campaigns` does not yet.
- 2026-12-22: phase 4 merged on the human's word ("Prm") and closed out.
- 2026-12-22: phases 5, 7 and 8 started in auto mode on the human's word: autolens_profiling#570, PyAutoPulse#118, PyAutoInsight#57. Phase 9 waits for 6. Phase 5 commits no real records until the human agrees its tolerances.
- 2026-12-22: human ruling for phase 6 ("yes to both"): keep the 1e-4 gradient tolerance, and add a second, ordinary test point for each likelihood. Phase 6 follows phase 5, which changes the same files.
- 2026-12-22: phase 8 PRs open, reviewed CLEAN: PyAutoInsight#58 (verdict proposal, "consistent", awaits the human ruling) first with a merge commit, then #59. The larger RAL task was left out: the runner allows one NSS setting for that problem.
- 2026-12-22: phase 8 merged on the human's word ("prm the phase 8 PRs") and closed out. The verdict still awaits the human ruling.
- 2026-12-22: phase 7 PR open, reviewed CLEAN: PyAutoPulse#119. The page shows no results until phase 5 records exist.
- 2026-12-22, human rulings in chat:
  - "agree the limits the reviewer agrees with": roughness 1e-3, curvature asymmetry 1e-3 and rounding floor 64 for every likelihood; repeat 1e-6 for weak lensing and source-plane point source; mock bias 3 standard errors for weak lensing only. The fixed constants of the finer sampling were not ruled on.
  - "skip gaussian-only checks for Stable, as you suggest": a prior-limits check that cannot apply is left out of "Stable?".
  - 'change it to "Not yet" when it isn't smooth': the gradient advice, when the smoothness check has failed.
  - "prm phases 5 and 7 when green", then "publish the first two results once everything is merged".
- 2026-12-23: phases 5 and 7 merged (autolens_profiling#574, PyAutoPulse#119) and closed out. The first two results were published the same day (autolens_profiling#577): weak lensing is Stable, Smooth and Agrees; the source-plane point source is Stable, Rough and Unclear, so its gradient advice is "Not yet". **Next: phase 6.**
- 2026-12-23: phase 6 started in auto mode on the human's word ("Phase 6 and 7 auto mode"): https://github.com/PyAutoLabs/autolens_profiling/issues/579. Phase 7 was already merged, so the human chose phase 9 to follow it.
- 2026-12-23: phase 6 PR open, reviewed CLEAN: autolens_profiling#581. Found: the Gaussian-light gradient is wrong only at the perfectly circular point; the certified image-plane solvers pass at both points, where the older solver's likelihood is flat steps. For phase 9: Pulse shows one point only, so it needs the second point, the causes, "checked at one point" reworded, and "Not checked" corrected for a NaN gradient at the second point.
- 2026-12-23: phase 9 started in auto mode: https://github.com/PyAutoLabs/PyAutoPulse/issues/121. Its Pulse part comes first; publishing the first experiments waits for autolens_profiling#581.
- 2026-12-23: phase 6 merged by the human ("Merge it"): autolens_profiling#581, a34f1f205. Next for phase 9: autolens_profiling publishes both points, then the first experiments.
- 2026-12-23: phase 9 Pulse half PR open, reviewed CLEAN: PyAutoPulse#122. It merges before the autolens_profiling half. The campaign `laptop-checks` stays parked until the human makes it active. Merged by the human the same day ("Merge it"), 65f6adae5.
- 2026-12-23: phase 9 autolens_profiling half merged by the human ("Merge it"): autolens_profiling#582, 24050efbb. Left: the human makes `laptop-checks` active, then one property and one gradient experiment run and reach Pulse.
- 2026-12-23: paused before any experiment result, because the laptop was being turned off. The human had approved "Run and merge": run the first two experiments and merge both PRs if the review is clean and checks are green; stop and ask if a run fails or looks wrong; publish a "no" or "unclear" too. The Sibson experiment was left for later. To resume, on the laptop with its GPU, in `PyAutoLabs-wt/pulse-experiment-cards` (branches `feature/laptop-checks-first-results`, empty):
  1. PyAutoPulse PR: in `campaigns.yaml` set `laptop-checks` to active and `mge_gradient_wrong_only_at_circle` to ready.
  2. Run the commands in PyAutoPulse `tasks/properties_same_on_gpu.md` and `tasks/mge_gradient_wrong_only_at_circle.md`, one at a time (about 15 minutes).
  3. Judge by each card's rules, rebuild the catalogue, open the autolens_profiling results PR, review, merge on green.
  4. Refresh Pulse, check both results on the live page, close PyAutoPulse#121 and this phase. Then ask about deleting the leftover folders `lens-gradient-continuity` and `pulse-experiment-cards`.
- 2026-12-25: a cloud session ran `mge_gradient_wrong_only_at_circle` (autolens_profiling#583) and Insight's `nss_release_paired_review` (autofit_inference#26); both merged on the human's word. The other approved Pulse experiment, `properties_same_on_gpu`, was not run (no GPU). Pulse does not show the gradient result, because its catalogue has no cloud machine type.
- 2026-12-25: human direction for phase 15: software, not science; likelihood speed, samplers and likelihood checks; when no task is ready Adaptation chooses its own. This settles decision 5 ("Who chooses experiments"). Recorded in [the phase 15 draft](adaptation_propose_experiments.md).
- 2026-12-25: phase 15 built in auto mode on the human's word ("build the Adaptation suggestion command do all of 15 auto mode"), PR open: https://github.com/PyAutoLabs/PyAutoBrain/pull/968. `adaptation suggest` ranks what to try next. A brief that names `pulse:self-directed` or `insight:self-directed` lets a shift take the top suggestion once no planned task it names is ready. Independent review done, its findings fixed. Not yet tried in a real shift.
- 2026-12-25: PyAutoBrain#968 (phase 15) merged by the human's word. First self-directed 90-minute cloud session run the same day from `adaptation suggest`. Results: autolens_profiling#586. Library change: PyAutoArray#788 (draft). Both wait for the human. Questions answered:
  - `speed-imaging-delaunay-cpu-reconstruction-solve-blas`: **yes**. A block start for the CPU positive-only solve makes the Delaunay `euclid` call about 47% faster with the same answer.
  - `speed-group-rectangular-cpu-curvature-matrix-f-numba`: **unclear**, 6% faster from accumulating in the image plane. Dropping negligible PSF pairs gives 14%, but only for a Gaussian PSF, so no library change.
  - Lesson: the library memoises by parameter value (deflections, operated light matrices, the solver seed), so a paired timing must empty those memos before every call.
  - Lead, not tested: `psf_weighted_data` is rebuilt on every call; the data vector is about 20% of the group rectangular call.
- 2026-12-25: autolens_profiling#586 merged on the human's word. PyAutoArray#788 stays an open draft ("good research but not ready for merge it needs more expansive research"); plan in `draft/research/autoarray/nnls_block_start_wider_tests.md`.
- 2026-12-25: solo sessions can record what they tried (`adaptation record`): PyAutoBrain#969, merged on the human's word. The three experiments of that day are recorded with it.
- 2026-12-25: solo session on the wider solver tests, autolens_profiling#588, PR open for the human. Outcome no: #788 is not ready. Found a solver fault on the way (`complete/2026/12/fnnls-stops-before-the-solution.md`). Lesson: test a warm start on good seeds too; the first tests only met poor ones.
- 2026-12-26: PyAutoArray#788 merged on the human's word, then tested in a whole Nautilus search: 13% saved, nearly all early. Profiling the late models gave PyAutoArray#794, about 19% off a late imaging Delaunay model. #794 and the research (autolens_profiling#591) merged on the human's word: `complete/2026/12/evidence-determinants-reuse-solver-factor.md`. Next lead: the positive-only solve, now the largest cost.
- 2026-12-26: The positive-only solve is done. PyAutoArray#795 (4 to 7% off late imaging Delaunay models, 12 to 16% off interferometer ones) and the research (autolens_profiling#593) merged on the human's word: `complete/2026/12/cpu-solver-corrects-wrong-values-together.md`. Little is left in that solver for late models, so the next task should pick another cost.
- 2026-12-26: Lesson for solo sessions: run the autolens_profiling tests against a PyAutoArray change before proposing it. #794 and #795 each broke them on `main`. autolens_profiling#595 stops moved lines from doing so (`complete/2026/12/xla-stage-map-names-library-functions.md`).

## Plan (2026-12-22)

Previews: `adaptation_dashboard_preview.html` and `pulse_sections_preview.html` in `Science/scratch/adaptation_epic_2026-12-22/` (laptop only). The second holds both Pulse sections, so their rows can be compared.
Full audit evidence, with file and line references: `audit/` in the same folder.

#### 1. The answer in brief

- **Keep one Adaptation orchestrator with two programmes.** Pulse and Insight already share selection, execution, review and evidence code, and each can already run alone. Splitting them would copy that code. I found no reason to separate them.
- **Very little research has run so far.** Two shifts have included Adaptation. One ran a single Insight experiment. The other gave it 10% and it ran nothing, with no reason recorded. Pulse has never run one.
- **Record results before drawing them.** Outcomes, findings, resulting changes and computing time are not stored as data. This needs a new first phase.
- **Gradients are further along than the drafts assume.** All 40 likelihood and instrument pairs already have a gradient record, though the cluster image-plane one is for the older solver. The Pulse page hides them.
- **Mobile is a bigger job than drafted.** Cards cannot describe a small local run, and most limits are only written instructions.
- **Heart recovery can continue alongside.** Only four of the phases below need to wait for it.

#### 2. What the audit found

| Area | Today | Missing |
|---|---|---|
| Running a planned experiment | Works: plan, run, results PR, your merge | Never yet taken through to a verdict and your ruling |
| Choosing experiments | You name the campaign | No search for gaps, no ranking by value and cost, no sign of diminishing returns |
| Work ready now | 3 of 46 tasks have complete cards | 2 need RAL or a GPU; the third has already run and needs only its verdict |
| Gradients | 77 records, 23 likelihoods; 12 pass, 65 fail | Not shown on Pulse; one test point each; 73 predate later fixes |
| Likelihood properties | A hazards framework in `autolens_profiling`, 12 findings | Not tied to registered likelihoods; nothing reaches Pulse |
| PyAutoFit likelihoods | Search timings on about four toy problems | No per-likelihood records; needs a newer record format first |
| Limits | Tokens, sessions, merges and RAL hours enforced | Run time, memory, threads and evaluations are not |
| Dashboard parts | Theme, activity card, charts and publishing can be reused | The Homeostasis reader ignores shifts without maintenance |

**A failed gradient check often does not mean a wrong gradient.** Of the 40 pairs, 6 match. 26 have a rough or noisy likelihood, 2 are flat over tiny steps, 1 differs between CPU and GPU, and 5 Gaussian-light cases fail at a special test point (a perfect circle). For one of those 5, Hubble imaging, the gradient is known to agree once moved slightly off that point.

**The first experiment was too small to settle its question.** It judged 22 of 30 planned runs and accepted 12. The audit calculates that a real fall from 63% to 40% would still have read as "consistent" about 55% of the time. Cards should state in advance how many runs are enough.

#### 3. Recommended design

##### Who owns what

| Information | Owner |
|---|---|
| Raw results and the code that made them | Project repositories |
| Campaigns, findings, open questions, decisions | Pulse or Insight |
| What Adaptation tried, its cost and what followed | One record in PyAutoMind, one row per experiment |
| Lessons that apply beyond one organ | PyAutoMemory |

Insight has no `knowledge/` folder today; phase 8 adds one.

##### The experiment record

One row per experiment: programme, area, question, start and finish, machine, tokens, CPU and GPU time, peak memory, proposed outcome (**yes / no / unclear**), finding, evidence links, your ruling, and what changed as a result. Unknown values stay unknown. An experiment used by both programmes is owned by one and linked from the other, so it is never counted twice.

##### The measurement contract

- Extend the current Pulse format with optional fields, so old records stay valid.
- One row per likelihood and instrument, shared by runtime, properties and gradients.
- Show the optimal set-up, and label any other. CPU speed reuses Pulse's Est. 12 CPU column (one-core numba time divided by 6). JAX CPU times already use 8 cores and are not divided again.
- 46 of the 77 gradient records use the optimal set-up: 34 of 40 on GPU and 12 of 37 on CPU. The optimal CPU set-up for pixel-based models is numba, which has no gradients.
- Each measurement says: passed, failed, inconclusive, unsupported or not measured. "Expected" or "unexpected" is recorded separately.
- No overall score.
- Pulse must accept the new fields before any project publishes them, and property records must not disturb the frozen runtime baselines.

##### The standard property checks

| Check | Evaluations | Applies to |
|---|---:|---|
| Same answer twice, alone and in a batch | about 30 | all |
| Returns a value across the prior | 256 | all |
| Behaviour at parameter limits | about 4 per parameter | all with limits |
| Smoothness along three directions | 246 | all |
| Mock data at the true model | 32 | all with a simulator |
| Local shape and parameter degeneracy | 2 gradients per parameter | smooth JAX models only |

That is about 600 to 650 evaluations. At recorded speeds:
- weak, point-source, cluster and most Gaussian-light models take under a minute on 8 CPU cores, plus compiling
- most pixel-based models take 3 to 31 minutes on one core, without gradients
- the largest need RAL

One-core JAX times have not been measured.

#### 4. Phases

Each is its own prompt, issue and PR. "Was" gives the existing draft it replaces.

| # | Phase | Repositories | Was | Done when |
|---|---|---|---|---|
| 1 | **Record every experiment** | Brain, Mind | new | Both past shifts are filled in from the saved counters; a shift that runs nothing says why |
| 2 | **Extend the Pulse format** | Pulse, autolens_profiling | 3 | Old summaries validate unchanged; a new record does not disturb a runtime baseline |
| 3 | **Gradients section on Pulse**, from existing records | Pulse | half of 7 | All 40 rows show cost, result and reason, from the optimal set-up or labelled; works on desktop and phone |
| 4 | **Cards for small local experiments** | Pulse, Insight, Brain | part of 2 | A card can state "no RAL", its time, memory and evaluation limits, and how many runs are enough |
| 5 | **Likelihood property checks** | autolens_profiling | 4 | Built on the hazards code; smooth, jumping and broken test cases are each told apart |
| 6 | **Gradient smoothness and new test points** | autolens_profiling | 5 | Quadratic, near-zero, kinked and wrong-gradient cases are told apart; old records stay valid |
| 7 | **Likelihood Properties section on Pulse** | Pulse | rest of 7 | Rows line up with runtime and gradients; page grows by under 500 KB |
| 8 | **Insight experiments and findings** | Insight | 9 | One small experiment goes from question to your ruling |
| 9 | **Pulse experiments** | Pulse | 8 | One property and one gradient experiment run on the laptop and reach the page |
| 10 | **Run each programme separately** | Brain | 1 | Pulse only, Insight only and both; one being blocked never stops the other |
| 11 | **Enforced limits and mobile runs** | Brain | rest of 2 | A run over its limit is stopped and recorded; no RAL call is ever attempted without RAL |
| 12 | **Pulse and Insight digests** | Brain | 10 | Separate digests from one shift; still one review for you |
| 13 | **Adaptation dashboard** | Brain | 11 | One page, two equal programmes; you can answer the five first-glance questions in ten seconds |
| 14 | **Links from Cockpit and PyAutoScientist** | site, Scientist | part of 11 | One entry beside Homeostasis |
| 15 | **Propose the next experiments** | Brain, Pulse, Insight | new | A ranked list with value, cost and reason; recommends stopping when results stop changing |
| 16 | **PyAutoFit likelihoods** | autofit_profiling, Pulse | 6 | Fit moves to the newer format first, then uses the same checks |

Cross-programme links are part of phases 1 and 4: a card can name evidence it depends on, and the record links to it.

##### Order around Heart recovery

- **Can start now:** 1 to 9. Phase 1 adds a small step when a shift closes, so it needs a quick check against Heart's open work first.
- **Wait for the open fairer-order PR (PyAutoBrain#918) and Heart phase 5:** 10, 11 and 12. All change how shifts are planned or reported.
- **Wait for Heart phase 6:** 13. It uses the finished Homeostasis page code. If phase 6 is delayed, it can be built as a separate file sooner.
- 14 follows 13. 15 needs several recorded experiments. 16 is independent.

What Heart phases 5 and 6 will touch is inferred from their drafts.

**Shortest useful route:** 1, 2, 3. That gives you the gradients section and a lasting record without running any new experiment.

##### Existing work this must not duplicate

- `gradient_correctness_sweep` stays the owner of diagnosing and fixing gradients. Adaptation measures and links to it.
- Four research drafts on gradient failures get linked.
- The DelaunayNN timing task is filed in both Pulse and Mind; one copy should go.
- `gradient_cost_probe` was superseded in November, so draft 8's instruction to reconcile it is dropped.

#### 5. Decisions for you

**Decided by you, 22 December**

1. The previews look good, with CPU speed shown as the 12-CPU estimate.
2. Outcome words are yes / no / unclear. The worker proposes; your ruling decides.
3. Accepted roughness shows as "Not smooth", in amber, with the reason. This covers how it is displayed. It does not rule that rectangular-pixel roughness is acceptable.

**Needed later**

4. **Mobile (phase 11).** You paused mobile work on 20 December. Does this epic reopen it? I recommend yes, after phase 10, and never using mobile timings as reference speeds.
5. **Who chooses experiments (phase 15)?** I recommend Adaptation proposes a ranked list and you pick, until there is a track record.
6. **Budgets (phase 10).** I recommend one Adaptation share with a limit for each programme, and unused budget passing to the other.
7. **Gradient test points and tolerance (phase 6).** Decided 22 December: add a second, ordinary test point and keep the current tolerance.
8. **Rerunning the 73 older gradient records.** Needs RAL and your approval. I recommend waiting for phase 6, so they run once.

#### 6. Not established

- Whether later fixes changed any gradient result.
- How the cluster solver now used by default behaves: it has no gradient record.
- One-core JAX speed, or memory use on a phone-sized cloud machine.
- Why Adaptation ran nothing in the 21 December afternoon shift.


## First request (2026-12-22)

For adaptation I want to do three things: 1) I want it to also do test on the properties of the likelihood function, not just how fast it is. These should fall in the remit of Pulse, have their own pulse section with a dediciated head and data info stuff, and be paired to all the likelihood functions Pulse use. By properties, I mean how smooth it is, does quick analytic experiments on mock data give sensible statisticla outupts, does it get NaNs, suggest other probes. I am not sure if we create standard tests we run on all likelihoods which would allow the dashboard to be more information row presented, or its exploratary, prob the former. 2) I want the Pulse dashboard to also have a section on gradients, both how fast their computation is with JAX and verification that they are smooth to the required numerical precision. 3) I want adaptation to include running experiments on these 2 bits as well as rthe Pulse run time and its Insight tasks. I want you to review if adaptation should be split between one which overlaps Pulse and one which overlaps Insight, they feel related but I'm not sure they benefit from being so tightly couploed, Insight doesnt gain from being next to Pulse? I want each to have their own digest as we achieved with homeostatis.  I also want both to support mobile runs which means there is no RAL And limited CPU, so Adaptation (or both tasks) need to account for that. We of course need boards for each to track updates, but they should both be writing to the Pulse nad Insight corpus of research

## Full request (2026-12-22, verbatim; headings moved down two levels)

### Adaptation — autonomous experimental research, likelihood properties, gradients and effectiveness dashboard

#### Objective

Evolve Adaptation into the autonomous experimental research orchestrator of PyAutoScientist.

Adaptation should systematically conduct experiments, accumulate scientific and computational knowledge, identify opportunities for improvement and establish whether proposed improvements genuinely work.

It should initially support two independently executable research programmes:

- Pulse — computational performance, likelihood properties and gradients.
- Insight — inference algorithms, optimisation, sampling and statistical performance.

Retain Adaptation as a single orchestrator with shared infrastructure, independent research programmes and one dedicated effectiveness dashboard.

Build upon the existing Adaptation implementation and the dashboard, digest and historical measurement infrastructure developed for Homeostasis.

Review and reconcile the existing Adaptation epic and its eleven draft implementation phases in PyAutoMind before proceeding. Avoid creating duplicate or competing tasks.

---

### 1. Adaptation architecture

Adaptation should support the following operating modes or their equivalent within the existing command infrastructure:

- `/adaptation` — allocate available resources intelligently across both programmes.
- `/adaptation pulse` — exclusively conduct Pulse research.
- `/adaptation insight` — exclusively conduct Insight research.

Both programmes must also support participation in combined Auto shifts.

Each programme should have independent:

- Research priorities.
- Experimental campaigns.
- Resource budgets.
- Experiment selection.
- Completion and stopping criteria.
- Historical measurements.
- Research outcomes.
- Shift digests.
- Outstanding human decisions.

Share the infrastructure responsible for:

- Campaign selection and scheduling.
- Resource allocation.
- Execution environments.
- Experiment execution and monitoring.
- Evidence collection and provenance.
- Historical measurement storage.
- Human review and intervention.
- Shift accounting.
- Dashboard rendering.
- Digest generation.

Keep scientific interpretation, experimental methodology and domain-specific success criteria within the appropriate programme.

A blocked experiment or unavailable execution environment in one programme must not prevent useful work in the other.

Retain the ability to introduce additional experimental research programmes in future without building speculative abstractions now.

---

### 2. Expansion of Pulse — likelihood properties

Pulse currently focuses primarily on computational performance.

Expand its remit to systematically investigate the numerical, mathematical and statistical properties of likelihood functions.

Every applicable likelihood function measured by Pulse should have an associated set of likelihood property measurements.

These should use the same likelihood implementation, model, dataset and configuration as the corresponding runtime measurement wherever possible.

#### 2.1 Standardised likelihood property experiments

Develop a standardised battery of experiments applicable across likelihood functions.

Investigate and recommend appropriate measurements covering at least:

##### Numerical stability

- NaNs and infinities.
- Unexpected exceptions.
- Numerical overflow and underflow.
- Behaviour near parameter boundaries.
- Sensitivity to floating-point precision.
- Agreement between equivalent computational backends.
- Repeatability of identical evaluations.

Distinguish expected rejection of invalid physical parameters from genuine numerical failures.

##### Smoothness and continuity

- One-dimensional parameter sweeps.
- Multidimensional directional sweeps.
- Local neighbourhood perturbations.
- Discontinuities and unexpected jumps.
- Numerical noise.
- Stability as perturbation sizes decrease.
- Behaviour around changes in discretisation or model structure.

Determine whether observed behaviour is physically expected, mathematically inherent or an implementation artefact.

##### Likelihood geometry

- Flat and insensitive parameter directions.
- Local curvature.
- Parameter degeneracies.
- Ill-conditioning.
- Unexpected local extrema.
- Parameter scaling.
- Suspected multimodality where economically measurable.

Consider which measurements can be obtained cheaply and consistently across the existing likelihood catalogue.

##### Statistical behaviour

Conduct inexpensive experiments on controlled mock datasets.

Where appropriate, investigate:

- Recovery of known input parameters.
- Likelihood behaviour around the generating parameters.
- Agreement with analytically calculable results.
- Residual distributions.
- Expected chi-squared behaviour.
- Response to changing noise levels.
- Response to changing dataset size.
- Bias and scatter across seeded mock realisations.
- Likelihood normalisation.

Establish appropriate statistical expectations for each applicable model.

Do not assume that every likelihood should exhibit Gaussian geometry or that a noisy realisation should have its maximum at the generating parameters.

Keep these experiments sufficiently lightweight to distinguish them from the full inference campaigns owned by Insight.

##### Additional probes

Review the existing likelihood implementations and suggest further useful probes.

Pay particular attention to likelihoods involving:

- Linear inversions.
- Regularisation.
- Pixelisations and adaptive meshes.
- Interpolation.
- Imaging and interferometry.
- Analytic and numerical operations.
- Discrete changes within otherwise continuous models.

#### 2.2 Standardised versus exploratory experiments

The primary approach should be a standardised measurement suite producing comparable records across the likelihood catalogue.

Support additional exploratory experiments when the standard suite identifies an interesting anomaly or research opportunity.

Classify measurements appropriately as:

- Applicable and measured.
- Applicable but unmeasured.
- Unsupported.
- Inconclusive.
- Expected behaviour.
- Unexpected behaviour.

Avoid arbitrary universal thresholds or misleading aggregate scores.

Document measurement definitions, numerical tolerances, assumptions and limitations.

---

### 3. Expansion of Pulse — gradients

Introduce a dedicated gradients research and measurement programme within Pulse.

First audit all existing gradient measurement infrastructure, including the existing AutoLens profiling gradient harness, finite-difference verification, gradient witnesses and historical measurements.

Reuse and extend these wherever appropriate.

#### 3.1 Gradient computational performance

Measure, where applicable:

- Forward likelihood runtime.
- JAX gradient runtime.
- JAX value_and_grad runtime.
- Gradient-to-forward runtime ratio.
- Compilation time.
- Steady-state execution time.
- Memory consumption.
- Batched gradient performance.
- Scaling with parameter dimensionality.
- Scaling with dataset complexity.
- CPU and GPU performance.
- Forward-mode and reverse-mode differentiation where relevant.

Use appropriate synchronisation and benchmarking methodology.

Keep compilation, warm-up and steady-state measurements separate.

#### 3.2 Gradient correctness

Systematically establish whether gradients are numerically correct.

Investigate:

- Agreement with analytic derivatives where available.
- Agreement with finite differences.
- Directional derivative checks.
- Step-size convergence.
- Absolute and relative errors.
- Forward-mode versus reverse-mode agreement.
- Precision dependence.
- Behaviour around zero derivatives.
- NaN and infinite gradients.
- Parameter-specific gradient failures.

Preserve existing scientific rulings and validated tolerances unless an explicit review establishes a reason to change them.

#### 3.3 Gradient smoothness

Correctness at an individual parameter vector is insufficient.

Investigate whether gradients vary smoothly and consistently throughout relevant regions of parameter space.

Include:

- Small parameter perturbations.
- Gradient changes over progressively smaller distances.
- Directional gradient sweeps.
- Discontinuities.
- Numerical noise floors.
- Local curvature and curvature stability.
- Behaviour around parameter boundaries.
- Sensitivity to numerical implementation choices.
- Regions unsuitable for gradient-based inference.

Distinguish:

- Incorrect derivatives.
- Correct derivatives of non-smooth functions.
- Genuinely high curvature.
- Numerical precision limitations.
- Insufficient evidence.

Investigate the numerical precision required for practical gradient-based optimisation and inference.

Do not claim that passing a finite-difference test alone establishes suitability for gradient-based inference.

---

### 4. Pulse dashboard

Extend the existing PyAutoPulse dashboard with two dedicated sections:

- Likelihood Properties.
- Gradients.

These should be first-class sections alongside the existing runtime and profiling measurements.

Each should have its own:

- Heading.
- Plain-language summary.
- Coverage statistics.
- Recent findings.
- Measurement tables.
- Data information and methodology.
- Historical comparisons.
- Links to underlying experimental evidence.
- Outstanding research questions.

Use the existing Pulse dashboard's visual conventions and navigation.

Where possible, align rows across runtime, likelihood properties and gradient measurements so that a user can immediately understand all three aspects of a particular likelihood.

For example, the user should be able to establish:

- How fast is this likelihood?
- Is it numerically stable?
- Is it smooth?
- Does it behave sensibly on mock data?
- How expensive are its gradients?
- Are those gradients trustworthy?
- What remains unknown?

Provide appropriate visualisations, including parameter sweeps, convergence plots, error distributions and historical trends where they materially improve understanding.

Ensure the dashboard remains usable as the number of likelihoods increases.

Preserve existing measurement history and backwards compatibility.

---

### 5. Adaptation experimental research

Adaptation should actively conduct experiments across four initial research areas:

1. Pulse — runtime and computational performance.
2. Pulse — likelihood properties.
3. Pulse — gradients.
4. Insight — inference and optimisation.

Audit what Adaptation currently does in practice and identify the gap between existing campaign management and genuinely productive autonomous experimentation.

Adaptation should be capable of:

- Identifying gaps in existing knowledge.
- Selecting promising research questions.
- Formulating bounded hypotheses.
- Designing controlled experiments.
- Running experiments.
- Validating the resulting evidence.
- Comparing results against existing knowledge.
- Identifying unexpected findings.
- Proposing follow-up experiments.
- Recording negative and inconclusive results.
- Recognising diminishing returns.
- Stopping unproductive research.
- Recommending justified development work.

Avoid repeatedly collecting measurements that add little information.

Prioritise experiments according to their expected scientific value, computational cost, uncertainty reduction and relevance to current development priorities.

Respect existing human decision boundaries, campaign permissions and execution safeguards.

---

### 6. Pulse and Insight research corpus

Adaptation must contribute directly to the existing research corpus of Pulse and Insight.

Do not create an independent competing research knowledge base within Adaptation.

Review the existing organisation of:

- Campaigns.
- Experimental records.
- Project wikis.
- Measurements.
- Decisions.
- Research findings.
- Historical evidence.
- Outstanding questions.
- PyAutoCortex and PyAutoMemory integration.

Establish clear ownership of each type of information.

Project repositories should retain the underlying experimental results and reproducible execution machinery.

Pulse and Insight should accumulate the appropriate domain knowledge, findings, campaign state and evidence references.

Adaptation should record what it attempted, what it discovered, how resources were spent and what research opportunities remain.

Ensure that each subsequent shift can build upon previous findings without requiring the human to reconstruct earlier conversations.

---

### 7. Cross-programme research

Pulse and Insight should benefit from each other's discoveries where scientifically appropriate.

Examples include:

- Pulse identifies unstable gradients and informs Insight before an expensive gradient-based inference campaign.
- Insight identifies unexpected sampler failures and requests investigation of likelihood geometry.
- Pulse identifies a computational bottleneck affecting an Insight campaign.
- Insight establishes that an expensive operation has little practical impact on end-to-end inference.
- Pulse identifies a faster implementation and Insight evaluates its effect on inference outcomes.

Support explicit cross-programme research dependencies and evidence links.

Avoid compulsory coupling between otherwise unrelated campaigns.

Ensure shared achievements, resource consumption and human review are attributed correctly without double counting.

---

### 8. Mobile and resource-constrained execution

Both programmes must support useful operation from mobile and other resource-constrained environments.

Assume that a mobile session may have:

- No RAL access.
- No SSH.
- No GPU.
- Limited CPU.
- Limited memory.
- Limited execution time.
- Incomplete datasets.
- Limited software installations.

Determine available capabilities at runtime.

Do not assume a particular execution environment from the name of the client.

#### 8.1 Mobile-compatible experiments

Design a useful catalogue of inexpensive experiments, including where appropriate:

- Small analytic likelihoods.
- Small mock datasets.
- Reduced-resolution experiments.
- Small parameter sweeps.
- Numerical consistency checks.
- Inexpensive gradient verification.
- Short optimisation experiments.
- Small inference benchmarks.
- Analysis of previously collected measurements.
- Reproduction of known anomalies.
- Research planning and evidence synthesis.

Introduce explicit execution budgets, including CPU, memory, evaluation count, compilation cost and wall-clock time.

Default to conservative execution with one worker and limited threading.

Avoid expensive compilation or experiments that cannot complete within the available budget.

#### 8.2 Larger experiments

When an experiment requires RAL, a GPU or substantially greater resources:

- Record why it cannot currently run.
- Preserve the proposed experiment.
- Identify the required execution environment.
- Continue with other useful work.
- Make it straightforward to resume later.

Never attempt RAL access from an environment where it is unavailable.

Preserve all existing RAL approval and execution safeguards.

Keep measurements from different hardware and execution environments appropriately separated.

Mobile experiments should contribute useful scientific evidence without contaminating reference performance baselines.

---

### 9. Dedicated Adaptation dashboard

Create a dedicated Adaptation effectiveness dashboard following the architecture and visual design established for Homeostasis.

There should be one Adaptation dashboard containing two equally prominent research programmes:

- Pulse.
- Insight.

The dashboard should complement the existing Pulse and Insight dashboards.

Its primary purpose is to establish whether Adaptation is conducting useful research effectively.

The Pulse and Insight dashboards remain the authoritative locations for understanding the detailed research findings.

#### 9.1 Visual design

Follow the PyAutoScientist-style overview established for Homeostasis.

Include:

- The standard header and appropriate imagery.
- The copy check-in prompt panel at the top.
- Immediate plain-language summaries.
- Consistent shared visual conventions.
- Responsive desktop and mobile layouts.
- A scrollable analytical page.

Avoid hiding important information behind navigation menus.

The first ten seconds should establish:

- When did Adaptation last run?
- What did it discover?
- Is it currently doing anything?
- Did it achieve something useful?
- Does it need anything from me?

Within two minutes of scrolling, the user should be able to understand the effectiveness and direction of both research programmes.

#### 9.2 Combined overview

Display:

- Overall Adaptation status.
- Latest activity.
- Recent significant discoveries.
- Current research priorities.
- Experiments completed.
- Experiments running.
- Outstanding decisions.
- Resource consumption.
- Human review requirements.
- Links to both programmes and their research dashboards.

#### 9.3 Programme-specific sections

Provide independent Pulse and Insight sections containing:

- Latest shift summary.
- Current campaigns.
- Important findings.
- Recent experiments.
- Outstanding questions.
- Failed and inconclusive experiments.
- Research coverage.
- Blocked work.
- Upcoming opportunities.
- Resource consumption.
- Human interventions.
- Links to the complete programme digest.
- Links to the relevant research corpus.

Within Pulse, distinguish runtime, likelihood properties and gradient research.

Make it immediately obvious when one programme is progressing and the other is receiving little attention.

---

### 10. Adaptation effectiveness measurements

Determine how to establish whether Adaptation is genuinely productive.

Develop an appropriate historical measurement framework, reusing the Homeostasis infrastructure wherever applicable.

Consider the following measurements.

#### Research productivity

- Experiments attempted and completed.
- Hypotheses investigated.
- Research questions resolved.
- New findings.
- Confirmed findings.
- Negative results.
- Inconclusive results.
- Reproducibility.
- Previously unknown behaviour identified.

#### Research impact

- Findings that influenced development decisions.
- Findings that resulted in implemented improvements.
- Verified computational speedups.
- Numerical problems discovered and resolved.
- Improvements to inference reliability.
- Recommendations adopted or rejected.
- Existing assumptions overturned.
- Follow-up experiments successfully completed.

#### Research coverage

- Likelihood runtime coverage.
- Likelihood property coverage.
- Gradient coverage.
- Inference benchmark coverage.
- Uninvestigated research opportunities.
- Age of existing measurements.
- Campaigns receiving insufficient attention.

#### Experimental efficiency

- Compute consumed.
- Agent resource consumption.
- Elapsed time.
- Human review time.
- Resource consumption per useful finding.
- Repeated or redundant experimentation.
- Experiments abandoned due to poor design or unavailable resources.

#### Research progression

- Time from question to experiment.
- Time from experiment to finding.
- Time from finding to decision.
- Time from decision to verified improvement.
- Unresolved follow-up work.
- Experiments awaiting larger compute resources.

Avoid incentivising the production of large numbers of trivial experiments.

A well-designed negative result may be more valuable than numerous successful but uninformative measurements.

Distinguish observed facts from scientific interpretation and estimated impact.

Do not manufacture effectiveness scores where evidence is insufficient.

---

### 11. Historical graphs and visualisations

Provide useful historical visualisations using the conventions established for Homeostasis.

Consider 7, 30 and 90 day views where sufficient measurement history exists.

Include appropriate graphs showing:

- Research activity over time.
- Useful findings over time.
- Experimental outcomes.
- Research coverage.
- Resource consumption.
- Human intervention.
- Campaign progression.
- Research backlog.
- Allocation between Pulse and Insight.
- Allocation between Pulse research areas.
- Findings progressing into verified improvements.

Accompany important graphs with short plain-language interpretations.

Clearly identify insufficient historical evidence.

Maintain durable historical records that allow improvements in Adaptation itself to be assessed over time.

---

### 12. Dedicated shift digests

Provide independent shift digests for:

- Adaptation — Pulse.
- Adaptation — Insight.

Reuse the process-specific digest and publication infrastructure developed for Homeostasis.

Each digest should contain:

- Shift start and completion times.
- Duration.
- Execution environment.
- Research objectives.
- Experiments attempted.
- Experiments completed.
- Important discoveries.
- Negative and inconclusive results.
- Evidence links.
- Research corpus updates.
- Outstanding human decisions.
- Blocked or deferred experiments.
- Resource consumption.
- Human review time where attributable.
- Recommended next experiments.
- Associated GitHub issues and PRs.

Lead with a short plain-language account of what was learned and why it matters.

When Adaptation participates in a combined Auto shift, preserve independent programme attribution and provide direct links to the relevant digest sections.

Include a secondary link to the complete Auto digest.

When both programmes participate, provide a concise combined Adaptation summary.

Maintain a browsable historical archive.

Do not introduce additional review obligations or manual administration.

---

### 13. Standard activity feed

Reuse the standard orchestrator activity header established for Homeostasis.

Support:

- Latest completed shift.
- Current execution status.
- Start and scheduled review times.
- Experiments selected, running, completed, waiting and blocked.
- Latest available progress.
- Last refresh timestamp.
- Stale execution state.
- Historical activity.
- Direct evidence links.

Preserve access to the most recent completed digest during an active shift.

Use the existing publication infrastructure.

Real-time streaming is unnecessary.

---

### 14. Cockpit and PyAutoScientist integration

Add Adaptation alongside Homeostasis in the Physiology section of the Cockpit and PyAutoScientist dashboard.

Preserve the existing organisation, layout and navigation conventions.

Provide direct access to:

- Adaptation.
- Pulse research.
- Insight research.
- Latest relevant shift digests.

Keep the Physiology overview concise.

---

### 15. Shared orchestrator architecture

Review what Homeostasis has already established and identify infrastructure that should be shared across orchestrators.

In particular, consider:

- Historical storage.
- Activity feeds.
- Shift attribution.
- Resource accounting.
- Human review measurements.
- Digest publication.
- Dashboard components.
- Historical graphs.
- Evidence links.
- Cross-process attribution.
- Execution environment detection.

Reuse existing infrastructure where practical.

Keep domain-specific scientific measurements and interpretations within their appropriate owners.

Document the recommended architecture for future Growth, Metabolism and combined Physiology dashboards.

Do not implement those additional dashboards as part of this epic.

---

### 16. Investigation and implementation planning

Before implementation:

1. Audit the existing Adaptation machinery.
2. Audit current Pulse and Insight campaign execution.
3. Audit existing likelihood property and gradient measurements.
4. Review the existing Homeostasis dashboard and digest implementation.
5. Review existing experimental research storage and ownership.
6. Identify overlaps, missing infrastructure and obsolete draft tasks.
7. Assess what can currently execute on mobile.
8. Recommend a standard experimental measurement contract.
9. Identify architectural and scientific decisions requiring human input.
10. Produce a phased implementation plan.

Explicitly assess whether the proposed single Adaptation orchestrator with two independently executable programmes is appropriate given the existing implementation.

Retain it as the preferred architecture unless the investigation identifies a compelling reason to change it.

Provide realistic HTML previews of:

- The Adaptation effectiveness dashboard.
- The Pulse likelihood properties section.
- The Pulse gradients section.

Use the actual existing dashboard structure, templates and visual conventions wherever possible.

Populate previews with clearly labelled illustrative data.

Obtain human feedback on the previews before implementing the dashboard presentation.

Break the work into bounded, independently reviewable phases with explicit acceptance criteria and tests.

---

### 17. Definition of success

This epic is successful when I can:

- Run Adaptation across both research programmes.
- Run Pulse and Insight research independently.
- Conduct useful experiments from a mobile session without RAL.
- Understand the runtime, numerical behaviour and gradient properties of each supported likelihood.
- Establish whether a likelihood is suitable for a particular inference approach.
- Understand what Adaptation discovered during its latest shift.
- Inspect independent Pulse and Insight digests.
- Determine whether autonomous research is producing useful knowledge.
- See how that knowledge has influenced actual software and scientific improvements.
- Understand whether the research is worth the resources it consumes.
- Return after several weeks and find a coherent, accumulated research corpus that subsequent shifts can build upon.

The ultimate objective is for Adaptation to become a genuinely useful autonomous experimental scientist that systematically improves our understanding of PyAutoLabs software, numerical methods and inference capabilities.
