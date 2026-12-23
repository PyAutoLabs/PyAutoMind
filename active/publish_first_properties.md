# Publish the first two likelihood property records

Type: feature
Target: autolens_profiling
Repos:
- autolens_profiling
Autonomy: supervised
Consequence: judge
Unattended: never
Difficulty: small
Issue: https://github.com/PyAutoLabs/autolens_profiling/issues/576
Issued: 2026-12-23
Witness: Pulse shows weak lensing as Stable / Smooth and the source-plane point source as Rough / Not yet

Run `--properties` for weak lensing and the source-plane point source on merged code, commit both records with the regenerated catalogue and dashboard, then refresh Pulse. Part of the adaptation-pulse-insight epic.

Human, 2026-12-22: "publish the first two results once everything is merged". Human, 2026-12-23, asked whether to share autolens_profiling and publish before autolens_profiling#575 merges: "Publish now".
