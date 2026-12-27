# An imaging fit without a PSF fails when it saves

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
- PyAutoLens
Themes:
- imaging
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Filed: 2026-12-27
Consequence: judge
Witness: an `ag.AnalysisImaging` and an `al.AnalysisImaging` fit of a dataset without a PSF finish with output on, and the aggregator loads the dataset back with `psf` as `None`; the files of a dataset with a PSF are unchanged.
Review-minutes: 8
Unattended: ready
Lane: any

`save_attributes` writes `self.dataset.psf.kernel` without checking that there is a PSF, so a fit of a dataset without one raises `AttributeError: 'NoneType' object has no attribute 'kernel'` when output is on.

Reproduced on `main` on 2026-12-27 for `al.AnalysisImaging` (`autolens/imaging/model/analysis.py`, about line 281). `autogalaxy/imaging/model/analysis.py` and probably the joint analyses have the same line, by reading.

The aggregator has to read such a file back, so change the writer and the readers together.

Source: follow-up of the cloud Growth shift of 2026-12-27 (PyAutoMind#669).

<!-- formalised by the Intake (Conception) Agent on 2026-12-27 from file:/tmp/claude-0/s/169261710173/scratchpad/file/imaging_analysis_without_a_psf_fails_when_saving.md -->
