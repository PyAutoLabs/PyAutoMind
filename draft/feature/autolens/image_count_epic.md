# Image-count epic: how point-source and cluster fits handle extra, missing and hidden images

Type: feature
Target: autolens
Repos:
- PyAutoLens
- autolens_workspace
- autolens_profiling
Themes:
- point-source
- cluster
Difficulty: too-large
Autonomy: human-required
Priority: high
Status: campaign map — phases route through /start_dev one at a time; this file is never issued itself and nothing here is bulk-issued
Consequence: judge
Witness: phase 0 — no observed image of magnification above 0.15 is lost by the workspace's solver settings in more than 1 % of 300 single-galaxy doubles; phase 3 — posterior coverage within its binomial error on truths drawn from the prior, with a detection model the likelihood does not know
Review-minutes: 30
Unattended: never
Lane: any
Epic: image-count
Filed: 2027-01-01

Report: `image_count_epic_report.md`. Review, which overrides it: `image_count_epic_surveys/00_review.md`. Notes, experiments and review scripts: `image_count_epic_surveys/`. This file is the ledger: phases, rulings, status.

## Summary

A lens model can predict more images than were observed, or fewer. Today's point-source fits treat this inconsistently: the default (`PairAll`) charges 0.8 to 1.4 in ln L for an extra image however bright, `PairRepeat` charges thousands and rejects the true lens whenever a real image went unseen, and source-plane fits never notice. The epic makes an unseen image cost what it should, −ln(1 − p) with p the chance the data would have shown it, and first makes sure the solver finds the images it is asked about.

Rules for every phase: an observed image must never be deleted by a solver setting; costs for extra images stay bounded; no default changes before phase 3 passes; the same count rule on both sides of any evidence comparison.

## Phases

One at a time, library first. Later prompts are filed when they are reached.

### Phase 0 — stop losing observed images; two bugs (PyAutoLens, autolens_workspace, autolens_profiling) — no dependencies
- 0A PyAutoLens: the `PairAll` overflow and the dropped `plane_redshift`.
- 0B autolens_workspace and autolens_profiling: (1) solver threshold back from 0.5 to 0.1 in the examples which fit point sources, with the text that explains it; (2) a solver that finds the faint image of a lopsided double. 
- Records: `complete/2027/01/image-count-p0a-point-source-bugs.md` and `image-count-p0b-threshold.md` (0A and 0B part 1, merged). Prompt: `active/certified_solver_mass_field_shear.md` (0B part 2, in progress). Phase 0 closes when its three PRs merge; phase 1 is next.
- Size: small to medium.

### Phase 1 — image-count check before and after a fit (PyAutoLens) — depends on 0
- A check that every observed image has a model counterpart under the chosen solver, at the best fit and on request before a fit, and a per-source report of extra images with their magnification and predicted flux. No likelihood change. Uses `CertifiedPointSolver` where the lens allows it and says so where it does not.
- Also: the (1, 1) recovery fallback, and a message when fluxes or positions are dropped.
- Witness: the check flags a deliberately lost image and passes on the workspace examples. Size: medium.

### Phase 2 — `PairRepeat` policy `"detection"`, opt-in (PyAutoLens) — depends on 1; needs R2
- Unmatched images cost −ln(1 − p); no factor on matched images; the limit is given as a flux or relative to the faintest observed image, never as an unstated default. Refuses data whose separations are below about 6σ. 2D normalisation, per-image noise.
- Witness: reproduces the `repdet.py` numbers. Size: medium.

### Phase 3 — validation (autolens_profiling) — depends on 2
- Coverage on truths drawn from the prior, with a detection model the scorer does not know; lopsided doubles, free slope, mismatched profile, σ = 1, 5 and 50 mas. Then Nautilus against `PairAllSolved`: recovery, evidence, calls.
- Witness: in the header. Size: large. Compute: a cloud session for coverage; RAL for Nautilus, one human go per batch.

### Phase 4 — defaults, guides and examples (PyAutoLens, autolens_workspace) — depends on 3; needs R3
- Change the `PairRepeat` default policy, and the default class only if phase 3 supports it. Update `guides/point_solver/pairing.py`.

### Phase 5 — source-position prior (PyAutoLens) — independent of 1 to 4; needs R4
- arXiv:2612.02902: the marginalisation term in `FitPositionsSourceSolved`, its free-centre counterpart, and the related term in `FitFluxesSolved`, treated together behind a switch. Clusters first, where the bias grows with the number of sources.

