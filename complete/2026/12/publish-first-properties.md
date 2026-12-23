# Publish the first two likelihood property records

Merged [autolens_profiling #577](https://github.com/PyAutoLabs/autolens_profiling/pull/577) at f61e0b7d0 on 2026-12-23, closing [autolens_profiling #576](https://github.com/PyAutoLabs/autolens_profiling/issues/576). Follows phases 5 and 7 of the adaptation-pulse-insight epic.

Weak lensing passes repeatability, smoothness and mock data. The source-plane point source fails smoothness, with sharp dips in 2 of 3 directions, and its mock data check is unclear because that limit is not agreed for it. Both were measured on the laptop CPU, so both are secondary.

An independent review reran both and got identical values and verdicts. autolens_profiling#575 merged while the first check ran, so the dashboard files were regenerated on top of it.

## Original prompt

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
