- completed: 2026-12-25
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/984 (merged c06f11430d)
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/984
- approved: merged on the human's message in chat, "yes prm on all"
- shift: cloud Growth run, https://github.com/PyAutoLabs/PyAutoMind/issues/665
- summary: a subhalo behind the lens is traced with the model's cosmology, not the analysis's.
- witness: met.

## Original prompt

# A subhalo is ray-traced with the analysis's cosmology, not the model's

Type: bug
Target: PyAutoLens
Repos:
- PyAutoLens
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: with a cosmology in the model, the traced subhalo centre equals the one from an analysis given that cosmology; models without one are bit-identical.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-24

`AnalysisLens.tracer_via_instance_from` traces the centre of `galaxies.subhalo` to its redshift with `self.cosmology`, before it looks for `instance.cosmology`. The `Tracer` it returns does use the model's cosmology, so the two disagree.

Reproduced 2026-12-24, calling `tracer_via_instance_from` directly: lens at z=0.5, subhalo at z=1.0 with image-plane centre (1.0, 0.5), source at z=2.0, model cosmology with Om0=0.9.

| | Traced subhalo centre |
|---|---|
| Analysis Planck15, model Om0=0.9 | (0.095807, 0.047904) |
| Analysis Om0=0.9 (correct) | (0.112352, 0.056176) |

Only affects a subhalo behind the lens in a model with its own cosmology. The likely fix is to choose the cosmology before the subhalo is traced.

Source: cloud Growth run, 2026-12-24 (12 bugs); filed at the human's request.
