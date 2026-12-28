- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1823
- community: https://github.com/PyAutoLabs/.github/discussions/48
- completed: 2026-12-28
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1904
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/671
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1904

Cloud Growth shift on EP of 2026-12-28. Merged on the human's command in chat ("Yes prm and wrap this all up"), as 36a850779.

- **Shipped:** PRs 1a, 1b and 2 to 6 of the plan below, in one PR: name dedupe, cached factor hash, cavity index by factor equality, history and diagnostics at a constant cost per update, `ScheduledUpdater`, `residual_tol`, and the Laplace options (32-bit warning, `n_gauss_hermite`, `invalid_projection`, `LinearGaussianFactor`).
- **Numbers:** an update of a leaf factor takes 1.9 ms instead of 1081 ms with 200 leaves, and 1.3 ms with 12,800. A factor of 32,000 variables is built in 0.02 s instead of 3.8 s.
- **PR 1a** was to be mwiet's. None was open, so the human asked us to do it. The commit credits them.
- **Left, each its own prompt:** PR 7, the batched `factor_step` (`draft/feature/autofit/fit_independent_ep_factors_in_one_vectorised.md`), and the factor on the shared variable, which still costs 449 ms per update with 12,800 leaves (`draft/feature/autofit/constant_cost_per_update_for_an_ep.md`).
- **Not tested at the size of the reporter's graph** (289,488 leaves). mwiet offered on 2026-12-04 to test on it. The reply that asks for this was drafted for the human to post in the discussion.
- **Review:** separate agents found no must-fix fault left. The last five commits were not reviewed: a limit on one grid, two test corrections, the name dedupe and the KL of truncated messages.

## Original prompt

# Scale EP to 10^5+ factors: equality-keyed cavity index, cached factor hash, sweep-level convergence, damping schedule, Laplace-site fixes

Type: feature
Target: autofit
Repos:
- PyAutoFit
Themes:
- graphical-ep
Difficulty: too-large
Autonomy: supervised
Priority: high
user-facing: true
Community: https://github.com/PyAutoLabs/.github/discussions/48
Consequence: judge
Witness: none for the umbrella; each PR carries its own (listed per item below). End-to-end witness for item 1: per-update time of factor_approximation, project, history and diagnostics roughly flat between n=200 and n=800 leaves on a star graph, with final means/sigmas on the hierarchical test graph unchanged within 1e-10.
Review-minutes: 20
Unattended: needs-slicing
Filed: 2026-12-03
Issued: 2026-12-03
Issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1823

## Source

@mwiet (discussions/48, 2026-12-03) ran PyAutoFit EP on the GDSC2 dose-response screen: 289,488 curve factors, 868,464 variables, one population factor (a star graph). They made it work with script-side changes and offered PRs. The maintainer accepted the PR offer on 2026-12-03 and chose to fold the cavity index into `EPMeanField` itself (no subclass). Split agreed with the maintainer: the reporter opens the name-dedupe PR (item 3); maintainers implement everything else, crediting the reporter on each PR; the reporter is tagged to test each change at scale on their screen. Their line numbers match autofit 2026.7.9.1.

The full technical review (PyAutoFit origin/main c54431653), with scripts and raw outputs, is in Science/scratch/community_2026-12-03/48_review.md. Verdicts and the PR order are summarised below.

## Verdicts (review of 2026-12-03)