### Phase 6 — clusters, spurious positions, starting far from the truth (research) — depends on 3
- The full matching sum where σ approaches the image separations, a visibility mask under cluster members, unknown source flux, a spurious observed position, a no-image value with a slope. Nothing here is ready to build.

## Human rulings

| | Question | Recommendation | State |
|---|---|---|---|
| R1 | How should the examples find the faint image of a lopsided double? | First approved as a 0.07″ grid at "about three times" the time. Measured on a full likelihood it is five to six times, so it was not applied. Options below | RULED 2027-01-01: threshold back to 0.1; teach the certified solver `MassField` shear, then switch the examples to it |
| R2 | The opt-in form | `PairRepeat` policy rather than a new class | OPEN, before phase 2 |
| R3 | Changing defaults | Decide on phase 3's results | OPEN, before phase 4 |
| R4 | Source-position prior | Both classes together, behind a switch, off at first | OPEN, before phase 5 |

**R1 options** (one cloud CPU core, solved centre, one isothermal lens; ms per likelihood for one model / per model in a batch of 20; fainter images of |μ| 0.15 to 0.5 missed, threshold 0.1):

| Solver | One model | Batch of 20 | Missed |
|---|---:|---:|---:|
| Triangle, 0.2″ grid (now) | 2.2 | 2.6 | 62 of 165 |
| Triangle, 0.1″ | 5.2 | 7.5 | 9 of 165 |
| Triangle, 0.07″ | 10.0 | 15.1 | 1 of 165 |
| Certified | 3.2 | 5.0 | 0 of 165 |

The certified solver is the best of these where it applies. It refuses fields such as external shear in an `al.MassField`, more than one lens plane and profiles outside its list, and needs JAX with 64-bit floats. Alternatives: teach it `MassField` shear; or refine the triangle grid only near the lens centres, where the faint image forms. JAX and NumPy agree on the number of images at 0.07″ in 400 of 400 lenses, nearly circular ones included.

## Adjacent work

- `draft/feature/autolens_profiling/point_source_finer_triangle_grid.md`: its threshold 0.5 is what R1 would undo. Its A100 and RAL timings should use the settings R1 fixes.
- `draft/bug/autolens/pointsolver_for_grid_does_not_search_the.md`, `draft/bug/autolens/point_solver_error_bisect_health.md`, `draft/research/autolens/point_solver_root_refinement.md`: other ways the solver loses images.
- `complete/2027/01/cluster-point-solver-validation-check.md`: the cluster version of phase 1's check, done 2027-01-02.
- Epics `cluster-usability` and `cluster-pointsolver-speed`.

## Ledger

- 2027-01-01 — filed after the review. 0A written on PyAutoLens `claude/serene-maxwell-hdbth0`, no PR. R1 to R4 open.
- 2027-01-01 — 0A MERGED, PyAutoLens#1006 (record `complete/2027/01/image-count-p0a-point-source-bugs.md`). 0B part 1, threshold back to 0.1: autolens_workspace#781 and autolens_profiling#608 MERGED the same day, CI green. The 0.07″ grid was not applied: see R1.
- 2027-01-01 — R1 ruled ("yes add MassField shear support, then switch the examples"). Filed `certified_solver_mass_field_shear.md` for a new session; a throwaway version agreed with a 0.04″ triangle grid on 40 of 40 sheared lenses.
- 2027-01-02 — 0B part 2 built: PyAutoLens#1009 open, the workspace and profiling branches pushed, nothing merged. With the certified solver the examples' settings miss 0 of 165 lopsided doubles (triangle 62) and lose no observed image at any of six true lenses. Models drawn from the examples' priors that stay flagged after the fallback: 0.6 to 1.0 %, nearly all with |ell_comps| above 0.75. `graphical` stays on the triangle solver (three lenses, about 4 % never scored) and so does `multiple_sources` (two lens planes). With shear in a `MassField`, one cloud CPU core: 3.0 ms against 2.5 for one model, 5.5 against 3.2 per model in a batch of 20, compile 18 s against 10 (one model) and 24 against 14 (batch).
- 2027-01-02 — PyAutoLens#1009 MERGED. autolens_workspace#785 (waits for the next release) and autolens_profiling#610 open.

## Original request

> Can you next run a deep research investigation of how modeling and the likelihood function penalty should handle too many and too few images. Big task needs to work for the different types of fit etc.

> This sounds good do an adverserial review with fable on high and then file the epic and well do it
