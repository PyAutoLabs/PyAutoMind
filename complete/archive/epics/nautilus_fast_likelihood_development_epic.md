# Nautilus fast likelihood development epic

Type: feature
Target: PyAutoFit
Repos:
- PyAutoFit
- autofit_inference
- autofit_profiling
- PyAutoLens
- autolens_inference
- autolens_profiling
- PyAutoCortex
- PyAutoInsight
- PyAutoMind
- PyAutoPulse
Difficulty: too-large
Autonomy: supervised
Priority: high
Status: Experimental phases 0a, 0b.1 and 0b.2 merged. Wider phase 0b remains open. The experimental parent CPU study completed on RAL. See the 2026-11-24 reconciliation below.
Epic: nautilus-fast-likelihoods
Filed: 2026-11-09
Consequence: judge
Witness: Pinned CPU and GPU end-to-end comparisons show reduced wall time at matched posterior/evidence accuracy across repeated seeds, with overhead, likelihood work, memory, failure rates and checkpoint/resume behaviour reported separately; each shipped optimisation has its own bounded PR and fallback.
Review-minutes: 20
Unattended: never
Lane: any

## Intent and current state

James chose Nautilus development on 2026-11-09: profile and extend Nautilus for fast likelihoods on both CPU and GPU, CPU first. This is an implementation epic, not a replacement-sampler survey. The dated member records below track execution. No performance result or implementation decision below is claimed as measured in this intake.

Preserve Nautilus's demonstrated usefulness for lens modelling while reducing the time spent outside useful likelihood work. Investigate the hypothesis that CPU batches wait on the slowest evaluation; measure both within-chunk imbalance and the final batch barrier. Also measure serial neural training, geometric bounds, serialization, wrapper overhead and checkpointing. Characterise degradation with increasing nonlinear dimension from the start; solving execution overhead does not by itself solve sample efficiency.

