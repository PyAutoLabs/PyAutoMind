# Certified point solver: support a `MassField`, then use it in the point-source examples

Type: feature
Target: autolens
Repos:
- PyAutoLens
- autolens_workspace
- autolens_profiling
Themes:
- point-source
Difficulty: medium
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: on at least 200 random lenses with shear in a `MassField`, the certified solver returns the images of the same lens with the shear on its galaxy to 1e-12 arcsec, and the number of images of a 0.04" triangle grid except where a finer grid sides with the certified solver; each switched example loses none of its observed images; of 165 single-galaxy doubles whose fainter image has magnification 0.15 to 0.5, the examples' solver misses at most 1 (62 today)
Review-minutes: 20
Unattended: never
Lane: any
Epic: image-count
Phase: 0
Parent: draft/feature/autolens/image_count_epic.md
Filed: 2027-01-01
Issued: 2027-01-01

Phase 0B part 2 of the `image-count` epic; settles ruling R1. Library first: part A merges before part B opens.

## Why

The point-source examples use the triangle `PointSolver` on a 0.2" grid. It loses the faint image near the lens centre in 62 of 165 lopsided doubles, and a fit that loses an observed image rejects the correct lens model. `CertifiedPointSolver` lost none and costs 3.2 ms per likelihood against 2.2 ms (one model, one CPU core; 5.0 against 2.6 in a batch of 20). A triangle grid fine enough to match it costs 10 ms. But the certified solver refuses any tracer with `fields=`, and the examples hold external shear in an `al.MassField`.

## A — PyAutoLens: adapt `MassField`

Start at `analyse` in `autolens/point/solver/certified/adapters.py`. It refuses when `tracer.fields` is not empty. A field deflects as a galaxy does, by summing its mass profiles at its redshift, so the change is to collect its profiles in the same loop:

- iterate over the galaxies and then the fields, accept the exact types `Galaxy` and `MassField`, and still refuse subclasses;
- keep the other refusals: a field at a different redshift from the lens is a second lens plane, and an unsupported profile is refused wherever it is held;
- a field at or behind the target plane is skipped, like a galaxy there.

A throwaway version did this in two lines on 2027-01-01. On 40 random lenses with shear in a field it matched a 0.04" triangle grid in number of images (86 images, offsets below 1e-7") and the shear-on-galaxy result to 1e-12". A NumPy `FitPointDataset` also ran with it.

Check as well:

- `jit`, `vmap` and gradients with respect to the shear, with the model built through `af.Collection(galaxies=..., fields=...)`;
- the batched cluster path in `autolens/point/model/family.py`, which calls the same adapter, and `AnalysisPoint`'s field checks in `autolens/point/model/analysis.py`;
- a model without fields gives bit-identical results to main, at no cost in time.

Tests in `test_autolens/point/solver/certified/test_refusal.py`: the `mass_field` refusal case and `test__mass_field_was_left_out_before_the_refusal` describe today's refusal. Replace them with tests that the field is solved correctly, plus refusals for a field at another redshift, a `MassField` subclass and an unsupported profile. Update the docstrings that say fields are refused.

Out of scope, and only worth a follow-up prompt: `MassSheet` and `ExternalPotential`, more than one lens plane, power-law profiles.

## B — autolens_workspace: switch the examples that fit point sources

Switch to `al.CertifiedPointSolver.for_grid(grid=grid, magnification_threshold=0.1)`. `scripts/cluster/modeling.py` already uses it and is the model for the text.

Candidates:

- `point_source/`: `start_here`, `fit`, `modeling`, `plot`
- `point_source/features/`: `fluxes`, `time_delays`, `extra_galaxies/modeling`, `scaling_relation/{fit,modeling,likelihood_function}`
- `guides/modeling/advanced/graphical`
- `multi_dataset/features/imaging_and_point_source/modeling`

Keep the triangle solver in:

- `point_source/features/multiple_sources/modeling`: the first source also lenses the second, so there are two lens planes. Say so in the script, and keep its advice about faint images.
- the simulators and the guides about the triangle solver.

For each candidate, run it before and after. Leave it on the triangle solver, and say why, if its lens is refused, it must run without JAX, or it teaches the triangle solver's own steps (check `scaling_relation/likelihood_function`).

Before switching, measure and report:

- how often a solve is flagged on models drawn from each example's priors. A flagged model is never scored: the log likelihood is NaN and the search draws again. If that is more than about 1 %, stop and ask;
- the time to compile and the time per likelihood, single and in a batch, for both solvers on the `start_here` model with its shear;
- the log likelihood at the true model for both solvers.

Then rewrite the text about `pixel_scale_precision`, the grid and faint images in `fit` and `modeling`. The grid now only sets the field searched, and an observed image fainter than `magnification_threshold` still needs the threshold lowered. Update the notebooks with the scripts, and the guides that recommend a solver for galaxy-scale lenses (`guides/point_solver/limitations.py`, `cluster/modeling.py`).

`point_source/plot.py` fails on main because its model has 5 images and the data have 4. That is a known, separate bug.

## C — autolens_profiling: time what the examples use

The image-plane point-source cell (`scripts/point_source_image/image_plane/`) should time the certified solver. Ask the human first whether it replaces the triangle cell or sits beside it, because the two sets of timings are not comparable. The pins were 7.222691871538767 (free centre) and 7.733412249518623 (solved centre) with the triangle solver; the certified solver gave about 7.22277 and 7.73350.

## Afterwards

- Update the epic ledger and close phase 0; phase 1 is next.
- A GPU timing needs a RAL or laptop session. Add this model to `draft/research/autolens/certified_solver_live_cells_gpu_timing.md` rather than wait for it.
- Ask before opening or merging each PR.

## Original request

> yes add MassField shear support, then switch the examples give me new promot to do this task