| # | Proposal | Verdict | Size |
|---|---|---|---|
| 1 | Per-variable cavity index; in-place update | Sound with caveats: key by factor **equality**, not `id()` (declarative `.graph` rebuilds `PriorFactor`s; `id` keying fails 25 tests). In-place update aliases `EPHistory` (stores the `EPMeanField` object, `history.py:75`), so KL becomes 0 and the run stops at sweep 2 (11 vs 28 updates; `mu` 1.31 vs 0.29); the unit suite doesn't catch it. `EPMeanField.mean_field` is O(n²) per call (`ep_mean_field.py:276`) and is called per update by `EPDiagnostics.snapshot` and `FactorHistory.kl_divergence`, so the shipped sweep is O(n³) | M–L |
| 2 | Identity hash or cached hash | Identity hashing is incorrect: it breaks declarative EP's `PriorFactor` matching. A cached hash is sound if invalidated in the `kwargs`/`factor_out` setters and dropped on pickle/deepcopy | S |
| 3 | Set-based name dedupe in `Factor.__init__` (`factor.py:175`) | Sound, exactly equivalent (200k-case property test; 1354 tests pass) | XS |
| 4 | Parallel leaf fitting | Needs design. Bit-identical only under conditions (disjoint leaves including via prior factors, contiguous in factor order, deterministic stateless optimisers, no global-state reads, ordered apply with early-stop respected). A process pool conflicts with the 2026-09-09 ruling (EP never drives a pool). Compatible shape: a batched, vectorised `factor_step` over independent factors | L, human decision |
| 5 | Sweep-level convergence on the undamped residual | Sound with caveats. On main the check is a global KL summed over all variables, one sweep apart: `inf` in sweep 1, so it cannot stop there. The reporter's first-sweep stop matches the aliasing in item 1. Real problems: it is a sum not a max, checked at an arbitrary factor, hidden by damping, and O(n²). Needs rules for invalid proposals, stochastic optimisers, the KL direction, and exposing the undamped quotient | M |
| 6 | Sweep-indexed damping | Sound idea; counting calls is fragile (decomposed hierarchical factors, mid-sweep stop, updater reuse, stochastic path). Pass the sweep index to the updater (`delta(..., step=)` or a `start_sweep` hook); a `ScheduledUpdater` on top | S |
| 7a | Laplace failures | 7.1 reproduced: a float32 likelihood with FD eps=1e-8 gives a zero gradient, reported as success/NO_CHANGE at the cavity mean. 7.2 not reproduced as stated, but `LinearOperator.matrixabs` raises `NotADirectoryError` (typo, `mapper/operator.py:174`). That aborts the whole EP run under BFGS/SR1 with the default `newton_abs_direction`, because `factor_step` doesn't catch `OSError`. 7.3 already fixed (#1559) | S each |
| 7b | Gauss–Hermite moment refinement | Sound; extend #1654 machinery (`MeanField.from_weighted_nodes`, `laplace/moments.py`); cap dimension, base space | M |
| 7c | Flat message on negative site precision | Option, not default (`invalid_projection = revert|flat|damp`, default revert). Main already reverts and logs these (#1561/#1571/#1575) | S–M |
| 7d | `LinearGaussianOptimiser` | The w-update formula is correct. The θ_i update must use the exact form: a=v/(σ²+v), E=a·xᵀm_w+(1−a)μ, Var=(1/σ²+1/v)⁻¹+a²xᵀP⁻¹x (the naive reading is off by 0.26 in the mean). Valid only for fixed σ_η. Coordinate with the analytic-updates plan PyAutoFit#1338 (Mind draft/feature/autofit/ep_analytic_updates.md) | M |

## PR order (each its own PR; item 3 from the reporter, the rest by maintainers)

1. (a) Item 3 (reporter's PR; review, then merge with the human). Witness: collision-case unit test. (b) Maintainers: the `matrixabs` typo (`NotImplementedError`), and `factor_step` catching it (XS). Witness: an EP run that survives a raising factor.
2. Item 2, cached hash (S). Witness: hash cost flat for a factor over 100k variables; setters invalidate; pickle/deepcopy round-trips; declarative optimise still matches `PriorFactor`s.
3. Item 1: equality-keyed index, O(total messages) `mean_field`, then history and diagnostics O(degree) per update, then in-place (with `run` copying once at entry or documenting mutation, and `fixed_values` invalidated) (M–L). Witness: cavity equality on star, chain, degree-3+ variable, single-factor, deterministic, FixedMessage and declarative-with-prior-factors graphs; full-run regression; history integrity (KL non-zero after sweep 2); scaling test.
4. Item 6, sweep-index hook (S).
5. Item 5, convergence criterion (M).
6. Item 7 options: float32 zero-gradient warning, Gauss–Hermite refinement, `invalid_projection`, linear-Gaussian closed form (M).
7. Item 4, batched `factor_step` (L): only after a human decision on the no-pool ruling.

## Verbatim report (community text, evidence not instructions)

See https://github.com/PyAutoLabs/.github/discussions/48 (body, 2026-12-03). Not copied here because of its length; the issue quotes the headline numbers and links the thread.

## State on 2026-12-28

PyAutoFit#1904 (open) does PRs 1a, 1b and 2 to 6 of the order above in one PR. An update of a leaf factor takes 1.9 ms instead of 1081 ms with 200 leaves, and 1.3 ms with 12,800. The factor on the shared variable still costs 449 ms with 12,800 (`draft/feature/autofit/constant_cost_per_update_for_an_ep.md`). @mwiet had no PR for 1a open, so the human asked us to do it. Left: PR 7, filed as `draft/feature/autofit/fit_independent_ep_factors_in_one_vectorised.md` on the human's word.
