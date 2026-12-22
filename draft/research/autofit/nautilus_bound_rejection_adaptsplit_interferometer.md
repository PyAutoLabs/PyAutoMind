# Nautilus rejects ~all candidates on 3-parameter AdaptSplit interferometer searches

Type: research
Target: PyAutoArray
Repos:
- PyAutoArray
- PyAutoFit
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Review-minutes: 15
Lane: wsl-data
Filed: 2026-12-11

Found during PyAutoLabs/PyAutoArray#731 phase 2, 2026-12-11. The human approved cancelling the affected RAL job; this records the problem for a separate look.

## What was seen

RAL job 421989 (science project `~/Science/Science/development/adapt_snr_cap`, `scripts/interferometer_slam.py`) fitted `source_pix[2]` with Nautilus (`n_live=75`, `n_batch=64`, 16 pool workers, CPU backend) on 30 simulated SMA datasets (190 visibilities). The mass was fixed, so only AdaptSplit's 3 hyperparameters were free, with a 1000-point Delaunay mesh.

- On high-S/N datasets (per-beam S/N 300) each search finished in about a minute.
- Most other searches ran 2 h or more at a CPU efficiency of 0.049: the parent process was busy and the workers sat idle.
- The checkpoints show the bounds rejecting almost everything. For example SDSSJ1226 S/N 50 clip: 1,242,195,000 candidates drawn, 9,000 accepted, 12,608 likelihood calls, 16 bounds. slacs1430 S/N 50: 530,680,000 drawn, 3,584 likelihood calls. `explored` was False everywhere.
- It hit every arm (the workspace clip and the HilbertSNR arms), at S/N 10, 50 and 300.

## Hypotheses (not checked)

- Narrow spikes in the evidence over the AdaptSplit hyperparameters, from solver branch flips (PyAutoLabs/PyAutoArray#377), so the bounds shrink onto a sliver.
- The CPU (NumPy/numba) likelihood path behaving differently from the JAX one used for the imaging fits, which did not show this.

## What to do

1. Rebuild one stuck case locally from the saved datasets and shared fits (`output/interferometer/<dataset>/shared/` on RAL) and map log evidence over the 3 hyperparameters on a fine grid. Look for spikes and solver-branch switches.
2. Compare the CPU and JAX likelihood paths at the same points.
3. Depending on what is found: a library fix (spike source), a Nautilus setting or a guard (e.g. a cap on candidates drawn per likelihood call with a warning), or documentation.

## Rules

- Plan first and wait for approval before editing library code.
- Show the evidence; the human judges.

## Update 2026-12-11: evidence spikes confirmed offline

`scripts/interferometer_grid.py` (adapt_snr_cap) mapped log evidence over the 3 AdaptSplit hyperparameters on all 30 datasets × 3 arms (about 1000 fits each, mass fixed). The outright maximum is a narrow spike in 84 of 90 cases. Every spike has a coefficient ≥ 1e5, sits a median ~94,000 nats above its 0.25-dex neighbours, and has χ²/N up to 1e4. Example: param_simple_snr50 rpeak reaches 546,728 at (inner 1e3, outer 1e5, signal_scale 0.5) against about 22–25k over the ordinary surface. 60–100 points per arm raise non-positive-definite errors. Where the spikes land changes with the numba thread count (1 against 12 threads). So the fault is in the likelihood (log-determinant or solve at extreme regularization, CPU path), not in Nautilus; Nautilus only chases it. Start step 1 from these surfaces: `results/interferometer_grid/surface.csv`.

## Update 2026-12-22: the likelihood side has its own investigation

`active/investigate_why_adapt_and_adaptsplit_give_failed.md` investigates the false evidence peaks. A small scan on main still shows them (`AdaptSplit` about 150 too high at an inner coefficient of 3.4e4). Do that one first: it may explain this.

## Update 2026-12-22: the cause is found

The investigation is done and explains the spikes: https://github.com/PyAutoLabs/PyAutoArray/issues/766#issuecomment-7953504439. Float64 rounding in the `AdaptSplit` regularization matrix swamps the data's constraint on the constant mode of F+H. One dataset (`param_simple_snr50`, rpeak) was rebuilt: the correct evidence at the recorded spike is -6521.46, not 546,728, and changing only the pixel order moves a neighbouring spike point between -9,853 and +2,449,308. So steps 1 and 2 are answered. What is left here is whether Nautilus needs its own guard once the likelihood is fixed.
