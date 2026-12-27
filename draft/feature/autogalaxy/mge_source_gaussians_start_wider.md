# Start source Gaussians (MGE) wider than 0.0001 arcsec

Type: feature
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
- autolens_profiling
Themes:
- mge
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a results note compares the candidate values on at least four datasets (bends found, change in log evidence, change in lens parameters), and the human has picked one before any default changes.
Review-minutes: 15
Unattended: ready
Lane: any
Filed: 2026-12-27

**Decided by the human, 2026-12-27, in chat: source Gaussians should start wider.** This reverses the choice of 2026-08-04 to leave sources at 0.0001 (`complete/2026/08/mge-sigma-min-workspace-sweep.md`; lens light already starts at a tenth of a pixel). The value is not decided.

Why: the narrowest source Gaussians put sharp bends in the log likelihood, which can upset gradient searches. Starting at 0.003 arcsec removed every bend found; 0.001 did not. That is two simulated datasets only.

To do, in order:

1. Compare 0.001, 0.003, 0.01 and a fraction of the pixel scale on Euclid, HST and JWST, with at least one compact source. A start that is too wide could blur a compact, highly magnified source.
2. Show the human the table. They pick the value.
3. Change the source default of `mge_model_from` (`sigma_min`), and check the workspaces for copies of the old value.

Evidence: PyAutoLabs/autolens_profiling#598, `wiki/research/adaptation_mge_properties.md`.

Source: cloud Adaptation shift, 2026-12-27.