This umbrella is never issued wholesale. The phase-0a member is complete in `complete/2026/11/nautilus-cpu-profiling-baseline.md` (autofit_profiling#9 merged); create later small implementation prompts from measured findings, one task/PR at a time. The phase order below is the plan, not approval to start development tonight or a scheduled job tomorrow.

## Ownership and repository boundaries

- @PyAutoFit owns its Nautilus adapter, likelihood dispatch, configuration, samples and checkpoint integration. Re-read current `autofit/non_linear/search/nest/nautilus/search.py`, `autofit/non_linear/fitness.py` and prior-vectorisation code before editing; the search-extensibility refactor may have changed earlier call sites.
- @autofit_profiling owns generic sampler/wrapper instrumentation and reproducible cheap-likelihood fixtures. @autolens_profiling supplies representative likelihood costs and component breakdowns.
- @autofit_inference and @autolens_inference own full-search benchmark producers and results. Use current accepted fixtures, never restore the retired inference_programme or treat its archived measurements as baselines.
- @PyAutoPulse owns profiling campaign intent and pending profiling tasks; @PyAutoInsight owns inference campaign intent and pending validation runs. @PyAutoCortex retains scientific run records and human conclusions. This Mind ledger owns bounded development phases and their issue/PR lifecycle, not a competing run queue.
- Phase 0 must resolve/link canonical campaign tasks before campaign execution. Existing anchors: [Pulse autofit profiling](https://github.com/PyAutoLabs/PyAutoPulse/blob/main/tasks/autofit_profiling_bootstrap.md), [Insight HST sampler wave](https://github.com/PyAutoLabs/PyAutoInsight/blob/main/tasks/hst_mass_samplers_wave1.md) and the `gaussian-x3-search-benchmark` campaign in Insight. Preserve their existing blockers; a new epic does not restart paused waves or change accepted targets.
- Upstream implementation is [johannesulf/nautilus](https://github.com/johannesulf/nautilus). Record the installed release and exact source SHA. Prefer small upstream-compatible changes; use an isolated pinned experimental checkout for upstream prototypes. Decide any maintained fork/package/repository arrangement only when a measured change requires it; do not silently vendor Nautilus or replace the production dependency.

## Existing evidence and constraints to carry forward

1. [July overhead investigation](https://github.com/PyAutoLabs/PyAutoMind/blob/main/complete/2026/07/nautilus-nn-bottleneck.md): historical fast-likelihood experiments found neural training and geometry dominant. The maintainer rejected disabling neural networks despite toy speedups because peak-finding degraded. A JAX MLP prototype was slower on CPU. Reproduce relevant facts on current pins; neither repeat the failed port blindly nor treat a historical feasibility verdict as a permanent prohibition on new work. Keep neural bounds enabled in the production comparison.
2. [August pool repair](https://github.com/PyAutoLabs/PyAutoMind/blob/main/complete/2026/08/nautilus-serial-bound-training.md): worker initialisation fixed repeated serialization of a large Fitness/dataset; serial bound training avoided dead-worker hangs. Preserve those fixes. A second sampler pool requires an independent safety/memory witness, not removal of the existing protection. Avoid forking a process after JAX runtime/thread initialisation; evaluate spawn/forkserver only where supported, with realistic initialization cost.
3. [Variable-batch compilation task](https://github.com/PyAutoLabs/PyAutoMind/blob/main/complete/2026/12/vmap-jit-recompiles-per-nautilus-batch-length.md): shipped 2026-12-19 (PyAutoFit#1883): `call_wrap` pads every batch to `(batch_size, n_dim)` so a JAX batched `Fitness` with a `batch_size` compiles once. Build on it; do not file a duplicate.
4. [Search extensibility epic](https://github.com/PyAutoLabs/PyAutoMind/blob/main/draft/research/autofit/search_extensibility_epic.md) and [likelihood lifecycle epic](https://github.com/PyAutoLabs/PyAutoMind/blob/main/draft/research/autolens_profiling/likelihood_lifecycle_epic.md) already own shared contracts, profiling/inference producers and backend parity. Consume them; avoid another framework rewrite.

## Phases and decision gates

| Phase | Bounded objective | Required evidence before proceeding |
|---|---|---|
| 0 — CPU baseline and instrumentation | Build the repeatable profiling harness, reconcile old work, identify the actual CPU floor and straggler cost. | Pinned manifest, event timeline, measured instrumentation overhead, serial/multicore decomposition and ranked bottlenecks; correctness checks on the harness itself. |
| 1 — Reduce CPU overhead | Optimise the largest measured serial/wrapper costs one at a time. Candidates: array allocation/copies, prior transforms, bound geometry, prediction batching, checkpoint frequency and unnecessary result/log work. | Ablation showing end-to-end gain, unchanged target and sampling configuration unless explicitly varied; correct checkpoint/resume and no hidden loss of neural-bound quality. |
| 2 — Improve CPU worker utilisation | Tune persistent-worker task granularity, thread/process budgets and result collection. First keep the same complete logical batch and adaptation boundary, but schedule its chunks dynamically and restore proposal order. Separately test a dedicated safe sampler pool if bound construction warrants it. | Worker occupancy and p50/p95/p99 latency improve on variable-cost fixtures and real targets; all submitted batch members accounted for; no per-task Fitness pickling, unbounded queues, hangs or oversubscription. |
| 3 — Overlap work, then evaluate true asynchronous adaptation | First overlap proposal generation/dispatch with evaluation using frozen proposal epochs and bounded buffers. Only then consider advancing sampler state before all older work returns. | Explicit statistical design for proposal versions, shell membership, sample counts/volumes, adaptation and evidence weights; runtime-bias tests, crash/restart tests and independent review. May conclude that stable batch boundaries are the better design. |
| 4 — Combined CPU/GPU execution | Apply the proven CPU improvements to the host side; explore multiple CPU sampler workers feeding GPU likelihood batches, concurrent CPU and GPU likelihood workers, and multiple GPUs where available. Profile transfers, compile count, device/worker idle gaps and batch-memory tradeoffs. Reuse the existing variable-batch task; follow the mixed-device experiment contract below. | Warm and cold end-to-end timings on actual hardware, bounded compilation/memory, correct padding/masking, backend likelihood parity and full-search accuracy. Quantify whether mixed execution improves on the best CPU-only and GPU-likelihood baselines at stated resource allocations. |
| 5 — Selective JAX acceleration | Port only measured expensive kernels, initially behind optional backends: geometry/membership tests, transforms or ensemble prediction/training where justified. Keep CPU control flow initially; evaluate deeper device residence as a separate design. | Kernel equivalence plus end-to-end wins including compilation and transfers. Reject regressions; a neural rewrite must compare bound/proposal quality and total evaluations, not just training speed. No assumption that a wholesale JIT rewrite is necessary or beneficial. |
| 6 — Improve higher-dimensional efficiency | Using the dimension sweep already established in phase 0, determine whether proposal acceptance, bound volume, NN discrimination, modes or adaptation causes the loss. Test measured remedies separately from scheduling changes. | Better wall time and evaluation efficiency at matched evidence/posterior accuracy and mode recovery across seeds; no silent prior narrowing or dropping hard cases. Algorithmic changes get their own mathematical justification and review. |
| 7 — Integration and release readiness | Consolidate successful options, docs, configuration, dependency pins, diagnostics and fallback; upstream suitable changes. | PyAutoFit conformance/integration and supported-platform checks; resume compatibility policy; reproducible CPU/GPU results published to the owning projects/boards. Production defaults only change through the normal reviewed development flow. |

Dependencies: 0 → 1 → 2. Phase 3 follows the phase-2 evidence and may remain experimental; phase 4 can proceed using phases 1–2 even if true asynchronous adaptation is rejected. Phase 5 follows phase 4. Phase 0a is the harness/local pilot (autofit_profiling#8); phase 0b is the separately scoped canonical baseline campaign, including dimension measurements. Both outputs are required to complete phase 0. Dimension measurement begins in phase 0b, while dimension-changing algorithm work is deferred to phase 6. Phase 7 lands proven increments rather than waiting for every speculative branch to succeed.

## Combined CPU and GPU experiment contract

Explicitly requested by James after reviewing this plan: "also make sure cpu plus gpu multi use is explored". CPU-first remains the order; combined execution is a required investigation in phase 4, not an assumed speedup or a promise to ship every topology.

1. **CPU sampler pool plus GPU likelihood:** compare serial host Nautilus with multiple safe CPU workers for proposal generation, geometric bounds and neural training/prediction where dependencies permit. Feed one persistent GPU-owning process with bounded batches. Measure overlap of independent host/device work, including transfers, rather than presuming it is possible during every adaptive stage. Keep training/proposal state versions explicit and retain the existing pool-safety protections.
2. **CPU and GPU likelihood workers together:** evaluate a heterogeneous worker pool in which both devices compute the same target. Explore cost-aware dispatch and device-specific chunk/batch sizes, initially inside a frozen logical batch with ordered result admission. Account for slow CPU tails that could make the combination worse than GPU alone. Reserve CPU capacity for the controller, GPU dispatch and data handling; CPU likelihood workers must not starve them.
3. **Multiple GPUs where available:** start with independent persistent workers per device and explicit data placement; compare sharding one search's likelihood work with independent searches/seeds on separate GPUs. Distinguish single-fit latency from campaign throughput. Avoid spawning a GPU context in every generic CPU process, and measure replicated model/data memory, JIT warm-up and contention. No multi-GPU hardware means this leg is unmeasured, not passed.
4. **Correctness and accounting:** validate CPU/GPU numerical parity on common points, including near current likelihood boundaries, before mixing results. If backend discrepancies can change admission, define and test a consistent reevaluation policy or keep those backends separate. Record device assignment, proposal version and RNG ownership; apply the asynchronous correctness contract to mixed completion times, retries and checkpoints. Never preferentially retain points because their device finished first.
5. **Comparison and decision:** report CPU-only, one-GPU likelihood with serial host work, one GPU with parallel CPU sampler work, mixed CPU/GPU likelihood work, and multi-GPU results where feasible. Use the same target and accuracy criteria; state CPU allocation, GPU model/count, CPU-hours, GPU-hours, peak memory and full-run wall time. Measure CPU/GPU occupancy and critical-path waits to decide whether spare CPU capacity helps the sampler, helps likelihood evaluation, or should remain unused. A justified negative result satisfies an exploratory leg.

## Benchmark and profiling contract

Start small and expand after a pilot; avoid a huge Cartesian sweep. Propose a seed count and numerical tolerances from baseline variability, freeze them before scored comparisons, and retain every failed, timed-out and missing run. For engineering pilots use at least several independent seeds; decisive correctness claims need the pre-registered, sufficiently powered validation campaign.

- Three layers: direct Nautilus with a trivial analytic likelihood, Nautilus through PyAutoFit with the same target, and validated PyAutoLens fixtures. This isolates sampler cost from wrapper cost and real likelihood behaviour.
- CPU backends: serial, vectorised single-process, and persistent multiprocess; NumPy/Numba and JAX CPU where supported. Compare 1/2/4/8 workers subject to available cores and explicitly cap BLAS/OpenMP/JAX thread counts. Include a slower-likelihood control to expose regressions hidden by the cheap regime.
- Synthetic targets: correlated Gaussian with known evidence, curved degeneracy/funnel, separated mixture and a plateau/bounded target as supported by existing suites. Characterise approximately 10/30/60/100/200 nonlinear dimensions where affordable; record which cases actually ran. Source pixels/linear coefficients solved inside an inversion are not sampler dimensions.
- Stragglers: fixed-cost, random variable-cost and parameter-/mode-correlated runtime profiles with identical numerical likelihood values. Sleep can isolate scheduler mechanics but must be accompanied by real CPU work/representative likelihoods. Inject one slow/failing worker and interrupted runs. Never discard a sample because it is slow or select only the first completed results.
- Lens ladder: begin with an accepted cheap parametric/MGE imaging fixture; then validated Delaunay/inversion and a larger nonlinear model. Keep data, masks, priors, linear treatment, precision and likelihood pins identical across sampler variants. Sparse/dense parity blockers remain blockers, not performance results.
- Record wall time for startup/compilation, warm sampling and complete run; likelihood and prior-transform cost; neural training/prediction; geometry/proposal rejection/overlap; serialization/IPC; queue wait and idle-worker intervals; checkpoint/I/O/results overhead; memory; accepted proposal rate; likelihood calls; effective sample size; logZ and uncertainty; posterior/mode recovery. Separate overlapping work from the critical path instead of summing overlapping stage times.
- GPU timers must wait for the measured device work to finish at measurement boundaries; measure CPU-only host work separately. Report warm versus cold compilation and batch shapes. Padded rows must never enter shell counts, evidence, history or samples, and padded inputs must themselves be valid for the likelihood.
- Primary outcome: time to a statistically valid result, including failure rate and uncertainty across seeds. Also report ESS/second, likelihood calls per useful sample, total CPU-hours/GPU-hours and peak memory. Do not claim success from throughput or speed per likelihood alone.

## Asynchronous correctness contract

Distinguish (a) scheduling chunks within an unchanged batch, (b) prefetching under a frozen proposal, and (c) adapting on partial/out-of-order results. A map_async call followed by a full wait is still a batch barrier. Smaller chunks reduce imbalance but cannot eliminate the final slow evaluation.

Each proposal needs stable identity, proposal/bound version, RNG ownership and evaluation status. The sampler controller is the sole owner of adaptive state. Define when each result is admitted, how outstanding work is drained or retained across updates, and how retries are deduplicated. Correct weights/counts must follow Nautilus's actual importance/shell estimator, not a guessed standard nested-sampling rule. A stale proposal is not made valid merely by checking the latest likelihood threshold. Explain estimator validity before implementing partial-result adaptation.

Persist or safely drain pending work at checkpoint boundaries; test cancellation, worker death and resume with no omitted/duplicated samples. Use reordered execution and runtime correlated with parameter values to expose completion-order bias. Preserve deterministic logical ordering for the first scheduling implementation; promise bitwise equality only where the design and backend permit it.

## Scope limits and research reserve

The user's choice is Nautilus development. Alternative samplers are optional diagnostic controls, not prerequisites or a new broad comparison campaign. Gradients are deferred: they are not a straightforward replacement for Nautilus's rank-trained bound classifier, and discontinuous likelihood components need separate treatment.

Retain links from the preceding research as design references, not validated lensing results: [i-nessai](https://arxiv.org/abs/2302.08526), [JAXNS](https://github.com/Joshuaalbert/jaxns), [NS-SwiG](https://arxiv.org/abs/2602.17414), [SHARPy](https://github.com/gabrieledemasi/sharpy), [PARIS](https://github.com/mx-Liu123/parismc), [ASPIRE](https://github.com/mj-will/aspire), [neural transport NS](https://arxiv.org/abs/2609.29413). Reverify versions, public code and estimator assumptions before importing any idea. ASPIRE-style result reuse and hierarchical factorisation are separate science/workflow opportunities, not direct Nautilus CPU optimisations.

## Original starting point (2026-11-09)

Resume this epic and start phase 0 only. Read current pins and claims, inspect the generic profiling harness, and produce the smallest instrumented CPU benchmark. Deliver a measured bottleneck ranking and the next single optimisation proposal. Aim for one verified CPU improvement in the next development step; do not begin by rewriting the neural network or the entire sampler in JAX.

## Original request (2026-11-09)

"I am going to push forward with nautilus development tomorrow with the goals to be to profile and extend nautilus against fast likelihood evaluations on both CPU and GPU. So based on this chat come up with a plan for how we do this and intake it as an epic in PyAutoMind. Cpu speed up first makes sense i think"

<!-- formalised by the Intake (Conception) Agent on 2026-11-09 from file:nautilus_epic_input.md -->

## Experimental phase 0b.1 — merged 2026-11-10

Completion record: `complete/2026/11/nautilus-cpu-campaign-setup.md`. PR autofit_profiling#11 merged unchanged at 62e67ccf2942778f2493f70a9752e8d884bc3c43 after explicit human merge authorization and every configured CI step passed; issue #10 is closed.

The human approved implementation and the bounded local pilot despite RED, narrowing it to experimental off-board work. That correction supersedes canonical Pulse registration for this member. No Pulse task, campaign, registry or catalogue publication occurred. The worktree and raw data are retained by explicit request.

Pilot: 26 successes, one fixed-cap timeout, nine unrun; 13 matched tracing pairs and 12 cross-adapter matches. Direct 30D seed 0 reported logZ error −0.9081 despite ESS 9740.4; wrapped 30D control timed out at 120 seconds with no complete fit receipt. These are exploratory findings, not accepted accuracy or an optimization speedup. Full phase 0b remains incomplete.

Next: separately scope high-dimensional evidence accuracy and end-of-fit output cost before expanding dimensions/targets or considering Pulse promotion. No new compute, optimization, merge or release is authorized by this completion record. Existing paused campaigns and parity blockers remain intact.


## First optimization proposals as filed on 2026-11-10

Human requested implementing the plotting adapter and starting CPU sampler-speed work. Two separate plans are prepared, awaiting approval before library edits/compute:

- [Compact corner array adapter](../../../complete/2026/11/nautilus-compact-plot-adapter.md): PyAutoFit-owned opt-in path, numerical/visual parity and repeated wrapped-output comparisons; no anesthetic source edits.
- [CPU checkpoint batching](../../../active/nautilus_cpu_checkpoint_batching.md): opt-in interval5 versus native interval1, complete atomic snapshots, interruption/resume witnesses and paired5D/10D CPU runs.

Both remain experimental/outside Pulse; fullphase0b is incomplete. The diagnostic PR13 remains unmerged. Default behavior and neural bounds remain; merge stays human. Approval must cover the detailed new resource bounds and extend the development HeartRED override to these phase1library changes; no release/CI bypass.

## Reconciliation and measured CPU result — 2026-11-24

| Member | Verified disposition |
|---|---|
| Baseline and dimensions | Phase 0a [PR #9](https://github.com/PyAutoLabs/autofit_profiling/pull/9) and experimental 0b.1 [PR #11](https://github.com/PyAutoLabs/autofit_profiling/pull/11) merged November 10. Experimental 0b.2 [PR #13](https://github.com/PyAutoLabs/autofit_profiling/pull/13) merged November 12. Issues #8, #10 and #12 are closed. The 30D full-corner diagnostic finished and identified drawing, quantiles and dispatch costs. The fresh-sample 30D evidence check timed out before its ESS target. |
| Compact corner plotting | [PyAutoFit #1764](https://github.com/PyAutoLabs/PyAutoFit/pull/1764) and [profiling #14](https://github.com/PyAutoLabs/autofit_profiling/pull/14) closed without merge. Issue #1762 closed. Two matched replays gave identical PNGs and 1.34× and 2.02× wall-time ratios. The human declined to maintain the second renderer on this evidence. |
| Checkpoint batching | [PyAutoFit #1765](https://github.com/PyAutoLabs/PyAutoFit/pull/1765) and [profiling #15](https://github.com/PyAutoLabs/autofit_profiling/pull/15) closed without merge. Interval 5 was slower on all six pairs, with a median 28.1% increase in sampler time. Keep native interval 1. [Issue #1763](https://github.com/PyAutoLabs/PyAutoFit/issues/1763) remains open and parked for human close-out. |
| Spawned neural training | [Profiling #16](https://github.com/PyAutoLabs/autofit_profiling/issues/16) remains open and parked. [PR #17](https://github.com/PyAutoLabs/autofit_profiling/pull/17) closed without merge. The approved 12-fit job 415196 completed on November 12 and was recovered on November 24. All 12 fits passed exact parity and cleanup. The pooled timing effect reversed between passes. Closing workers after training left the same pattern, and serial controls also had slow tails. Keep production serial bound training. [Per-arm results, reference and archive identity](nautilus_parent_cpu_slowdown.md#job-415196-recovered-on-2026-11-24). |

Mind has no active coding claim for this epic. Its checkpoint and training-pool members are in [parked.md](../../../parked.md). The separate Nautilus stall investigation in autolens_inference#73 belongs to the likelihood validation work. The parked experiments have no open implementation PR.

Wider phase 0b remains the next gate. Preserve the unresolved high-dimensional evidence check. For serial CPU work, the retained 10D controls spent 4.82 and 8.94 s exclusively in bound construction, behind 11.08 and 16.63 s in neural training. The next bounded attribution should identify the expensive geometry operations against a matched baseline before selecting an optimization. Pulse promotion remains deferred. Resolve the canonical Pulse or Insight task before any campaign execution.

## Geometry attribution — 2026-11-24

[Profiling issue #18](https://github.com/PyAutoLabs/autofit_profiling/issues/18) owns this bounded retained-input diagnostic. The [phase prompt](../../../complete/2026/11/nautilus-bound-geometry.md) is approved through a draft producer PR. Its scope covers the two native serial-control traces and a local deterministic reconstruction of their eleven outer mixture bounds.

[Producer PR #19](https://github.com/PyAutoLabs/autofit_profiling/pull/19) (merged 2026-11-25) at `8f1572f`. All eleven saved outer mixtures reconstructed from the 400 × 10 point arrays with exact masks and membership, and matching ellipsoid geometry within the declared tolerance. The two passes each made 57 native minimum-volume ellipsoid fits, 39 of them in the first two bounds. These calls used 97.3% and 97.4% of the local outer mixture constructor time. The first two native bound builds consumed 31.6% and 32.5% of all exclusive bound-construction time on RAL. The denominators differ. The next decision is whether to measure the enclosing-ellipsoid routine inside a matched whole native fit before optimizing it. No additional fit or campaign was launched. Wider phase 0b and the 30D evidence check remain open. [Per-build report](https://github.com/PyAutoLabs/autofit_profiling/blob/8f1572f6bd6d5bfb2a7ded3078b4662519360557/experiments/nautilus_bound_geometry/README.md).

## Whole-fit attribution follow-up — 2026-11-24

The [phase prompt](../../../complete/2026/11/nautilus-whole-fit-geometry.md) scopes a four-fit local comparison. In the retained RAL controls, the entire exclusive bound-build residual was 4.825 / 8.939 s out of 27.621 / 43.485 s in `Sampler.run` (17.5% / 20.6%). Those are context for the requested measurement. They combine multiple operations and cannot provide the ellipsoid-only fraction. PR #19 remains open for human review.

[PR #21](https://github.com/PyAutoLabs/autofit_profiling/pull/21) (merged 2026-11-25) measures native minimum-volume ellipsoid fitting inside the complete 10D, seed-2 fit. The counter recorded 101 calls across eleven bound builds. Ellipsoid fitting took 7.88 / 42.34 s and 7.37 / 38.63 s (18.6% / 19.1% of the traced whole fits). Controls took 40.43 and 39.94 s. Each fit and its reopened checkpoint matched exactly on posterior, evidence, ESS and calls. All 23,500 evaluations were accounted for. The ordered posterior hash also matches the RAL reference. These are native-fit timings on one local CPU fixture. The 97% measured in PR #19 used only the outer mixture constructor as its denominator.

The four authorized local children finished in 166.6 s with no failures or unrun cases. The measured script is at `44c5325` and the report head is `d8709a7`. The 111 tooling tests, Ruff and the Pulse catalogue validator passed. The scoped Heart gate was green. Both PRs await human review. The next bounded CPU experiment can test a numerically equivalent change within the enclosing-ellipsoid routine on retained inputs before seeking a whole-fit speedup. Wider phase 0b and the 30D accuracy gate remain open. [Results and replay instructions](https://github.com/PyAutoLabs/autofit_profiling/blob/d8709a7d536a61f278a311b67ac99ea66f61702f/experiments/nautilus_whole_fit_geometry/README.md).

## Ellipsoid weight update — 2026-11-24

[Phase issue](https://github.com/PyAutoLabs/autofit_profiling/issues/22) tests one scalar weight update on the retained inputs used in PR #19. The [prompt](../../../complete/2026/11/nautilus-ellipsoid-weight-update.md) fixes six paired passes and bit-for-bit solver-output checks before timing. This is an experimental phase 1 member, while wider phase 0b remains open.

[Profiling PR #23](https://github.com/PyAutoLabs/autofit_profiling/pull/23) (merged 2026-11-25), stacked on #19, changes only the solver weight update in an isolated replay. Native and candidate solver inputs and all three returned arrays matched bit-for-bit across 57 corresponding calls from 11 retained outer bounds. Every one of 132 timed outer constructions matched native geometry, membership and RNG state. Across six paired blocks, median wall and process CPU reductions were both 14.4%. Wall reductions ranged from 1.6% to 25.5%, with the smallest gains in the two slowest blocks. All blocks repeat one 10D seed-2 point set per bound on the shared laptop.

Producer implementation `9dfb165`, report `91e9ec1`. The 111 repository tooling tests, Ruff and the Pulse catalogue validator passed. The scoped Heart dev-ship gate was green. [Results and all six timing blocks](https://github.com/PyAutoLabs/autofit_profiling/blob/91e9ec1bec5078374ec7c5ef464c3224d9d4290a/experiments/nautilus_ellipsoid_weight_update/README.md). The next bounded gate is a native-versus-candidate whole-fit comparison on the #21 fixture, with exact posterior, evidence, ESS, call-count and checkpoint-reopen checks. Production adoption, wider phase 0b and the 30D evidence gate remain open.

## Scalar weight update in complete native fits — 2026-11-24

[Phase issue](https://github.com/PyAutoLabs/autofit_profiling/issues/24) tests the #23 candidate using the #21 fit boundary. The [phase prompt](../../../complete/2026/11/nautilus-weight-whole-fit.md) fixes the native–candidate–candidate–native order and requires exact native-checkpoint and posterior parity before reporting a timing comparison.

[Producer PR #25](https://github.com/PyAutoLabs/autofit_profiling/pull/25) (merged 2026-11-25) is stacked on #23. The candidate took 43.17 s against 41.48 s native in the first pair (4.1% slower) and 38.22 s against 45.08 s native in the reverse pair (15.2% faster). The registered pair-direction rule gives an inconclusive end-to-end timing result. Keep the scalar update experimental. All four cases matched the frozen native ordered posterior, log evidence, ESS, 12 shells and 23,500 likelihood calls, including on unmodified native checkpoint reopening. Every case made 101 solver calls with matching input shapes in order.

Four local fits completed within 174.7 s and the declared caps, with no failures or unrun cases. Implementation `b601d24`, report `b10c0b1`. All 111 tooling tests passed, Ruff and catalogue validation passed, and the scoped Heart development gate was green. [Measured pairs and validation](https://github.com/PyAutoLabs/autofit_profiling/blob/b10c0b142adeaf486109b30fe1052aabc6d0c898/experiments/nautilus_weight_whole_fit/README.md). Before pursuing a production change, a quieter paired multi-seed comparison would need to resolve total-fit and kernel time together. Link the owning domain task before executing a campaign. Wider phase 0b and the 30D evidence gate remain open. No new campaign was submitted.

## Which sampler costs transfer to real workloads? — 2026-11-24

Three fresh PyAutoFit Gaussian-profile fits with output enabled spent 61.51–64.95% of wall time in neural training and bound geometry combined. All three used the same seed. The point-lens archive establishes a very small warm likelihood share. For HST imaging the source stage dominated the two chain walls, but its internal training and geometry costs remain unknown.

The archived cadence sweep identifies a concrete next experiment. Doubling the interval between updates retained the neural ensemble and reduced the 10D run from five bound builds to three and from 20.92 s to 7.00 s. The single-seed peak metric gave that fixture little power to expose slower discovery. Test cadence on the application fit with paired seeds and an explicit mode-recovery gate before adoption. The scalar candidate remains experimental. Profiling PRs #19, #21, #23 and #25 await human review. Wider 0b remains open and Pulse promotion is deferred. [Completed research note and pinned source receipts](../../../complete/2026/11/nautilus_workload_transfer.md).

## Paired bound-update cadence pilot — 2026-11-24

[Phase issue](https://github.com/PyAutoLabs/autofit_profiling/issues/26) compares default and doubled bound-update intervals on a Gaussian-profile fit and its symmetric two-mode control across paired seeds. [Registered gates](../../../complete/2026/11/nautilus-bound-cadence.md) cover total time, evidence accuracy, posterior recovery and evaluations to each peak.

[Profiling PR #27](https://github.com/PyAutoLabs/autofit_profiling/pull/27) (merged 2026-11-25) reports eight local CPU fits in four counterbalanced pairs. Doubling the native interval from 200 to 400 shortened the full Gaussian-profile fits by 34.7% and 25.5% and the symmetric two-mode fits by 31.2% and 32.4%. Bound builds fell from 25–28 to 18–19. The candidate required 1,600–1,800 additional likelihood evaluations per fit.

All eight log-evidence errors were below 0.058 against quadrature (reference −57.45410). Both signs were recovered in every symmetric fit, with positive-mode mass 0.490–0.520. All folded posterior checks passed. Three of four pairs exceeded the 25% allowance on evaluations to a peak. Keep the native default. Transfer to lensing remains unmeasured. For the single-mode pairs, 7.6–11.7 ms of additional work per serial evaluation would absorb the observed time saving if sampling paths and other costs stayed fixed.

[Paired timings and reproduction](https://github.com/PyAutoLabs/autofit_profiling/blob/bfb33b7f4a2792bf467b16de640a58afe70e1e8c/experiments/nautilus_bound_cadence/README.md). All 111 tooling tests, Ruff and the Pulse catalogue check passed. The scoped Heart verdict was green with this producer deferred to PR checks. The draft PR awaits human review. Wider phase 0b and its 30D evidence gate remain open. Pulse promotion remains deferred.

Maintainer decision, 2026-11-24: retain the native bound-update interval. The cadence pilot remains an experimental measurement.

## Two-worker scheduling headroom — 2026-11-24

[Phase issue](https://github.com/PyAutoLabs/autofit_profiling/issues/28) replays frozen batches from phase 0a to estimate the share of full fit time available to worker scheduling. [Registered comparison](../../../complete/2026/11/nautilus-worker-headroom.md).

[Profiling PR #29](https://github.com/PyAutoLabs/autofit_profiling/pull/29) (merged 2026-11-25) replays all 14 selected two-worker phase 0a traces with fixed, correlated and random costs. All 35,600 proposals in 356 complete batches matched the native counts and archived service totals. Although workers were occupied for 29.7–72.6% of the map intervals, those intervals used only 0.65–1.44% of traced full-fit wall. With measured service times fixed, an ideal scheduler with free dispatch and collection could recover at most 0.39–0.51% of full wall across the cases. Zero-overhead simulation of single-proposal chunks predicts 0.003–0.033% savings over native chunks of 13.

Deprioritise scheduler changes on this cheap 5D fixture. All cases fall below the 5% gate. A costlier target needs its own measured map share before reopening this lead. This archival analysis does not advance asynchronous adaptation or complete phase 2. Keep native cadence. The next unresolved correctness gate is phase 0b's 30D fresh-sample evidence check. Pulse promotion remains deferred. [Replay, decision and per-fit evidence](https://github.com/PyAutoLabs/autofit_profiling/blob/0a34a82f998f46ce4322f449edc27378dd59a325/experiments/nautilus_worker_headroom/README.md). All 111 tooling tests, Ruff and the catalogue validator passed. The PR awaits human review.

## Conditional 30D evidence completion — 2026-11-24

[Phase issue](https://github.com/PyAutoLabs/autofit_profiling/issues/30) continues the saved stream and runs two fresh resampling streams on the original fixed seed-0 bounds. [Registered limits and stopping criteria](../../../complete/2026/11/nautilus-30d-evidence-check.md).

[Profiling PR #31](https://github.com/PyAutoLabs/autofit_profiling/pull/31) (merged 2026-11-25) completes the three registered conditional 30D streams on the original seed-0 learned bounds. Each met fresh-only ESS 10,000 and the 100-per-shell minimum at native cadence. Against analytic log evidence −36.7676881534, the signed errors were −0.029026 (saved), −0.048116 (resampling seed 1) and −0.027755 (seed 2). Final fresh counts were 980,300, 636,100 and 835,600. All estimates were low by 2.74–4.70% on the evidence scale, compared with 59.67% for the original exploration-inclusive run. The earlier 120-second timeout remains incomplete.

All three native checkpoints reopened exactly. Independent reconstruction from 2,452,000 fresh rows confirmed evidence and ESS, and checksums verified the original inputs remained intact. [Report, per-stream receipts and independent checks](https://github.com/PyAutoLabs/autofit_profiling/blob/10c951cae4c875321048c6ab7841bca10e85896c/experiments/nautilus_30d_evidence_check/README.md). All 111 tooling tests, Ruff and the catalogue check passed. The draft PR awaits human review.

The conditional 30D evidence check is complete. The original protocol set no numerical pass band. All three streams share one exploration, and both sample selection and sample count changed from the original fit. The remaining 30D accuracy question is sensitivity across independently learned bounds. Wider phase 0b remains open, native cadence is retained and Pulse promotion stays deferred.

## Independent 30D explorations — 2026-11-24

[Phase issue](https://github.com/PyAutoLabs/autofit_profiling/issues/32) starts seeds 1–3 from scratch to assess the sign and size of evidence errors across separately learned bounds. [Registered protocol](../../../complete/2026/11/nautilus-30d-independent.md).

[Profiling PR #33](https://github.com/PyAutoLabs/autofit_profiling/pull/33) (merged 2026-11-25), stacked on #31, started three native 30D samplers in empty directories. All three learned distinct ellipsoid geometries, also distinct from seed 0. At the exploration boundary the signed log-evidence errors were −0.892372, −0.955682 and −0.888639. Each independently learned exploration substantially underestimated the analytic evidence at that point.

All three children hit their registered 2,400-second limit before fresh-only ESS 10,000. The terminal files were intact. Seed 1 was 0.42% above analytic evidence (ESS 8,147; 1,074,100 fresh samples), seed 2 was 1.76% below (ESS 9,904; 1,090,100 fresh samples), and seed 3 was 0.35% below (ESS 6,920; 936,500 fresh samples). All three terminal estimates agreed between direct HDF5 reconstruction and native reopening, with source hashes preserved. The sign is mixed at the observed sample sizes. The matched-ESS comparison remains open. [Per-seed report, receipts and checkpoint audit](https://github.com/PyAutoLabs/autofit_profiling/blob/06c9c887a9d487f8325d25554d780f856f5b4049/experiments/nautilus_30d_independent/README.md).

All 111 tooling tests, Ruff and the catalogue validator passed. The bounded attempt merged in PR #33 on 2026-11-25. Retain all three raw checkpoints for a separately scoped continuation. Native bound cadence, wider phase 0b and deferred Pulse promotion remain as recorded.

## One-hour continuation of independent 30D seeds — 2026-11-24

[Phase issue](https://github.com/PyAutoLabs/autofit_profiling/issues/34) resumes the three verified terminal checkpoints from #33 within a single local hour. [Registered protocol](../../../complete/2026/11/nautilus-30d-matched-ess.md).

[Profiling PR #35](https://github.com/PyAutoLabs/autofit_profiling/pull/35) (merged 2026-11-25), stacked on #33, completes the matched-ESS comparison for the three independently learned 30D bounds. All three continuations reached fresh-only ESS ≥10,000 with at least 100 fresh points per shell within 49 min 27 s of one shared local hour. Compared with analytic log evidence −36.7676881534, the signed log-evidence errors were −0.002393, −0.018021 and +0.005755 for seeds 1, 2 and 3. These correspond to evidence errors of −0.24%, −1.79% and +0.58%. The earlier partial estimates were +0.42%, −1.76% and −0.35%; two signs changed. The additional likelihood calls were 174,400, 7,500 and 624,100 respectively.

The large early underestimate occurred in all three independent explorations. Its residual at matched ESS has mixed signs on this analytic fixture. Three full explorations give a descriptive comparison and leave uncertainty calibration open. The seed-0 conditional repetitions remain separate. Native reopening and independent HDF5 reconstruction matched all endpoints across 3,906,700 fresh samples. The original checkpoint hashes were preserved. [Per-seed comparison and receipts](https://github.com/PyAutoLabs/autofit_profiling/blob/04ca731d1ddd244f3dca034a28d6485efcf25477/experiments/nautilus_30d_matched_ess/README.md).

All 111 tooling tests passed on rerun; one supervisor timing test initially failed and passed in isolation. Ruff and catalogue validation passed. The phase 0b independent 30D endpoint check is complete. Wider 0b remains open, native cadence is retained, and Pulse promotion is deferred.

## Dimension-dependent fresh-sample efficiency — 2026-11-25

[Phase issue](https://github.com/PyAutoLabs/autofit_profiling/issues/36) examines within-shell weights and allocation using the completed 5D, 10D and 30D direct Gaussian fits. [Registered diagnostic](../../../complete/2026/11/nautilus-shell-efficiency.md).

[Profiling PR #37](https://github.com/PyAutoLabs/autofit_profiling/pull/37) (merged 2026-11-25), stacked on #35, accounts for all eight completed direct Gaussian cases in this comparison. The saved seed-0 runs used 1.17, 1.64 and 98.02 fresh likelihood calls per effective sample at 5D, 10D and 30D. At independently learned 30D bounds, seeds 1–3 used 124.85, 109.73 and 156.04 calls per ESS. The highest-weight 1% of fresh draws within each shell contributed 94.85–95.61% of the total squared posterior weight on those independent seeds.

With measured shell volumes and moments held fixed, the optimal continuous allocation could reduce calls by at most 0.0061% across all six 30D cases. Allocation chosen from the early half of each shell predicted 8.48–17.36% more calls on later rows. The latter is a fixed-volume sensitivity check. Both findings are local to the archived fixture. Native shell allocation stays in place. A candidate for the next bounded diagnostic is whether pre-likelihood geometry indicators predict where the high weights occur within a shell on held-out draws, before proposing an algorithm change.

Eight native ESS, evidence and count receipts reconciled; independent raw-row calculations reproduced the weighting and allocation results. All 111 tooling tests, Ruff and catalogue validation passed. Scoped Heart dev-ship readiness was green. [Full diagnostic, model assumptions and per-case numbers](https://github.com/PyAutoLabs/autofit_profiling/blob/540497fdb77e2987c63e36f7d26eb6890f5ec3f4/experiments/nautilus_shell_efficiency/README.md). Wider phase 0b remains open and Pulse promotion stays deferred.

## Within-shell geometry signal — 2026-11-25

[Phase issue](https://github.com/PyAutoLabs/autofit_profiling/issues/38) tests whether frozen ellipsoid and neural scores identify high-weight draws in the held-out half of each independent 30D shell. [Registered decision rule](../../../complete/2026/11/nautilus-shell-geometry-signal.md).

[Profiling PR #39](https://github.com/PyAutoLabs/autofit_profiling/pull/39) (merged 2026-11-25), stacked on #37, completed the registered replay across 60 shells and 1,953,350 held-out fresh draws. Selecting approximately the closest 10% by frozen ellipsoid radius captured 84.06%, 83.41% and 64.32% of squared posterior weight in independent seeds 1–3. It recovered 79.87%, 82.71% and 66.35% of the highest-weight 1% within shells. Both metrics exceeded 6× matched random on every seed. The neural membership margin captured 7.13–11.15% of squared weight and missed the 2× advancement threshold on both metrics in all seeds. [Per-seed results and reproduction](https://github.com/PyAutoLabs/autofit_profiling/blob/406a436acbf78e701644f6d82349a4cbb597996c/experiments/nautilus_shell_geometry_signal/README.md).

Next bounded phase 0b experiment: test an ellipsoid-guided proposal with known positive inclusion probabilities across the full shell, corrected weights, analytic evidence, ESS per likelihood call and total wall time against native sampling. Realized speedup, evidence calibration under the proposal and transfer beyond this Gaussian remain open. Native neural bounds, shell allocation and cadence are retained. Wider phase 0b stays open and Pulse promotion is deferred. The independent raw-row audit reproduced all ellipsoid shell metrics. All 111 tooling tests, Ruff and catalogue validation passed. Scoped Heart dev-ship readiness was green.

The first hosted check passed 110 of 111 tests. The existing supervisor timing test raised ProcessLookupError when its child exited between checking and reading /proc. All 111 passed locally on this head. [Failed-job rerun requested](https://github.com/PyAutoLabs/autofit_profiling/actions/runs/45598327940).

## Prioritise CPU and GPU utilisation — 2026-11-25

The maintainer prioritised execution improvements that can serve different likelihood functions. Park the proposed ellipsoid-guided sampling experiment from #39. Its measured enrichment depends on how the 30D Gaussian's likelihood varies with radius. The replay establishes a diagnostic result and leaves execution speed unmeasured.

Next CPU task: test whether idle cores can shorten native bound construction. Use the existing application-fit timing receipts to select the expensive stage, check which work already runs in parallel, and compare the existing execution path with bounded parallel execution of independent work where available. Keep the likelihood, proposed points, seeds, neural bounds and update interval fixed for a paired replay. Measure stage and whole-fit wall time at a fixed core budget, including dispatch overhead and native numerical-library threads. Use a contrasting workload to check transfer before recommending a default. For GPU work, retain the phase 4 CPU sampler pool feeding GPU likelihood batches and the existing variable-batch compilation task. The relevant workload properties are evaluation cost, cost variability and batchability.

## CPU core scaling during bound construction — 2026-11-25

[Phase issue](https://github.com/PyAutoLabs/autofit_profiling/issues/40) compares native serial training to two and four in-process training threads on complete paired PyAutoFit fits. [Registered protocol](../../../complete/2026/11/nautilus-bound-core-scaling.md).

[Profiling PR #41](https://github.com/PyAutoLabs/autofit_profiling/pull/41) (merged 2026-11-25), stacked on #27, completes the CPU bound-training test. In all 12 paired comparisons (two fixtures, three seeds, two threaded arms), the full fit took longer with in-process threads. Two and four training threads increased median paired wall time by 38.6% and 79.8% on the Gaussian profile, and 40.8% and 104.6% on the two-mode control. With four threads the median training CPU/wall ratio was 1.30 cores on both fixtures. Native settings, every proposed point and likelihood, evidence, ESS and saved posterior samples matched the serial fits. Four distinct cores were available on a shared laptop. Host contention affects the magnitude of the timing ratios.

Retain native serial ensemble training and close this threaded route on the measured workloads. The earlier spawn-based member stays parked. GPU feeding and mixed execution remain separate hardware questions. All 18 fits completed, all 111 tooling tests passed, Ruff and catalogue validation passed, and scoped Heart dev-ship readiness was green. [Per-seed whole-fit and training timings](https://github.com/PyAutoLabs/autofit_profiling/blob/27da441f6c5416c981858e70b5f9bfde62a8a637/experiments/nautilus_bound_core_scaling/README.md). Wider phase 0b stays open and Pulse promotion remains deferred.

## CPU workers feeding one GPU — 2026-11-25

[Phase 4 local pilot](https://github.com/PyAutoLabs/autofit_profiling/issues/42) compares CPU, serial-host GPU and worker-fed GPU complete fits with native serial training. [Registered CPU/GPU controls and parity thresholds](../../../complete/2026/11/nautilus-gpu-feed.md).

[Profiling PR #43](https://github.com/PyAutoLabs/autofit_profiling/pull/43) (merged 2026-11-25) completes the local one-GPU CPU-feeder pilot. Sixteen complete fits covered CPU-only, full-batch serial GPU, half-batch serial GPU and two CPU workers supplying half batches plus read-only geometry, across two seeds and two workload sizes. On the 100-observation fixture the feeder was 14.6% faster and 7.4% slower than serial full-batch GPU. Repeating the data to 6,400 observations gave 2.6% faster and 11.2% slower. The feeder lost to the serial split control in three of four comparisons. Serial GPU likelihood evaluation occupied 0.78–1.61% of whole-fit time. Warm logical batches were slower with feeders in every paired comparison against serial full-batch GPU.

Retain native serial training and execution defaults. No feeder configuration advanced. All 119,200 scored likelihoods passed the independent NumPy audit, all paired proposal streams matched, log evidence agreed within 7.2e-15 and every fit used one cached batched objective. Tested on a shared RTX 2060 Max-Q laptop. A representative GPU-heavy observational fit, concurrent CPU/GPU likelihood workers and multi-GPU execution remain open. Wider 0b and deferred Pulse promotion retain their prior status. 111 tooling tests, Ruff, catalogue and scoped Heart readiness passed. [Full timings and limitations](https://github.com/PyAutoLabs/autofit_profiling/blob/7db263c56cddd3c177aab815cce467b0393ed537/experiments/nautilus_gpu_feed/README.md).

## Observational GPU feeder transfer — 2026-11-25

[Local JWST phase](https://github.com/PyAutoLabs/autolens_inference/issues/74) compares whole fits using the committed COSMOS-Web Ring F444W data. [Registered comparison](../../../complete/2026/11/nautilus-ring-gpu-feed.md).

[Inference PR #75](https://github.com/PyAutoLabs/autolens_inference/pull/75) (merged 2026-11-25) completes eight local native-settings conditional fits on the observed JWST F444W COSMOS-Web Ring. Two CPU feeders increased whole-fit time by 12.8% and 13.6% against serial-host GPU across the two seeds. CPU-only took 149.8 and 136.3 s, serial full-width GPU 197.5 and 190.0 s, and feeders 222.7 and 215.9 s. GPU warm logical batches took 44.5–45.4 ms versus 76.9–85.4 ms on CPU, but GPU evaluation occupied just 5.9–6.4% of the complete fit. Keep native training and dispatch. [Controls, all timings and audits](https://github.com/PyAutoLabs/autolens_inference/blob/573bf267e22a13c195966747f71c3350a78d984d/results/misc/nautilus_ring_gpu_feed/README.md).

All arms followed identical ordered proposals. Across 29,300 paired JAX CPU/GPU values, 19 exceeded the strict pointwise tolerance and the largest difference was 4.51e-6. All GPU arms agreed within 3.64e-12; paired log evidence agreed within 4.87e-9. The scalar NumPy outlier audit also found differences up to 1.01e-4. Full-output timing identified a hardware-placement follow-up: the native derived quantities for 100 posterior samples took 9.4–10.4 s on CPU versus 39.8–42.6 s on serial-host GPU. Replay the exact same saved posterior samples and derived quantities on each device, including transfer and setup, before proposing a mixed-placement change. Mixed likelihood workers and multi-GPU execution remain open. All 509 tooling tests and scoped Heart readiness passed.

## Matched derived-output placement — 2026-11-25

[Inference phase #76](https://github.com/PyAutoLabs/autolens_inference/issues/76) will test CPU placement after GPU sampling using both saved JWST ring posteriors. [Registered controls and gates](../../../draft/research/autolens_inference/nautilus_ring_latent_placement.md).

Matched replay passed on both retained posteriors. All 1,000 derived values and both native summaries agreed within tolerance. A fresh CPU worker including setup and return reduced the stage from 45.82 to 21.26 s and 46.98 to 21.99 s. Four end-to-end GPU fits are in progress.

## Retired from epics.md (2026-12-25)

## nautilus-fast-likelihoods
- title: Nautilus for fast likelihoods — CPU overhead and worker utilisation, asynchronous experiments, combined CPU/GPU execution and selective JAX acceleration
- ledger: draft/feature/autofit/nautilus_fast_likelihood_development_epic.md
- status: COMPLETE 2026-12-25 — closed on the human's word in chat ("I think that's done"). 14 phases merged 2026-11-25; native Nautilus defaults retained. Not pursued: ellipsoid-guided proposals, mixed CPU/GPU likelihood workers, multi-GPU. The unfinished derived-output placement check stays as a standalone draft. Status before closing: Independent 30D matched-ESS check #35 complete. Phase 0b #37 found 110–156 calls per ESS from within-shell concentration and <0.01% modeled savings from reallocation. In #39, ellipsoid radius identified 64–84% of held-out squared weight in about 10% of draws across three independent seeds. Ellipsoid-guided proposals parked. #41 tested native bound training on 2/4 in-process threads: all 12 paired fits slowed down (median +39–105% by fixture and thread count). Retain serial training. #43 completed the local RTX 2060 CPU-feeder pilot: no repeatable whole-fit speedup across two seeds at either workload size. Observed JWST ring pilot (autolens_inference#75, draft) completed: feeders increased whole-fit wall 13–14%; CPU-only fastest. Next replay posterior output on matched samples across devices. Mixed likelihood workers and multi-GPU execution remain open. Retain native defaults. Wider 0b open, Pulse promotion deferred. Profiling PRs #19, #21, #23, #25, #27, #29, #31, #33, #35, #37, #39, #41 and #43 await review.
- notes: Implementation epic; never issue the umbrella. Phase 0a complete: complete/2026/11/nautilus-cpu-profiling-baseline.md (autofit_profiling#8 → PR#9 merged); experimental phase 0b.1 complete: complete/2026/11/nautilus-cpu-campaign-setup.md (PR#11 merged); wider phase 0b remains pending, Pulse promotion deferred by human choice. Then measured CPU serial costs → worker utilisation → gated asynchronous experiment → combined CPU/GPU execution → selective JAX kernels → higher-dimensional efficiency → integration. Phase 4 explicitly explores CPU sampler pools feeding GPUs, concurrent CPU/GPU likelihood workers and multiple GPUs where available. Dimension diagnostics belong to phase 0b; 0a completion alone does not complete phase 0. Preserve neural bounds and existing pool safety fixes; reuse the variable-batch compilation task. Pulse/Insight retain profiling/inference campaign ownership; link canonical domain tasks before campaign execution. No replacement-sampler survey is required.
